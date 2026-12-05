"""Tehnički audit svih stranica (390 px): pristupačnost, kontrast, dodirne zone, naslovi, ID-jevi, meta.
Treba php -S na :8000.  Pokretanje: py tools/audit.py"""
import os, sys, glob, json
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
B = 'http://localhost:8000/'
pages = sorted(glob.glob('*.html') + glob.glob('sobe/*.html') + glob.glob('en/*.html') + glob.glob('en/rooms/*.html') + [f for d in ('de', 'bg', 'mk', 'ro') for f in glob.glob(d + '/*.html') + glob.glob(d + '/*/*.html')])
if len(sys.argv) > 1: pages = [p for p in pages if sys.argv[1] in p.replace(os.sep, '/')]

JS = r"""() => {
const out = [];
const vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && !e.closest('[hidden],[aria-hidden=true],.extra,template'); };
const name = e => (e.getAttribute('aria-label') || e.getAttribute('aria-labelledby') && document.getElementById(e.getAttribute('aria-labelledby'))?.textContent || e.textContent || e.getAttribute('title') || e.querySelector('img[alt]')?.alt || '').trim();
// meta
if (!document.documentElement.lang) out.push('nema lang');
const d = document.querySelector('meta[name=description]')?.content || '';
if (d.length < 70 || d.length > 165) out.push('description dužina ' + d.length);
if (document.title.length > 65) out.push('title dužina ' + document.title.length);
if (document.querySelectorAll('h1').length !== 1) out.push('h1 broj ' + document.querySelectorAll('h1').length);
// naslovi bez preskakanja
let last = 0; document.querySelectorAll('main h1,main h2,main h3,main h4').forEach(h => { const l = +h.tagName[1]; if (last && l > last + 1) out.push('preskočen nivo naslova: ' + h.tagName + ' „' + h.textContent.trim().slice(0, 30) + '“'); last = l; });
// slike
document.querySelectorAll('img').forEach(i => { if (!i.hasAttribute('alt')) out.push('img bez alt: ' + i.src.split('/').pop()); if (!i.getAttribute('width') && !i.closest('picture')?.querySelector('[width]')) out.push('img bez width/height: ' + i.src.split('/').pop()); });
// imena kontrola
document.querySelectorAll('a[href],button,[role=button]').forEach(e => { if (vis(e) && !name(e)) out.push('kontrola bez imena: ' + e.outerHTML.slice(0, 80)); });
document.querySelectorAll('input:not([type=hidden]),select,textarea').forEach(e => { if (e.name === 'website') return; const l = e.id && document.querySelector('label[for="' + e.id + '"]') || e.closest('label') || e.getAttribute('aria-label'); if (!l) out.push('polje bez labele: ' + (e.id || e.name)); });
// ID duplikati
const ids = {}; document.querySelectorAll('[id]').forEach(e => ids[e.id] = (ids[e.id] || 0) + 1); Object.entries(ids).forEach(([k, v]) => v > 1 && out.push('dupli id: ' + k));
// dodirne zone (vidljive, ne u tekstu pasusa)
document.querySelectorAll('a[href],button,input,select,summary,[role=button]').forEach(e => { if (!vis(e) || e.closest('p,li p,.prose,dd,td,.crumbs,footer .legal')) return; if (e.type === 'checkbox' || e.type === 'radio') return; const r = e.getBoundingClientRect(); if (r.height < 40 || r.width < 40) out.push('mala dodirna zona ' + Math.round(r.width) + 'x' + Math.round(r.height) + ': ' + (name(e) || e.outerHTML.slice(0, 50)).slice(0, 40)); });
// kontrast teksta
const rgb = c => { const m = c.match(/[\d.]+/g); return m ? m.map(Number) : [0, 0, 0, 1]; };
const lum = ([r, g, b]) => { const f = v => (v /= 255) <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; return .2126 * f(r) + .7152 * f(g) + .0722 * f(b); };
const bg = e => { while (e) { const s = getComputedStyle(e); if (s.backgroundImage !== 'none' && !/gradient/.test(s.backgroundImage)) return null; const c = rgb(s.backgroundColor); if ((c[3] ?? 1) > .5) return c; e = e.parentElement; } return [255, 255, 255]; };
const seen = new Set();
document.querySelectorAll('body *').forEach(e => {
  if (!vis(e) || e.closest('.cal')) return;
  const t = [...e.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()).map(n => n.textContent.trim()).join(' ');
  if (!t) return;
  const s = getComputedStyle(e); if (+s.opacity < 1) return;
  const b = bg(e); if (!b) return;
  const c = rgb(s.color); if ((c[3] ?? 1) < 1) { const a = c[3]; c[0] = c[0] * a + b[0] * (1 - a); c[1] = c[1] * a + b[1] * (1 - a); c[2] = c[2] * a + b[2] * (1 - a); }
  const L1 = lum(c), L2 = lum(b), cr = (Math.max(L1, L2) + .05) / (Math.min(L1, L2) + .05);
  const big = parseFloat(s.fontSize) >= 24 || (parseFloat(s.fontSize) >= 18.66 && +s.fontWeight >= 700);
  if (cr < (big ? 3 : 4.5)) { const k = s.color + '|' + b + '|' + e.className; if (!seen.has(k)) { seen.add(k); out.push('kontrast ' + cr.toFixed(2) + ' (' + e.tagName.toLowerCase() + '.' + e.className + ') „' + t.slice(0, 30) + '“'); } }
});
return out;
}"""

with sync_playwright() as pw:
    br = pw.chromium.launch()
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, reduced_motion='reduce')
    pg = ctx.new_page()
    sve = {}
    for p in pages:
        pg.goto(B + p.replace('\\', '/')); pg.wait_for_timeout(250)
        pg.evaluate("document.querySelectorAll('.rv').forEach(e=>e.classList.add('in'))")
        for x in pg.evaluate(JS):
            sve.setdefault(x, []).append(p.replace('\\', '/'))
    br.close()
if not sve: print('Bez nalaza.')
for x, ps in sorted(sve.items(), key=lambda kv: -len(kv[1])):
    print(f'[{len(ps):2}] {x}   ← {", ".join(ps[:3])}{" …" if len(ps) > 3 else ""}')
