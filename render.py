from pathlib import Path
from playwright.sync_api import sync_playwright
import re

root = Path(__file__).parent.resolve()
html = (root / 'index.html').read_text()
css = (root / 'styles.css').read_text()
js = (root / 'script.js').read_text()
html = re.sub(r'<link rel="preconnect"[^>]*>', '', html)
html = re.sub(r'<link href="https://fonts.googleapis.com[^>]*>', '', html)
html = html.replace('<link rel="stylesheet" href="styles.css" />', f'<style>{css}</style>')
html = html.replace('<script src="script.js"></script>', f'<script>{js}</script>')

with sync_playwright() as p:
    b = p.chromium.launch(headless=True, executable_path='/usr/bin/chromium', args=['--no-sandbox'])
    for w, h, name in [(1672, 941, 'desktop.png'), (390, 844, 'mobile.png')]:
        page = b.new_page(viewport={'width': w, 'height': h})
        page.set_content(html, wait_until='domcontentloaded', timeout=30000)
        page.screenshot(path=str(root / name), full_page=True)
        page.close()
    b.close()

print('done')
