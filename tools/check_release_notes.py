"""Validate public documentation and compare changelogs with cached GitHub releases.

Fetch published releases using gh; fall back to the cache offline. --refresh requires GitHub.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import urljoin, urlsplit

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / 'tools/data/release-bodies.json'
EXCEPTIONS = ROOT / 'tools/data/release-note-exceptions.json'
HEADINGS = {
    'zh': ['版本支持', '新增功能', '修复', '变化', '移除功能', '其他说明'],
    'en': ['Version support', 'New features', 'Fixes', 'Changes', 'Removed features', 'Other notes'],
}
INTERNAL = re.compile(r'\b(?:FDelegateHandleWrapper|FWorldContextWrapper|FGameFeature\w*ContextWrapper)\b')
VERSION = re.compile(r'^## (\d+\.\d+\.\d+)\b.*$', re.M)


def entries(text):
    matches = list(VERSION.finditer(text))
    return {m.group(1): text[m.end():matches[i + 1].start() if i + 1 < len(matches) else len(text)]
            for i, m in enumerate(matches)}


def release_sections(body):
    parts = re.split(r'^# soloAS .*$', body, flags=re.M)
    if len(parts) != 3:
        raise ValueError('expected exactly two language sections')
    return {'en': re.sub(r'\n---\s*$', '', parts[1]).strip(), 'zh': parts[2].strip()}


def normalize(text, lang):
    text = re.sub(r'<!-- generated-release-heading:(?:start|end) -->', '', text)
    text = re.sub(r'^#{2,6} ', '### ', text, flags=re.M)
    def link(match):
        url = urljoin(f'https://soloas.cuviss.com/docs/{lang}/', match.group(2))
        parts = urlsplit(url)
        path = re.sub(r'\.md$', '.html', parts.path)
        return f'[{match.group(1)}]({parts.scheme}://{parts.netloc}{path}' + (f'?{parts.query}' if parts.query else '') + (f'#{parts.fragment}' if parts.fragment else '') + ')'
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, text)
    return text.strip()


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def check(root, cache, exceptions):
    errors = []
    docs = {}
    for lang, allowed in HEADINGS.items():
        docs[lang] = entries((root / f'docs/{lang}/changelog.md').read_text())
        for version, body in docs[lang].items():
            headings = re.findall(r'^#{1,6}\s+(.+?)\s*$', body, re.M)
            indices = [allowed.index(h) for h in headings if h in allowed]
            if len(indices) != len(headings) or indices != sorted(set(indices)):
                errors.append(f'{lang} {version}: nonstandard, duplicate or out-of-order headings: {headings}')
    for version, body in cache['releases'].items():
        try:
            sections = release_sections(body)
        except ValueError as exc:
            errors.append(f'{version}: {exc}')
            continue
        for lang in HEADINGS:
            if version not in docs[lang]:
                errors.append(f'{lang} {version}: published release missing from changelog')
                continue
            actual = normalize(docs[lang][version], lang)
            expected = normalize(sections[lang], lang)
            if actual != expected:
                key = f'{version}/{lang}'
                exception = exceptions.get(key, {})
                if (exception.get('site_sha256') != digest(actual) or
                    exception.get('release_sha256') != digest(expected) or not exception.get('reason')):
                    errors.append(f'{key}: differs from GitHub Release')
    for base, suffix in [('docs', '*.md'), ('site/docs', '*.html')]:
        for path in (root / base).rglob(suffix):
            if 'learn' in path.parts:
                continue
            for match in INTERNAL.finditer(path.read_text()):
                errors.append(f'{path.relative_to(root)}: internal type {match.group()}')
    return errors


def fetch_releases():
    result = subprocess.run(['gh', 'api', 'repos/cuviss-open/soloAS/releases', '--paginate'],
                            capture_output=True, text=True, timeout=10, check=True)
    # gh emits concatenated arrays with --paginate, so decode each page.
    decoder = json.JSONDecoder()
    source = result.stdout.strip()
    releases = []
    while source:
        page, end = decoder.raw_decode(source)
        releases.extend(page)
        source = source[end:].lstrip()
    if not releases:
        raise ValueError('GitHub returned no releases')
    return {'releases': {r['tag_name'].removeprefix('v'): r['body']
                         for r in releases if not r['draft']}}


def load_cache(refresh_required=False):
    try:
        data = fetch_releases()
    except (OSError, subprocess.SubprocessError) as exc:
        if refresh_required:
            raise
        print(f'GitHub unavailable; using release cache ({type(exc).__name__})')
        return json.loads(CACHE.read_text())
    CACHE.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    return data


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--refresh', action='store_true', help='require GitHub to be reachable')
    args = parser.parse_args()
    errors = check(ROOT, load_cache(args.refresh), json.loads(EXCEPTIONS.read_text()))
    for error in errors:
        print(error)
    print(f'Release notes and public docs: {len(errors)} problems')
    return bool(errors)


if __name__ == '__main__':
    raise SystemExit(main())
