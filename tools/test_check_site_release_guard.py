import ast
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


# Load only the gate function; check_site.py itself runs the complete site audit.
source = Path(__file__).with_name('check_site.py').read_text()
node = next(n for n in ast.parse(source).body if isinstance(n, ast.FunctionDef) and n.name == 'check_release_guard')
namespace = {'Path': Path, 'json': json}
exec(compile(ast.fix_missing_locations(ast.Module(body=[node], type_ignores=[])), __file__, 'exec'), namespace)
check = namespace['check_release_guard']


class ReleaseGuardIntegrationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.allowlist = Path(temp.name) / 'approvals.json'
        self.allowlist.write_text(json.dumps({'schema': 1, 'repository': 'website', 'approvals': []}))
        self.digest = hashlib.sha256(self.allowlist.read_bytes()).hexdigest()
        self.report = {}

    def run_guard(self, code, receipt, dirty=False, guard_path='/release-guard'):
        candidate = 'a' * 40
        head = subprocess.CompletedProcess([], 0, candidate + '\n', '')
        result = subprocess.CompletedProcess([], code, json.dumps(receipt), '')
        status = subprocess.CompletedProcess([], int(dirty), b'', b'')
        with patch('shutil.which', return_value=guard_path), patch('subprocess.run', side_effect=[head, status, result]) as run:
            errors = check(Path('/website'), self.allowlist, self.report)
        self.assertEqual(run.call_args.args[0][:2], [guard_path, 'release'])
        self.assertEqual(run.call_args.args[0][2:], ['--repo', 'website', '--repo-path', '/website',
                                                    '--candidate', candidate, '--allowlist', str(self.allowlist.resolve()), '--json'])
        return errors

    def test_missing_release_point_is_visible(self):
        errors = self.run_guard(1, {'errors': ['website: missing release point field previous_internal_commit'], 'findings': []})
        self.assertIn('previous_internal_commit', errors[0])

    def test_only_exact_website_receipt_passes(self):
        receipt = {'ok': True, 'checks': [{'name': 'website', 'candidate': 'a' * 40}],
                   'allowlist_sha256': self.digest}
        self.assertEqual(self.run_guard(0, receipt), [])
        self.assertEqual(self.report['allowlist_sha256'], self.digest)
        self.assertIn('allowlist hash', self.run_guard(0, dict(receipt, allowlist_sha256='0' * 64))[0])
        self.assertIn('working tree differs', self.run_guard(0, receipt, dirty=True)[0])
        receipt['checks'][0]['candidate'] = 'b' * 40
        self.assertTrue(self.run_guard(0, receipt))

    def test_missing_guard_fails(self):
        with patch('shutil.which', return_value=None), patch.dict('os.environ', {'SOLOAS_RELEASE_GUARD': ''}), patch('subprocess.run') as run:
            self.assertIn('release-guard not found', check(Path('/website'), self.allowlist, self.report)[0])
        run.assert_not_called()

    def test_environment_guard_path_is_used(self):
        with patch.dict('os.environ', {'SOLOAS_RELEASE_GUARD': '/custom/release-guard'}), patch('shutil.which') as which:
            receipt = {'ok': True, 'checks': [{'name': 'website', 'candidate': 'a' * 40}],
                       'allowlist_sha256': self.digest}
            self.run_guard(0, receipt, guard_path='/custom/release-guard')
        which.assert_not_called()

    def test_missing_selection_has_no_default(self):
        result = subprocess.run([sys.executable, '-B', str(Path(__file__).with_name('check_site.py'))],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn('--allowlist', result.stderr)

    def test_wrong_repository_is_refused_before_guard(self):
        self.allowlist.write_text(json.dumps({'schema': 1, 'repository': 'soloAS', 'approvals': []}))
        with patch('shutil.which', return_value='/release-guard'), patch('subprocess.run') as run:
            self.assertIn('not for website', check(Path('/website'), self.allowlist, self.report)[0])
        run.assert_not_called()
        self.assertNotIn('allowlist_sha256', self.report)

    def test_uncommitted_policy_rejection_from_guard_is_visible(self):
        errors = self.run_guard(1, {'errors': ['policy must be tracked and committed unchanged at HEAD']})
        self.assertIn('tracked and committed', errors[0])
        self.assertNotIn('allowlist_sha256', self.report)


if __name__ == '__main__':
    unittest.main()
