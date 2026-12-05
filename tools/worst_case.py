"""Break-ui: realni najgori podaci kroz pravi tok (forma → API → uspeh → admin). Samo lokalno, TEST režim.
Pokretanje: py tools/worst_case.py <admin-lozinka>"""
import sys, os, datetime
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding='utf-8')
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
B = 'http://localhost:8000'
IME = 'Aleksandra-Margareta'
PREZIME = 'Wiśniewska-Kowalczyk Đorđević'
EMAIL = 'bartholomew.fitzgerald@northwind-industries-holdings.example.com'
TEL = '+49 (0) 1512 3456 7890'
NAPOMENA = ('Dolazimo oko 02:30 posle leta iz Frankfurta, molim <b>ne zatvarajte</b> recepciju & ostavite ključ. ' * 12)[:1000] + '\nDrugi red.'
os.makedirs('screenshots/break-ui', exist_ok=True)
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for w in (320, 1440):
        pg = br.new_context(viewport={'width': w, 'height': 900}).new_page()
        k = pg.goto(B + '/api/kalendar.php?soba=porodicna').json()
        D = datetime.date.today(); naj = (0, None)   # najduži slobodan niz (do 30 noći) u prozoru od 365 dana
        for st in range(3 + (w // 100) * 7, 330):
            n = 0
            while n < 30 and (D + datetime.timedelta(days=st + n)).isoformat() not in k['free']: n += 1
            if n > naj[0]: naj = (n, D + datetime.timedelta(days=st))
            if n == 30: break
        od = naj[1]; do = od + datetime.timedelta(days=naj[0])
        print(w, 'noći u testu:', naj[0])
        pg.goto(f'{B}/rezervacija.html?soba=porodicna&od={od}&do={do}'); pg.wait_for_function("document.querySelector('[data-s=total]').textContent!=='—'")
        pg.fill('#ime', IME); pg.fill('#prezime', PREZIME); pg.fill('#email', EMAIL); pg.fill('#telefon', TEL); pg.fill('#napomena', NAPOMENA)
        pg.select_option('#gosti', '5'); pg.check('#uslovi')
        sx = pg.evaluate('document.documentElement.scrollWidth-innerWidth')
        print(w, 'forma horiz. skrol:', sx, '| sažetak ukupno:', pg.inner_text('[data-s=total]'), '| avans:', pg.inner_text('[data-s=deposit]'), '| noći:', pg.inner_text('[data-s=nights]'))
        pg.screenshot(path=f'screenshots/break-ui/forma-{w}.png', full_page=True)
        pg.on('response', lambda r: print('   API', r.status, r.url, r.text()[:200]) if 'rezervacija.php' in r.url else None)
        pg.click('button[type=submit]')
        try: pg.wait_for_url('**/test-banka.php', timeout=8000)
        except Exception: print(w, 'NIJE PROŠLO, poruka:', pg.locator('.alert').all_inner_texts()); raise
        pg.click('[data-go="2"]'); pg.click('[data-go="3"]'); pg.wait_for_url('**/placanje-uspesno.html*')
        pg.wait_for_function("document.querySelector('[data-status]').getAttribute('aria-busy')===null")
        print(w, 'uspeh horiz. skrol:', pg.evaluate('document.documentElement.scrollWidth-innerWidth'), '| iznos:', pg.inner_text('dd[data-k=amount]'))
        pg.screenshot(path=f'screenshots/break-ui/uspeh-{w}.png', full_page=True)
    for w in (390, 1440):
        pg = br.new_context(viewport={'width': w, 'height': 900}).new_page()
        pg.goto(B + '/admin/'); pg.fill('input[name=korisnik]', 'admin'); pg.fill('input[name=lozinka]', sys.argv[1]); pg.click('button'); pg.wait_for_selector('table')
        html_ok = pg.locator('td b:has-text("ne zatvarajte")').count() == 0
        print(w, 'admin: HTML iz napomene escapovan:', html_ok, '| tabela šira od strane:', pg.evaluate("document.querySelector('table').scrollWidth > document.querySelector('.tw').clientWidth"), '| strana horiz. skrol:', pg.evaluate('document.documentElement.scrollWidth-innerWidth'))
        pg.screenshot(path=f'screenshots/break-ui/admin-{w}.png', full_page=False)
    br.close()
