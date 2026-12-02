"""Check feature overview entries against the headings of their source pages."""
from pathlib import Path
import re
from collections import Counter
from build_docs import slug

ROOT = Path(__file__).resolve().parents[1]
# Headings at these levels are features unless explicitly listed below.
LEVELS = {
    'extensions': (2,), 'dynamic-modules': (2,),
    'core-manual-bindings': (2, 3), 'auto-binding': (2,),
    'manual-binding-packs': (2,), 'packaging': (2,), 'soloas-menu': (2,),
    'ai-assisted': (2,), 'requirements': (3,),
}
NON_FEATURE = {
    'zh': {
        'dynamic-modules': {'介绍'}, 'core-manual-bindings': {'查找接口与常见用法'},
        'manual-binding-packs': {'安装与选择'},
        'requirements': {'引擎版本', '操作系统'},
    },
    'en': {
        'dynamic-modules': {'Introduction'}, 'core-manual-bindings': {'Finding APIs and common usage'},
        'manual-binding-packs': {'Installation and selection'},
        'requirements': {'Engine version', 'Operating systems'},
    },
}


def check(base=ROOT):
    errors = []
    for lang in ('zh', 'en'):
        docs = base / 'docs' / lang
        overview = (docs / 'features.md').read_text()
        sections = re.split(r'(?m)^## ', overview)[2:]  # skip title and plugin core
        actual = Counter()
        for section in sections:
            group = section.splitlines()[0]
            for line in section.splitlines():
                if not line.startswith('| ') or line.startswith(('| Feature |', '| 功能 |', '| --- |')):
                    continue
                match = re.match(r'^\| \[([^]]+)\]\(([^)#]+)\.md#([^)]*)\) \|', line)
                if not match:
                    errors.append(f'{lang}: invalid feature entry: {line}')
                    continue
                label, page, anchor = match.groups()
                if page not in LEVELS:
                    errors.append(f'{lang}: unexpected feature page {page}')
                    continue
                source = (docs / f'{page}.md').read_text()
                title = re.search(r'^# (.+)$', source, re.M).group(1)
                if group != title:
                    errors.append(f'{lang}: {label}: group {group!r} should be {title!r}')
                headings = [m.group(2) for m in re.finditer(r'^(#{2,3}) (.+)$', source, re.M)]
                if not any(slug(h) == anchor and h == label for h in headings):
                    errors.append(f'{lang}: {label}: target heading or anchor does not match {page}#{anchor}')
                actual[(page, label, anchor)] += 1
        expected = set()
        for page, levels in LEVELS.items():
            source = (docs / f'{page}.md').read_text()
            headings = [m.group(2) for m in re.finditer(r'^(#{2,3}) (.+)$', source, re.M)
                        if len(m.group(1)) in levels]
            excluded = NON_FEATURE[lang].get(page, set())
            for stale in excluded - set(headings):
                errors.append(f'{lang}: stale non-feature whitelist: {page}#{stale}')
            expected.update((page, h, slug(h)) for h in headings if h not in excluded)
        for item in sorted(expected - actual.keys()):
            errors.append(f'{lang}: missing feature entry: {item[0]}#{item[2]} ({item[1]})')
        for item, count in actual.items():
            if item not in expected:
                errors.append(f'{lang}: unexpected feature entry: {item[0]}#{item[2]} ({item[1]})')
            if count != 1:
                errors.append(f'{lang}: duplicate feature entry: {item[0]}#{item[2]}')
    return errors


if __name__ == '__main__':
    problems = check()
    print('\n'.join(problems) if problems else 'Feature overview: 0 problems')
    raise SystemExit(bool(problems))
