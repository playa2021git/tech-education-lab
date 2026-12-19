"""Validate catalogue invariants and all generated local links."""
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import subprocess
import sys

from generate import BY_ID, CATEGORIES, FEATURED, PRACTICES, PROJECTS, RESOURCES, ROOT, generate


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.ids = set()
        self.links = []
        self.feed(html)

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if 'id' in attrs:
            assert attrs['id'] not in self.ids, f"Duplicate id {attrs['id']}"
            self.ids.add(attrs['id'])
        for field in ('href', 'src'):
            if field in attrs:
                self.links.append(attrs[field])
        if tag == 'img':
            assert 'alt' in attrs, attrs
        if attrs.get('target') == '_blank':
            assert {'noopener', 'noreferrer'} <= set(attrs.get('rel', '').split()), attrs


def main():
    assert len(BY_ID) == len(PROJECTS), 'Duplicate project IDs'
    assert len({p['repositoryUrl'] for p in PROJECTS}) == len(PROJECTS)
    assert len({p['displayOrder'] for p in PROJECTS}) == len(PROJECTS)
    assert len({p['featuredOrder'] for p in FEATURED}) == len(FEATURED)
    assert not set(BY_ID).intersection(r['id'] for r in RESOURCES)
    for p in PROJECTS:
        assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', p['id'])
        assert p['category'] in CATEGORIES
        assert p['demoStatus'] in {'verified', 'unverified', 'published'}
        assert set(p['relatedProjects']) <= BY_ID.keys()
        assert p['description'] and p['learningObjectives'] and p['sourceReferences']
        if p['demoStatus'] != 'unverified':
            assert urlsplit(p['demoUrl']).scheme == 'https'
        for shot in p['screenshots']:
            assert (ROOT / shot['file']).is_file() and shot['alt']
            assert shot['width'] > 0 and shot['height'] > 0 and p['screenshotSource']['commit']
    for skill in json.loads((ROOT/'data/skills.json').read_text()):
        url = urlsplit(skill['shareUrl'])
        assert not skill['shareUrl'] or (url.scheme=='https' and url.netloc=='gemini.google.com' and not url.path.startswith('/gem/')), 'Check public Skill URL'
        assert skill['id'] in {'coach','idea','code','program'}
    for row in PRACTICES:
        assert set(row['related']) <= BY_ID.keys()
    for row in RESOURCES:
        assert set(row['projects']) <= BY_ID.keys()

    subprocess.run([sys.executable, str(ROOT / 'scripts/generate.py'), '--check'], check=True)
    pages = {name: Page(html) for name, html in generate().items() if name.endswith('.html')}
    project_files = {str(p.relative_to(ROOT)) for p in (ROOT / 'projects').glob('*/index.html')}
    assert project_files == {f'projects/{p["id"]}/index.html' for p in PROJECTS}, 'Stale project page'
    for name, page in pages.items():
        for url in page.links:
            parts = urlsplit(url)
            if parts.scheme or parts.netloc:
                assert parts.scheme == 'https', (name, url)
                continue
            assert not parts.path.startswith('/'), (name, url)
            target = (ROOT / Path(name).parent / unquote(parts.path)).resolve() if parts.path else ROOT / name
            assert target.is_relative_to(ROOT) and target.is_file(), (name, url)
            if parts.fragment and target.suffix == '.html':
                target_page = pages[str(target.relative_to(ROOT))]
                assert unquote(parts.fragment) in target_page.ids, (name, url)
    print(f'{len(PROJECTS)}教材、代表{len(FEATURED)}教材、技術資料{len(RESOURCES)}件、HTML {len(pages)}ページのデータと内部リンクを検証しました。')


if __name__ == '__main__':
    main()
