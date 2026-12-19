"""Run smoke tests against the repository mounted at its Pages project path."""
import argparse
import json
import os
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

from generate import PROJECTS, ROOT

VIEWPORTS = [(390, 844), (768, 1024), (1366, 768), (1920, 1080)]


def assert_layout(page):
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), 'Horizontal overflow'
    broken = page.locator('img').evaluate_all('images => images.filter(i => i.hasAttribute("src") && i.complete && !i.naturalWidth).map(i => i.src)')
    assert not broken, broken


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--url', default='http://127.0.0.1:4371/tech-education-lab/')
    parser.add_argument('--screenshots', type=Path)
    args = parser.parse_args()
    url = args.url.rstrip('/') + '/'
    if args.screenshots:
        args.screenshots.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
        for width, height in VIEWPORTS:
            page = browser.new_page(viewport={'width': width, 'height': height}, color_scheme='light', reduced_motion='reduce')
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.on('response', lambda response: errors.append(f'{response.status} {response.url}')
                    if response.url.startswith(url) and response.status >= 400 else None)
            response = page.goto(url)
            assert response.ok, response.status
            expect(page.locator('.feature-card')).to_have_count(5)
            expect(page.locator('.library-card')).to_have_count(len(PROJECTS))
            assert_layout(page)
            for theme in ('light', 'dark'):
                if theme == 'dark':
                    page.locator('#theme').click()
                    page.reload()
                expect(page.locator('html')).to_have_attribute('data-theme', theme)
                assert_layout(page)
                if args.screenshots:
                    page.locator('.mosaic img').evaluate_all('images => Promise.all(images.map(i => i.decode()))')
                    page.screenshot(path=args.screenshots / f'{width}x{height}-{theme}.png')
            if width == 390:
                page.keyboard.press('Tab')
                expect(page.get_by_role('link', name='本文へ移動')).to_be_focused()
                menu = page.get_by_role('button', name='メニュー')
                menu.focus()
                page.keyboard.press('Enter')
                expect(page.locator('#main-nav')).to_be_visible()
                page.keyboard.press('Escape')
                expect(menu).to_be_focused()
                expect(page.locator('#main-nav')).to_be_hidden()
            search = page.get_by_role('searchbox', name='教材を検索')
            search.fill('歯車')
            expect(page.locator('#result-count')).to_have_text('1件の教材')
            expect(page.locator('.library-card:visible h3')).to_have_text('歯車回転速度シミュレーター')
            search.fill('ｍｉｃｒｏ：ｂｉｔ')
            expect(page.locator('#result-count')).to_have_text('4件の教材')
            page.get_by_role('button', name='材料と加工の技術').click()
            expect(page.locator('#empty-results')).to_be_visible()
            reset = page.get_by_role('button', name='条件をリセット')
            reset.click()
            expect(search).to_be_focused()
            page.locator('#tag').select_option('3DCAD')
            expect(page.locator('#result-count')).to_have_text('1件の教材')
            search.fill('木工')
            expect(page.locator('#result-count')).to_have_text('1件の教材')
            reset.click()
            # Eagerly load every library image so later rows are checked as well.
            page.locator('img').evaluate_all("images => images.forEach(i => i.loading = 'eager')")
            page.locator('img[src]').evaluate_all('images => Promise.all(images.map(i => i.decode()))')
            assert_layout(page)
            assert not errors, errors
            page.close()

        page = browser.new_page(viewport={'width':390,'height':844}, permissions=['clipboard-read', 'clipboard-write'])
        page.goto(url + 'skills/')
        assert_layout(page)
        public_skills = json.loads((ROOT / 'data/skills.json').read_text())
        for skill in public_skills:
            if skill['shareUrl']:
                launch = page.locator('#' + skill['id']).get_by_role('link', name='Geminiでスキルを開く')
                expect(launch).to_be_visible()
                expect(launch).to_have_attribute('href', skill['shareUrl'])
        for role in ('coach', 'idea', 'code', 'program'):
            card = page.locator('#' + role)
            card.locator('button[data-skill-copy]').click()
            expect(card.get_by_role('status')).to_contain_text('コピーしました')
            assert page.evaluate('navigator.clipboard.readText()') == (ROOT / 'skills' / (role + '.txt')).read_text()
        assert not page.locator('a[href*="gemini.google.com/gem/"]').count()
        for project in PROJECTS:
            response = page.goto(f'{url}projects/{project["id"]}/index.html')
            assert response.ok, response.status
            expect(page.locator('h1')).to_have_text(project['title'])
            assert_layout(page)
            if project['screenshot']:
                link = page.locator('[data-zoom]')
                link.focus()
                page.keyboard.press('Enter')
                expect(page.get_by_role('dialog')).to_be_visible()
                page.keyboard.press('Escape')
                expect(page.get_by_role('dialog')).to_be_hidden()
                expect(link).to_be_focused()
            if project['demoStatus'] == 'unverified':
                expect(page.get_by_text('公開未確認', exact=True).first).to_be_visible()
            if project.get('samples'):
                folder = ROOT / 'projects' / project['id'] / 'samples'
                names = {project['samplesArchive']}
                names.update(f'{sample["file"]}.{ext}' for sample in project['samples'] for ext in ('sb3', 'txt'))
                for sample in project['samples']:
                    card = page.locator('.sample-card').filter(has=page.get_by_role('heading', name=sample['title'], exact=True))
                    code = card.locator('pre')
                    expect(code).to_be_hidden()
                    card.get_by_text('コードを表示', exact=True).click()
                    expect(code).to_be_visible()
                    expected = (folder / f'{sample["file"]}.txt').read_text()
                    assert code.text_content() == expected
                    card.get_by_role('button', name='コードをコピー').click()
                    expect(card.get_by_role('status')).to_have_text('コードをコピーしました。')
                    assert page.evaluate('navigator.clipboard.readText()') == expected
                assert_layout(page)
                downloads = page.locator('#samples a[download]')
                expect(downloads).to_have_count(len(names))
                for link in downloads.all():
                    with page.expect_download() as pending:
                        link.click()
                    download = pending.value
                    name = download.suggested_filename
                    assert name in names, name
                    assert download.path().read_bytes() == (folder / name).read_bytes(), name
                    names.remove(name)
                assert not names
        print(json.dumps({'viewports': VIEWPORTS, 'themes': ['light','dark'], 'project_pages': len(PROJECTS),
                          'checks': ['layout', 'image decoding', 'search', 'category and tag filters',
                                     'keyboard navigation', 'reset', 'theme persistence', 'image zoom',
                                     'sample code display, clipboard and downloads']}, ensure_ascii=False))


if __name__ == '__main__':
    main()
