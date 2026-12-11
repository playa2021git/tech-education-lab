"""Capture a verified public route or a local copy after optional UI actions."""
import argparse
from io import BytesIO
import os
from pathlib import Path
from urllib.parse import urlsplit

from PIL import Image
from playwright.sync_api import sync_playwright


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('url', help='public HTTPS URL or locally served HTTP URL')
    parser.add_argument('output', type=Path)
    parser.add_argument('--click', action='append', default=[], help='CSS selector to click; repeat in order')
    parser.add_argument('--ready', help='CSS selector for a visible functional state')
    parser.add_argument('--scroll', help='CSS selector for the section to show at the top')
    args = parser.parse_args()
    if urlsplit(args.url).scheme not in ('http', 'https') or args.output.suffix != '.webp':
        parser.error('Supply an HTTP(S) URL and a .webp output.')
    if args.output.exists():
        parser.error('Output already exists. Capture to a new file and inspect it before replacement.')
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
        page = browser.new_page(viewport={'width': 1600, 'height': 900}, reduced_motion='reduce')
        response = page.goto(args.url, wait_until='load')
        if not response or not response.ok:
            raise SystemExit(f'Navigation failed: {response.status if response else "no response"}')
        for selector in args.click:
            page.locator(selector).first.click()
        if args.ready:
            page.locator(args.ready).first.wait_for()
        if args.scroll:
            page.locator(args.scroll).first.evaluate('(element) => element.scrollIntoView()')
        page.evaluate('document.fonts.ready')
        output = Image.open(BytesIO(page.screenshot())).convert('RGB')
        output.save(args.output, quality=87)
    print(f'{args.output} / 1600×900. 確認後にURL・コミット・撮影日を記録してください。')


if __name__ == '__main__':
    main()
