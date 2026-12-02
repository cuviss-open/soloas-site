import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

import check_release_notes as c


class ReleaseNotesTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for lang, heading in [('en', 'New features'), ('zh', '新增功能')]:
            path = self.root / 'docs' / lang
            path.mkdir(parents=True)
            (path / 'changelog.md').write_text(f'# Log\n\n## 1.0.0\n\n### {heading}\n\n- Hello.\n')
        (self.root / 'site/docs').mkdir(parents=True)
        self.cache = {'releases': {'1.0.0': '# soloAS 1.0.0\n\n## New features\n\n- Hello.\n\n---\n\n# soloAS 1.0.0\n\n## 新增功能\n\n- Hello.\n'}}

    def test_equal_and_changed_text(self):
        self.assertEqual(c.check(self.root, self.cache, {}), [])
        path = self.root / 'docs/en/changelog.md'
        path.write_text(path.read_text().replace('Hello', 'Changed'))
        self.assertTrue(any('differs' in e for e in c.check(self.root, self.cache, {})))

    def test_bad_heading_and_order(self):
        path = self.root / 'docs/en/changelog.md'
        path.write_text(path.read_text() + '\n### Version support\n\n### Unknown\n')
        self.assertTrue(any('nonstandard' in e for e in c.check(self.root, self.cache, {})))

    def test_links_and_headings_only_are_equivalent(self):
        self.assertEqual(c.normalize('### New features\n\n[Docs](overview.md)', 'en'),
                         c.normalize('## New features\n\n[Docs](https://soloas.cuviss.com/docs/en/overview.html)', 'en'))
        self.assertNotEqual(c.normalize('- One', 'en'), c.normalize('- Two', 'en'))

    def test_internal_types_and_learn_exclusion(self):
        learn = self.root / 'docs/en/learn'
        learn.mkdir()
        (learn / 'article.md').write_text('FDelegateHandleWrapper')
        self.assertEqual(c.check(self.root, self.cache, {}), [])
        (self.root / 'docs/en/guide.md').write_text('FGameFeatureActivatingContextWrapper')
        self.assertTrue(any('internal type' in e for e in c.check(self.root, self.cache, {})))

    def test_exception_is_content_bound(self):
        path = self.root / 'docs/en/changelog.md'
        path.write_text(path.read_text().replace('Hello', 'Changed'))
        actual = c.normalize(c.entries(path.read_text())['1.0.0'], 'en')
        expected = c.normalize(c.release_sections(self.cache['releases']['1.0.0'])['en'], 'en')
        exception = {'1.0.0/en': {'site_sha256': c.digest(actual), 'release_sha256': c.digest(expected), 'reason': 'historical'}}
        self.assertEqual(c.check(self.root, self.cache, exception), [])
        path.write_text(path.read_text().replace('Changed', 'Changed again'))
        self.assertTrue(any('differs' in e for e in c.check(self.root, self.cache, exception)))

    def test_offline_falls_back_and_refresh_requires_network(self):
        cache = self.root / 'cache.json'
        cache.write_text('{"releases": {}}')
        with patch.object(c, 'CACHE', cache), patch.object(c, 'fetch_releases', side_effect=OSError('offline')):
            self.assertEqual(c.load_cache(), {'releases': {}})
            with self.assertRaises(OSError):
                c.load_cache(refresh_required=True)

    def test_missing_release_fails(self):
        self.cache['releases']['1.0.1'] = self.cache['releases']['1.0.0']
        self.assertTrue(any('missing' in e for e in c.check(self.root, self.cache, {})))


if __name__ == '__main__':
    unittest.main()
