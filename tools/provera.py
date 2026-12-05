"""Provera celog sajta: konzola, horizontalni skrol, slike, interni linkovi + screenshotovi.
Treba lokalni server na :8000 (launch.json „vila-salute“ ili php -S localhost:8000).
Pokretanje:  py tools/provera.py [--shots]
"""
import os, sys, re, json
from urllib.parse import urljoin, urlparse
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, 'tools')
from build import PATHS, LANGS, url, has  # noqa

BASE = 'http://localhost:8000'
WIDTHS = [(1440, 900), (390, 844), (320, 640)]
SHOTS = '--shots' in sys.argv
KEY = ['index', 'sobe', 'lux', 'rezervacija', 'cene', 'galerija', 'kontakt', 'faq']

pages = [(pid, l, url(pid, l)) for pid in PATHS for l in LANGS if has(pid, l)]
problems = []


def exists(path):
    p = urlparse(path).path
    f = p.lstrip('/')
    if f == '' or f.endswith('/'):
        f += 'index.html'
    return os.path.isfile(f)


with sync_playwright() as pw:
    br = pw.chromium.launch()
    for w, h in WIDTHS:
        ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1)
        pg = ctx.new_page()
        errs = []
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('requestfailed', lambda r: errs.append('FAILED ' + r.url) if 'localhost' in r.url else None)
        api404 = []
        pg.on('response', lambda r: (api404.append(r.url) if '/api/' in r.url else errs.append(f'{r.status} {r.url}')) if r.status >= 400 and 'localhost' in r.url else None)
        for pid, l, u in pages:
            errs.clear(); api404.clear()
            pg.goto(BASE + u, wait_until='load')
            # skrol do dna da se učitaju lazy slike
            pg.evaluate('''async()=>{for(let y=0;y<document.body.scrollHeight;y+=350){scrollTo(0,y);await new Promise(r=>setTimeout(r,90))}scrollTo(0,0)}''')
            pg.wait_for_timeout(500)
            info = pg.evaluate('''()=>({
              sx: document.documentElement.scrollWidth - innerWidth,
              wide: [...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>innerWidth+1&&getComputedStyle(e).position!=='fixed'&&!e.closest('.ticker,.lb,.hp,.skip,.ix-stage,.deck')}).slice(0,3).map(e=>e.tagName+'.'+e.className),
              badImg: [...document.images].filter(i=>i.complete&&i.naturalWidth===0&&i.closest('.lb')===null).map(i=>i.currentSrc||i.src),
              links: [...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')),
              h1: document.querySelectorAll('h1').length
            })''')
            tag = f'{w}px {u}'
            if info['sx'] > 0:
                problems.append(f'{tag}: horizontalni skrol {info["sx"]}px {info["wide"]}')
            for b in info['badImg']:
                problems.append(f'{tag}: slika ne radi {b}')
            if info['h1'] != 1:
                problems.append(f'{tag}: h1 = {info["h1"]}')
            skip = len(api404)  # lokalno nema PHP-a: API vraća 404 i to je očekivano
            for e in errs:
                if '[DEMO]' in e:
                    continue
                if skip and 'status of 404' in e:
                    skip -= 1
                    continue
                problems.append(f'{tag}: konzola/mreža: {e}')
            if w == 1440:
                for href in set(info['links']):
                    if href.startswith(('http', 'tel:', 'mailto:', 'viber:', '#')):
                        continue
                    if not exists(urljoin(u, href)):
                        problems.append(f'{u}: pokvaren link {href}')
            if SHOTS and pid in KEY:
                os.makedirs('screenshots/sajt', exist_ok=True)
                name = f'screenshots/sajt/{l}-{pid}-{w}.png'
                pg.screenshot(path=name, full_page=True)
        ctx.close()
    br.close()

print(f'Stranica: {len(pages)} × {len(WIDTHS)} širine')
print('\n'.join(problems) if problems else 'Bez problema.')
