"""Ceo tok rezervacije u TEST režimu (treba php -S na :8000 i api/config.php sa 'gateway' => 'test').
1) upit bez plaćanja  2) plaćanje → test banka → uspeh  3) plaćanje → test banka → odbijeno
4) isti termin dok traje plaćanje mora biti zaključan.  Screenshotovi u screenshots/tok/.
Pokretanje:  py tools/test_rezervacija.py [sr|en]
"""
import os, sys, json, re
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
LANG = sys.argv[1] if len(sys.argv) > 1 else 'sr'
B = 'http://localhost:8000'
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from build import url as _url  # noqa
URL = B + _url('rezervacija', LANG)
os.makedirs('screenshots/tok', exist_ok=True)
rez = []


def free_dates(pg, soba, n=2, preskoci=0):
    """Nađe prvi niz od n slobodnih noći (preko API-ja) za sobu, posle 'preskoci' dana."""
    d = pg.evaluate(f"fetch('/api/kalendar.php?soba={soba}').then(r=>r.json())")
    import datetime
    t = datetime.date.today() + datetime.timedelta(days=3 + preskoci)
    while True:
        ok = all((t + datetime.timedelta(days=i)).isoformat() not in d['free'] or d['free'][(t + datetime.timedelta(days=i)).isoformat()] > 0 for i in range(n))
        if ok:
            return t.isoformat(), (t + datetime.timedelta(days=n)).isoformat()
        t += datetime.timedelta(days=1)


def popuni(pg, soba, nacin, od, do, ime='Test'):
    pg.goto(f'{URL}?soba={soba}&od={od}&do={do}')
    pg.wait_for_selector('.day.end')
    pg.fill('#ime', ime); pg.fill('#prezime', 'Gost'); pg.fill('#email', 'test@example.com'); pg.fill('#telefon', '+381 60 000 0000')
    pg.fill('#napomena', 'Automatski test')
    pg.check(f'input[name=nacin][value={nacin}]', force=True)
    pg.check('#uslovi')


with sync_playwright() as pw:
    br = pw.chromium.launch()
    ctx = br.new_context(viewport={'width': 1280, 'height': 900})
    pg = ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.goto(URL)

    # 0) prazna forma → greške
    pg.click('button[type=submit]')
    pg.wait_for_timeout(300)
    rez.append(('Prazna forma prikazuje greške', pg.inner_text('#datumi-err') != '' and pg.get_attribute('#ime', 'aria-invalid') == 'true'))

    # 1) upit
    od, do = free_dates(pg, 'dvokrevetna', 2)
    popuni(pg, 'dvokrevetna', 'upit', od, do)
    pg.click('button[type=submit]')
    pg.wait_for_selector('.alert.ok, .alert.bad', timeout=10000)
    a = pg.inner_text('.alert')
    rez.append(('Upit bez plaćanja: ' + a, 'VS-' in a))
    pg.screenshot(path=f'screenshots/tok/{LANG}-1-upit.png', full_page=False)

    # 2) plaćanje → uspeh
    od, do = free_dates(pg, 'lux', 3, 20)
    popuni(pg, 'lux', 'placanje', od, do)
    pg.screenshot(path=f'screenshots/tok/{LANG}-2-forma.png', full_page=True)
    pg.click('button[type=submit]')
    pg.wait_for_url('**/api/test-banka.php', timeout=10000)
    iznos = pg.inner_text('.ord b')
    pg.screenshot(path=f'screenshots/tok/{LANG}-3-test-banka.png')
    # 2a) dok traje plaćanje: termin zaključan za romantičnu (1 jedinica) proveravamo kasnije; ovde server računa iznos
    pg.click('[data-go="2"]'); pg.click('[data-go="3"]')
    pg.wait_for_url(re.compile(r'(placanje-uspesno|payment-success)'), timeout=10000)
    pg.wait_for_function("document.querySelector('[data-status]').getAttribute('aria-busy')===null")
    d = {k: pg.inner_text(f'dd[data-k={k}]') for k in ('ref', 'oid', 'status', 'auth', 'date', 'room', 'dates', 'amount')}
    rez.append((f'Uspešno plaćanje (avans {iznos}): {json.dumps(d, ensure_ascii=False)}', d['ref'].startswith('VS-') and d['auth'].startswith('TEST')))
    pg.screenshot(path=f'screenshots/tok/{LANG}-4-uspeh.png', full_page=True)

    # 2b) ponovljen povratak (refresh) ne menja ništa / ne šalje opet mejl – provera kroz admin kasnije
    # 3) zaključavanje: romantična (1 jedinica) – drugi gost ne može isti termin dok prvi plaća
    od, do = free_dates(pg, 'romanticna', 2, 40)
    popuni(pg, 'romanticna', 'placanje', od, do)
    pg.click('button[type=submit]')
    pg.wait_for_url('**/api/test-banka.php', timeout=10000)
    ctx2 = br.new_context()
    p2 = ctx2.new_page()
    p2.goto(f'{URL}?soba=romanticna&od={od}&do={do}')
    p2.wait_for_selector('.cal-sum')
    p2.wait_for_timeout(500)
    zak = p2.locator('.day.end').count() == 0
    rez.append(('Termin zaključan dok traje plaćanje (drugi gost ga ne može izabrati)', zak))
    ctx2.close()
    # 4) odbijeno
    pg.click('[data-go="2"]'); pg.click('[data-fail]')
    pg.wait_for_url(re.compile(r'(placanje-neuspesno|payment-failed)'), timeout=10000)
    pg.wait_for_function("document.querySelector('[data-status]').getAttribute('aria-busy')===null")
    d = {k: pg.inner_text(f'dd[data-k={k}]') for k in ('oid', 'status', 'date', 'reason')}
    rez.append((f'Odbijeno plaćanje: {json.dumps(d, ensure_ascii=False)}', 'Odbij' in d['status'] or 'Declin' in d['status']))
    pg.screenshot(path=f'screenshots/tok/{LANG}-5-neuspeh.png', full_page=True)
    # posle odbijanja termin je opet slobodan
    p3 = br.new_context().new_page()
    p3.goto(f'{URL}?soba=romanticna&od={od}&do={do}')
    p3.wait_for_selector('.cal-sum'); p3.wait_for_timeout(500)
    rez.append(('Posle odbijanja termin je opet slobodan', p3.locator('.day.end').count() == 1))

    # 5) lažni povratak bez potpisa
    r = pg.request.post(B + '/api/placanje.php?gw=test&povratak=1', form={'oid': d['oid'], 'ishod': 'ok', 'sig': 'x'}, max_redirects=0)
    rez.append(('Povratak sa lažnim potpisom je odbijen', r.status == 303 and 'neuspes' in r.headers.get('location', '')))
    # 6) status bez potpisa
    r = pg.request.get(B + '/api/status.php?oid=' + d['oid'])
    rez.append(('Status bez potpisa vraća 403', r.status == 403))
    # 7) rezervacija bez CSRF
    r = pg.request.post(B + '/api/rezervacija.php', form={'soba': 'lux'})
    rez.append(('Rezervacija bez CSRF vraća 403', r.status == 403))
    br.close()

for t, ok in rez:
    print(('OK   ' if ok else 'PAD  ') + t)
print('Greške u konzoli:', [e for e in errs if 'favicon' not in e] or 'nema')
