import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json
parser = argparse.ArgumentParser(description='Check the website and its committed release candidate.')
mode = parser.add_mutually_exclusive_group(required=True)
mode.add_argument('--allowlist', type=Path, help='Internal release: committed website release allowlist JSON')
mode.add_argument('--static-only', action='store_true', help='Public CI: check the site using the committed release notes cache')
args = parser.parse_args()
root=Path(__file__).resolve().parents[1]/'site'
class Page(HTMLParser):
 def __init__(self,path):
  super().__init__();self.ids=set();self.links=[];self.alts={};self.path=path;self.errors=[];self.feed(path.read_text())
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:
   if a['id'] in self.ids:self.errors.append('duplicate id '+a['id'])
   self.ids.add(a['id'])
  if tag in ('a','img','script','link'):
   v=a.get('src' if tag in ('img','script') else 'href')
   if v:self.links.append(v)
  if tag=='link' and a.get('rel')=='alternate':self.alts[a['hreflang']]=a['href']
pages={p.resolve():Page(p) for p in root.rglob('*.html')}; errors=[];checked=0
for path,page in pages.items():
 errors.extend(f'{path.relative_to(root)}: {x}' for x in page.errors)
 for link in page.links:
  u=urlsplit(link)
  if (u.scheme or u.netloc) and u.netloc!='soloas.cuviss.com':continue
  dest=((root / unquote(u.path).lstrip('/')) if u.path.startswith('/') else path.parent / unquote(u.path)).resolve() if u.path else path
  if dest.is_dir():dest=dest/'index.html'
  checked+=1
  if not dest.exists():errors.append(f'{path.relative_to(root)}: missing {link}')
  elif u.fragment and dest in pages and unquote(u.fragment) not in pages[dest].ids:errors.append(f'{path.relative_to(root)}: missing anchor {link}')
 for lang,link in page.alts.items():
  target=(root/urlsplit(link).path.lstrip('/')).resolve()
  if target.is_dir():target=target/'index.html'
  if target not in pages:errors.append(f'{path.relative_to(root)}: invalid alternate {lang}')
  elif lang!='x-default' and page.alts!=pages[target].alts:errors.append(f'{path.relative_to(root)}: nonreciprocal alternate {lang}')
 if set(page.alts)!={'en','zh-CN','x-default'}:errors.append(f'{path.relative_to(root)}: incomplete alternates')
# font sizes: only the six --fs-N variables may be used (see the comment at the top of the page CSS)
import re
FS_DECL=re.compile(r'(?<![\w-])(font-size|font)\s*:\s*([^;}"]+)')
def fs_ok(kind,v):
 v=v.strip()
 if v=='inherit':return True
 if kind=='font':return 'var(--fs-' in v and not re.search(r'\d(px|rem|pt)\b|\d(em)\b',v)
 if re.fullmatch(r'var\(--fs-[1-6]\)',v):return True
 if re.match(r'(clamp|min|max|calc)\(',v) and 'var(--fs-' in v or re.match(r'min\(1em,[\d.]+cqi\)$',v):
  return not re.search(r'\d(px|rem|pt)\b|%',v)
 return False
for path in list(root.rglob('*.html'))+list(root.rglob('*.css')):
 text=path.read_text()
 if path.suffix=='.html':text=' '.join(re.findall(r'<style[^>]*>(.*?)</style>',text,flags=re.S)+re.findall(r'style="([^"]*)"',text))
 for kind,v in FS_DECL.findall(text):
  if not fs_ok(kind,v):errors.append(f'{path.relative_to(root)}: font sizes must use var(--fs-1..6): {kind}:{v.strip()[:40]}')
# Shared public links must agree with the site configuration outside frozen articles.
config = json.loads((root.parent / 'tools/site_config.json').read_text())
for path in pages:
 if 'learn' in path.relative_to(root).parts: continue
 for link in pages[path].links:
  if link.startswith('https://github.com/cuviss-open/soloAS') and not link.startswith(config['links']['repository']):
   errors.append(f'{path.relative_to(root)}: repository link differs from site configuration')
  if link.startswith('https://discord.gg/') and link != config['links']['discord']:
   errors.append(f'{path.relative_to(root)}: Discord link differs from site configuration')
# Release data is rendered from the frozen snapshot; detect manual drift.
import render_support
try:
 render_support.render(render_support.load_snapshot(), check=True)
except (ValueError, SystemExit) as exc:
 errors.append(f'release data mismatch: {exc}')
import render_release
try:
 render_release.run(check=True)
except (ValueError, StopIteration, KeyError) as exc:
 errors.append(f'release asset or license mismatch: {exc}')
import check_features
errors.extend(check_features.check(root.parent))
import check_release_notes
cache = json.loads(check_release_notes.CACHE.read_text()) if args.static_only else check_release_notes.load_cache()
errors.extend(check_release_notes.check(root.parent, cache, json.loads(check_release_notes.EXCEPTIONS.read_text())))
# The release gate checks the exact committed candidate and its registered release points.
def check_release_guard(repository, allowlist, report):
 import hashlib
 import os
 import shutil
 import subprocess
 guard = os.environ.get('SOLOAS_RELEASE_GUARD') or shutil.which('release-guard')
 if not guard:
  return ['release guard failed: release-guard not found (set SOLOAS_RELEASE_GUARD or add it to PATH)']
 try:
  allowlist = allowlist.resolve()
  data = allowlist.read_bytes()
  if json.loads(data).get('repository') != 'website':
   return ['release guard failed: release allowlist is not for website']
  allowlist_sha256 = hashlib.sha256(data).hexdigest()
  candidate = subprocess.run(['git', '-C', str(repository), 'rev-parse', '--verify', 'HEAD^{commit}'], capture_output=True, text=True, check=True).stdout.strip()
  dirty = subprocess.run(['git', '-C', str(repository), 'diff', '--quiet', 'HEAD', '--'], capture_output=True)
  if dirty.returncode not in (0, 1):
   return ['release guard failed: cannot inspect tracked working tree']
  worktree_errors = ['release guard failed: tracked working tree differs from checked HEAD'] if dirty.returncode else []
  result = subprocess.run([guard, 'release', '--repo', 'website', '--repo-path', str(repository),
                           '--candidate', candidate, '--allowlist', str(allowlist), '--json'], capture_output=True, text=True)
  if result.returncode:
   try:
    receipt = json.loads(result.stdout)
    details = receipt.get('errors', [])
    details += [f"{f['kind']}: {f['path']}" for f in receipt.get('findings', [])]
    return worktree_errors + ['release guard failed: ' + ('; '.join(details) or result.stderr.strip() or 'no diagnostic')]
   except (ValueError, KeyError, TypeError):
    return worktree_errors + ['release guard failed: invalid receipt: ' + (result.stderr.strip() or result.stdout.strip())]
  receipt = json.loads(result.stdout)
  if not receipt.get('ok') or not any(c.get('name') == 'website' and c.get('candidate') == candidate for c in receipt.get('checks', [])):
   return worktree_errors + ['release guard failed: receipt does not confirm the website HEAD']
  if receipt.get('allowlist_sha256') != allowlist_sha256 or hashlib.sha256(allowlist.read_bytes()).hexdigest() != allowlist_sha256:
   return worktree_errors + ['release guard failed: receipt does not confirm the website allowlist hash']
  report['allowlist_sha256'] = allowlist_sha256
  return worktree_errors
 except (OSError, subprocess.CalledProcessError, ValueError, TypeError, AttributeError) as exc:
  return [f'release guard failed: {exc}']
report={'pages':len(pages),'local_links':checked}
if not args.static_only:
 errors.extend(check_release_guard(root.parent, args.allowlist, report))
report.update(problems=len(errors), errors=errors)
root.joinpath('links.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False));raise SystemExit(bool(errors))
