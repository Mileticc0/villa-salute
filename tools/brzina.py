"""Merenje brzine svih stranica kao telefon (390 px, CPU 4× sporiji, mreža ~ „Fast 4G“): LCP, CLS, TBT (približno), težina.
Lighthouse nije potreban. Treba php -S na :8000.  Pokretanje: py tools/brzina.py"""
import os, sys, glob
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding='utf-8')
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
B = 'http://localhost:8000/'
pages = sorted(glob.glob('*.html') + glob.glob('sobe/*.html') + glob.glob('en/*.html') + glob.glob('en/rooms/*.html') + [f for d in ('de', 'bg', 'mk', 'ro') for f in glob.glob(d + '/*.html') + glob.glob(d + '/*/*.html')])
if len(sys.argv) > 1: pages = [p for p in pages if sys.argv[1] in p.replace(os.sep, '/')]
INIT = """
window.__lcp=0;window.__cls=0;window.__lt=0;
new PerformanceObserver(l=>{for(const e of l.getEntries())window.__lcp=e.startTime}).observe({type:'largest-contentful-paint',buffered:true});
new PerformanceObserver(l=>{for(const e of l.getEntries())if(!e.hadRecentInput)window.__cls+=e.value}).observe({type:'layout-shift',buffered:true});
new PerformanceObserver(l=>{for(const e of l.getEntries())window.__lt+=Math.max(0,e.duration-50)}).observe({type:'longtask',buffered:true});
"""
rows = []
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for p in pages:
        ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        pg = ctx.new_page(); pg.add_init_script(INIT)
        cdp = ctx.new_cdp_session(pg)
        cdp.send('Network.enable')
        cdp.send('Network.emulateNetworkConditions', {'offline': False, 'latency': 150, 'downloadThroughput': 1.6 * 1024 * 1024 / 8 * 5, 'uploadThroughput': 750 * 1024 / 8})
        cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4})
        url = B + p.replace('\\', '/')
        pg.goto(url, wait_until='load'); pg.wait_for_timeout(1500)
        m = pg.evaluate("""()=>({lcp:window.__lcp,cls:window.__cls,tbt:window.__lt,
          kb:performance.getEntriesByType('resource').reduce((a,r)=>a+(r.transferSize||0),0)/1024 + (performance.getEntriesByType('navigation')[0].transferSize||0)/1024,
          n:performance.getEntriesByType('resource').length})""")
        rows.append((p.replace('\\', '/'), m)); ctx.close()
    br.close()
print('| Stranica | LCP | CLS | TBT (≈) | Preuzeto (prvi ekran + load) | Zahteva |\n|---|---|---|---|---|---|')
for p, m in rows:
    z = lambda ok: '' if ok else ' ⚠'
    print(f"| {p} | {m['lcp']/1000:.2f} s{z(m['lcp']<2500)} | {m['cls']:.3f}{z(m['cls']<.1)} | {m['tbt']:.0f} ms{z(m['tbt']<200)} | {m['kb']:.0f} KB | {m['n']} |")
