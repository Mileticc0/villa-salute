"""Generator sajta Vila Salute (smer D).
Čita i18n/<jezik>.json + assets/img/manifest.json i pravi sve stranice za SR (koren) i EN (/en/).
Novi jezik: dodaj i18n/de.json (iste strukture) i red u LANGS + putanje u PATHS.
Pokretanje (iz korena projekta):  py tools/build.py
"""
import json, html, re, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = 'https://vilasalute.com'
YEAR = datetime.date.today().year
M = json.load(open('assets/img/manifest.json', encoding='utf-8'))
LANGS = ['sr', 'en', 'de', 'bg', 'mk', 'ro']   # de/bg/mk/ro: glavne stranice; pravne i stranice plaćanja vode na EN
LANGS = [l for l in LANGS if os.path.exists(f'i18n/{l}.json')]   # jezik bez prevoda se preskače
L = {l: json.load(open(f'i18n/{l}.json', encoding='utf-8')) for l in LANGS}
DEPOSIT_PCT = 30  # POTVRDITI SA KLIJENTOM – predlog procenta depozita

TEL, TEL_H = '+381 18 262 490', 'tel:+38118262490'
MOB, MOB_H = '+381 65 940 0200', 'tel:+381659400200'
VIBER = 'viber://chat?number=%2B381659400200'
WA = 'https://wa.me/381659400200'
MAIL = 'vilasalutelux@gmail.com'
GMAP = 'https://g.co/kgs/uCFGCev'
GEO = (43.3157606, 21.8577759)   # OpenStreetMap, zgrada Dimitrija Tucovića 153 – POTVRDITI
DIRECTIONS = f'https://www.google.com/maps/dir/?api=1&destination={GEO[0]},{GEO[1]}'


def cmap_data(lang):
    n = L[lang]['pages']['lokacija']['pins']
    return {'c': GEO, 'pins': [
        {'ll': GEO, 't': 'Vila Salute', 'main': 1},
        {'ll': (43.3361090, 21.8573349), 't': n['airport']},
        {'ll': (43.3217769, 21.8954697), 't': n['centre']},
    ]}
BOOKING = 'https://www.booking.com/hotel/rs/guest-house-vila-salute.html'

# ── putanje (id → sr, en) ──
PATHS = {
    'index': ('', 'en/'),
    'sobe': ('sobe.html', 'en/rooms.html'),
    'lux': ('sobe/lux-soba-dzakuzi.html', 'en/rooms/lux-jacuzzi-room.html'),
    'romanticna': ('sobe/romanticna-soba.html', 'en/rooms/romantic-room.html'),
    'porodicna': ('sobe/porodicna-soba.html', 'en/rooms/family-room.html'),
    'trokrevetna': ('sobe/trokrevetna-soba.html', 'en/rooms/triple-room.html'),
    'dvokrevetna': ('sobe/dvokrevetna-soba.html', 'en/rooms/twin-room.html'),
    'rezervacija': ('rezervacija.html', 'en/booking.html'),
    'cene': ('cene.html', 'en/prices.html'),
    'sadrzaji': ('sadrzaji.html', 'en/amenities.html'),
    'galerija': ('galerija.html', 'en/gallery.html'),
    'lokacija': ('lokacija.html', 'en/location.html'),
    'vodic': ('nis-vodic.html', 'en/nis-guide.html'),
    'aerodrom': ('smestaj-blizu-aerodroma-nis.html', 'en/accommodation-near-nis-airport.html'),
    'o-nama': ('o-nama.html', 'en/about.html'),
    'kontakt': ('kontakt.html', 'en/contact.html'),
    'faq': ('cesta-pitanja.html', 'en/faq.html'),
    'dzakuzi': ('sobe-sa-dzakuzijem-nis.html', 'en/rooms-with-jacuzzi-nis.html'),
    'porodice': ('smestaj-za-porodice-nis.html', 'en/family-accommodation-nis.html'),
    'uslovi': ('uslovi-kupovine.html', 'en/terms-of-purchase.html'),
    'otkazivanje': ('otkazivanje-i-povracaj.html', 'en/cancellation-and-refund.html'),
    'privatnost': ('privatnost.html', 'en/privacy.html'),
    'kolacici': ('kolacici.html', 'en/cookies.html'),
    'uspeh': ('placanje-uspesno.html', 'en/payment-success.html'),
    'neuspeh': ('placanje-neuspesno.html', 'en/payment-failed.html'),
    '404': ('404.html', 'en/404.html'),
}
NOINDEX = {'uspeh', 'neuspeh', '404'}

# putanje za dodatne jezike (None/nedostaje → link vodi na englesku verziju)
EXTRA_PATHS = {
    'de': {'index': 'de/', 'sobe': 'de/zimmer.html', 'lux': 'de/zimmer/lux-zimmer-whirlpool.html', 'romanticna': 'de/zimmer/romantisches-zimmer.html',
           'porodicna': 'de/zimmer/familienzimmer.html', 'trokrevetna': 'de/zimmer/dreibettzimmer.html', 'dvokrevetna': 'de/zimmer/zweibettzimmer.html',
           'rezervacija': 'de/buchung.html', 'cene': 'de/preise.html', 'sadrzaji': 'de/ausstattung.html', 'galerija': 'de/galerie.html',
           'lokacija': 'de/anfahrt.html', 'vodic': 'de/nis-reisefuehrer.html', 'aerodrom': 'de/unterkunft-nahe-flughafen-nis.html',
           'o-nama': 'de/ueber-uns.html', 'kontakt': 'de/kontakt.html', 'faq': 'de/faq.html'},
    'bg': {'index': 'bg/', 'sobe': 'bg/stai.html', 'lux': 'bg/stai/luks-staya-dzhakuzi.html', 'romanticna': 'bg/stai/romantichna-staya.html',
           'porodicna': 'bg/stai/semeyna-staya.html', 'trokrevetna': 'bg/stai/triyna-staya.html', 'dvokrevetna': 'bg/stai/dvoyna-staya.html',
           'rezervacija': 'bg/rezervatsiya.html', 'cene': 'bg/tseni.html', 'sadrzaji': 'bg/udobstva.html', 'galerija': 'bg/galeriya.html',
           'lokacija': 'bg/lokatsiya.html', 'vodic': 'bg/nish-putevoditel.html', 'aerodrom': 'bg/nastanyavane-do-letishte-nish.html',
           'o-nama': 'bg/za-nas.html', 'kontakt': 'bg/kontakti.html', 'faq': 'bg/chesti-vaprosi.html'},
    'mk': {'index': 'mk/', 'sobe': 'mk/sobi.html', 'lux': 'mk/sobi/luks-soba-dzakuzi.html', 'romanticna': 'mk/sobi/romanticna-soba.html',
           'porodicna': 'mk/sobi/semejna-soba.html', 'trokrevetna': 'mk/sobi/trokrevetna-soba.html', 'dvokrevetna': 'mk/sobi/dvokrevetna-soba.html',
           'rezervacija': 'mk/rezervacija.html', 'cene': 'mk/ceni.html', 'sadrzaji': 'mk/sodrzini.html', 'galerija': 'mk/galerija.html',
           'lokacija': 'mk/lokacija.html', 'vodic': 'mk/nis-vodic.html', 'aerodrom': 'mk/smestuvanje-blisku-aerodrom-nis.html',
           'o-nama': 'mk/za-nas.html', 'kontakt': 'mk/kontakt.html', 'faq': 'mk/cesti-prasanja.html'},
    'ro': {'index': 'ro/', 'sobe': 'ro/camere.html', 'lux': 'ro/camere/camera-lux-jacuzzi.html', 'romanticna': 'ro/camere/camera-romantica.html',
           'porodicna': 'ro/camere/camera-de-familie.html', 'trokrevetna': 'ro/camere/camera-tripla.html', 'dvokrevetna': 'ro/camere/camera-dubla-twin.html',
           'rezervacija': 'ro/rezervare.html', 'cene': 'ro/preturi.html', 'sadrzaji': 'ro/facilitati.html', 'galerija': 'ro/galerie.html',
           'lokacija': 'ro/locatie.html', 'vodic': 'ro/ghid-nis.html', 'aerodrom': 'ro/cazare-langa-aeroportul-nis.html',
           'o-nama': 'ro/despre-noi.html', 'kontakt': 'ro/contact.html', 'faq': 'ro/intrebari-frecvente.html'},
}
PATHS = {pid: dict(sr=v[0], en=v[1], **{l: EXTRA_PATHS[l].get(pid) for l in EXTRA_PATHS}) for pid, v in PATHS.items()}


def has(pid, lang):
    return PATHS[pid].get(lang) is not None


def url(pid, lang):
    return '/' + (PATHS[pid][lang] if has(pid, lang) else PATHS[pid]['en'])


# ── sobe (podaci nezavisni od jezika; cene sa starog sajta → POTVRDITI) ──
def _seq(prefix, nums):
    return [f'{prefix}-{n:02d}' for n in nums]


ROOMS = {
    'lux': dict(units='7, 8, 9, 10, 11', n=5, max=2, price=50, img='lux-soba-dzakuzi-13',
                gal=_seq('lux-soba-dzakuzi', [13, 2, 8, 19, 10, 22, 16, 5]) +
                _seq('lux-soba-dzakuzi', [i for i in range(1, 29) if i not in (13, 2, 8, 19, 10, 22, 16, 5)]) +
                _seq('lux-kupatilo', range(1, 11))),
    'romanticna': dict(units='6', n=1, max=2, price=38, img='romanticna-soba-01',
                       gal=_seq('romanticna-soba', [1, 2])),
    'porodicna': dict(units='1', n=1, max=5, price=50, img='porodicna-soba-01',
                      gal=_seq('porodicna-soba', [1, 2, 3]) + _seq('porodicna-kupatilo', [1, 2])),
    'trokrevetna': dict(units='4, 5', n=2, max=3, price=33, img='trokrevetna-soba-01',
                        gal=_seq('trokrevetna-soba', [1, 2, 3, 4]) + _seq('trokrevetna-kupatilo', [1, 2, 3, 4])),
    'dvokrevetna': dict(units='2, 3', n=2, max=2, price=28, img='dvokrevetna-soba-04',
                        gal=_seq('dvokrevetna-soba', [4, 1, 2, 3, 5, 6]) + _seq('dvokrevetna-kupatilo', [1, 2, 3, 4, 5])),
}
ROOM_IDS = list(ROOMS)
HD_IMG = {r: ('lux-soba-dzakuzi-hd' if r == 'lux' else r + '-soba-hd') for r in ROOM_IDS}   # veća rezolucija, lista soba na početnoj
PRICE_NOTE = '<!-- POTVRDITI CENE: sa starog sajta, period važenja nije naveden -->'

OBJ_ALT = {
    'zgrada-spolja-1': ('Vila Salute u Nišu noću, natpis na fasadi', 'Vila Salute in Niš at night, sign on the facade'),
    'zgrada-spolja-2': ('Ulaz u Vilu Salute u Nišu uveče', 'The entrance to Vila Salute in Niš in the evening'),
    'zgrada-spolja-3': ('Vila Salute danju, fasada i suncobran u dvorištu', 'Vila Salute by day, facade and a parasol in the courtyard'),
    'dvoriste-1': ('Popločano dvorište sa zelenilom u Vili Salute u Nišu', 'Paved courtyard with greenery at Vila Salute in Niš'),
    'recepcija-1': ('Prijemni prostor Vile Salute sa aparatom za kafu', 'Reception area at Vila Salute with a coffee machine'),
    'ulaz-hodnik-1': ('Ulazni hol i stepenice u Vili Salute', 'Entrance hall and stairs at Vila Salute'),
    'stepeniste-1': ('Stepenište u Vili Salute', 'Staircase at Vila Salute'),
    'detalj-orhideja-1': ('Detalj iz Vile Salute: orhideja na prozoru', 'Detail at Vila Salute: an orchid by the window'),
    'detalj-vrata-1': ('Detalj iz Vile Salute: vrata sobe', 'Detail at Vila Salute: a room door'),
    'hero-lux-dnevni': ('Dnevni deo lux sobe u Vili Salute u Nišu', 'Living area of a lux room at Vila Salute in Niš'),
}


def room_of(name):
    for rid in ROOM_IDS:
        if name.startswith(rid) or (rid == 'lux' and name.startswith('lux')):
            return rid
    return None


def alt(name, lang):
    if name in OBJ_ALT:
        return OBJ_ALT[name][LANGS.index(lang)] if lang in ('sr', 'en') else L[lang]['objAlt'][name]
    T = L[lang]
    rid = room_of(name)
    m = M[name]
    note = m['napomena']
    d = T['ui']['desc']
    if m['kat'] == 'kupatilo':
        key = 'bath'
    elif 'đakuzi' in note:
        key = 'jacuzzi'
    elif 'dnevni' in note:
        key = 'living'
    elif 'pogled' in note:
        key = 'view'
    elif 'TV' in note and 'krevet' not in note:
        key = 'tv'
    elif 'krevet' in note or 'spavaći' in note:
        key = 'bed'
    elif 'detalj' in note:
        key = 'detail'
    else:
        key = 'room'
    desc = d[key]
    num = re.search(r'soba (\d+)', note)
    if num:
        desc += f", {T['ui']['room1'].lower()} {T['ui']['no']} {num.group(1)}" if lang == 'sr' else f", {T['ui']['room1'].lower()} {num.group(1)}"
    return T['ui']['altTpl'].replace('{room}', T['rooms'][rid]['name']).replace('{desc}', desc)


# ── pomoćne ──
IMG = '/assets/img/'


def srcset(name, ext):
    return ', '.join(f'{IMG}{name}-{w}.{ext} {w}w' for w in M[name]['sirine'])


def pic(name, alt_txt, sizes, cls='', eager=False):
    m = M[name]
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return (f'<picture{c}><source type="image/webp" srcset="{srcset(name, "webp")}" sizes="{sizes}">'
            f'<img src="{IMG}{name}-{m["sirine"][0]}.jpg" srcset="{srcset(name, "jpg")}" sizes="{sizes}" '
            f'width="{m["w"]}" height="{m["h"]}" alt="{html.escape(alt_txt)}" {load}></picture>')


def lb_btn(name, lang, sizes, cls='', extra='', cat=''):
    full = f'{IMG}{name}-{M[name]["sirine"][-1]}.webp'
    c = f' class="{cls}"' if cls else ''
    dc = f' data-cat="{cat}"' if cat else ''
    return (f'<button type="button"{c}{dc} data-full="{full}" data-srcset="{srcset(name, "webp")}">'
            f'<span class="sr">{L[lang]["ui"]["openPhoto"]}</span>{pic(name, alt(name, lang), sizes, "ph")}{extra}</button>')


def strip(s):
    return re.sub(r'<[^>]+>', '', s).replace('&nbsp;', ' ').strip()


def price_txt(n, lang):
    return L[lang]['ui']['priceTpl'].replace('{n}', str(n))


def guests_txt(n, lang):
    u = L[lang]['ui']
    w = u['guests1'] if n == 1 else (u['guests2'] if n < 5 else u['guests5'])
    return f'{n} {w}'


def units_txt(rid, lang):
    u = L[lang]['ui']
    r = ROOMS[rid]
    word = u['room1'] if r['n'] == 1 else u['roomN']
    return f'{word} {u["no"]} {r["units"]}' if lang == 'sr' else f'{word} {r["units"]}'


ICON = {
    'tel': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3.5h3.2l1.6 4.2-2.1 1.5a11 11 0 0 0 7.1 7.1l1.5-2.1 4.2 1.6V19a1.5 1.5 0 0 1-1.6 1.5C10.6 20 4 13.4 3.5 5.1A1.5 1.5 0 0 1 5 3.5Z"/></svg>',
    'chat': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5.5A1.5 1.5 0 0 1 5.5 4h13A1.5 1.5 0 0 1 20 5.5v9a1.5 1.5 0 0 1-1.5 1.5H10l-4.5 4v-4h0A1.5 1.5 0 0 1 4 14.5Z"/></svg>',
    'cal': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15.5" rx="1.5"/><path d="M3.5 9.5h17M8 3v4M16 3v4"/></svg>',
    'arrow': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6"/></svg>',
    'left': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H6M11 6l-6 6 6 6"/></svg>',
    'star': '<svg class="star" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2v20M2 12h20M4.9 4.9l14.2 14.2M19.1 4.9 4.9 19.1"/></svg>',
    'pause': '<svg viewBox="0 0 24 24" aria-hidden="true"><path class="i-pause" d="M9 6v12M15 6v12"/><path class="i-play" d="M8 5.5v13l11-6.5z"/></svg>',
    'ok': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
    'x': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>',
    'pin': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0 1 13 0c0 4.8-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/></svg>',
    'lock': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="10.5" width="14" height="10" rx="1.5"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/></svg>',
}
LOGO = ('<svg viewBox="0 0 172 40" role="img" aria-label="Vila Salute"><text x="0" y="29" font-family="Instrument Serif, Georgia, serif" '
        'font-size="31" fill="currentColor">Vila Salute</text></svg>')
# POTVRDITI: tekstualni logotip je predlog umesto starog logoa; u finalu tekst pretvoriti u putanje.


def fill(s, lang):
    for k in ('otkazivanje', 'uslovi', 'privatnost', 'kolacici', 'lux', 'porodicna', 'dvokrevetna', 'trokrevetna', 'rezervacija', 'kontakt'):
        s = s.replace('{' + k + '}', url(k, lang))
    s = s.replace('{pct}', str(DEPOSIT_PCT))
    return s


def todo(s):
    return re.sub(r'\[(OD KLIJENTA[^\]]*|PROVERITI)\]', r'<span class="todo">[\1]</span><!-- OD KLIJENTA -->', s)


# ── delovi strane ──
def header(pid, lang):
    T, u = L[lang], L[lang]['ui']
    links = ''.join(f'<li><a href="{url(i, lang)}"{" aria-current=\"page\"" if (i == pid or (i == "sobe" and pid in ROOMS)) else ""}>{t}</a></li>'
                    for i, t in T['nav'])
    opts = ''.join(
        f'<li><a href="{url(pid, l) if has(pid, l) else url("index", l)}" lang="{L[l]["htmlLang"]}" hreflang="{l}"'
        f'{" aria-current=\"true\"" if l == lang else ""}><b>{L[l]["label"]}</b> {L[l]["name"]}</a></li>' for l in LANGS)
    langs = (f'<details class="lang-dd"><summary><span class="sr">{u["langPick"]}: </span>{T["label"]}'
             f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 10l5 5 5-5"/></svg></summary><ul>{opts}</ul></details>')
    return f'''<a class="skip" href="#glavno">{u["skip"]}</a>
<header class="site-head">
  <div class="wrap head-row">
    <a class="logo" href="{url("index", lang)}" aria-label="{u["logoAria"]}">{LOGO}</a>
    <nav class="nav" id="meni" aria-label="{u["mainNav"]}">
      <ul>{links}</ul>
      {langs}
    </nav>
    <a class="btn btn-small" href="{url("rezervacija", lang)}">{u["book"]}</a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="meni"><span class="sr">{u["menu"]}</span><i></i><i></i><i></i></button>
  </div>
</header>'''


def actionbar(lang):
    u = L[lang]['ui']
    return f'''<nav class="actionbar" aria-label="{u["quick"]}">
  <a href="{MOB_H}">{ICON["tel"]}<span>{u["call"]}</span></a>
  <a href="{VIBER}">{ICON["chat"]}<span>{u["viber"]}</span></a>
  <a class="ab-main" href="{url("rezervacija", lang)}">{ICON["cal"]}<span>{u["book"]}</span></a>
</nav>'''


def footer(lang):
    T, u = L[lang], L[lang]['ui']
    col = lambda items: ''.join(f'<li><a href="{url(i, lang)}"{"" if has(i, lang) else " hreflang=\"en\""}>{t}{"" if has(i, lang) else " (EN)"}</a></li>' for i, t in items)
    return f'''<footer class="site-foot">
  <div class="wrap">
    <div class="foot-top">
      <div>
        <p class="foot-name">Vila Salute</p>
        <p class="muted" style="margin-top:16px">Dimitrija Tucovića 153<br>18000 Niš, {u["country"]}</p>
        <p class="muted" style="margin-top:12px">{u["reception"]}<br>{u["checkout"]} <!-- POTVRDITI SA KLIJENTOM --></p>
      </div>
      <div class="foot-contact">
        <h2>{u["footContact"]}</h2>
        <p><a href="{TEL_H}">{TEL}</a><br><a href="{MOB_H}">{MOB}</a></p>
        <p><a href="{VIBER}">{u["viber"]}</a> · <a href="{WA}" rel="noopener">{u["whatsapp"]}</a></p>
        <p><a href="mailto:{MAIL}">{MAIL}</a></p>
      </div>
      <nav aria-label="{u["footPages"]}"><h2>{u["footPages"]}</h2><ul>{col(T["footNav"])}</ul></nav>
      <nav aria-label="{u["footMore"]}"><h2>{u["footMore"]}</h2><ul>{col(T["footMore"])}</ul></nav>
    </div>
    <div class="pay">
      <p class="lbl">{u["footPay"]}</p>
      <!-- POTVRDITI SA BANKOM: zvanični logotipi kartica i 3-D Secure (fajlovi od banke) i linkovi ka njima -->
      <a href="https://rs.visa.com/" rel="noopener">VISA</a>
      <a href="https://www.mastercard.rs/" rel="noopener">Mastercard</a>
      <span class="card-badge">Maestro</span>
      <a href="https://www.dinacard.nbs.rs/" rel="noopener">DinaCard</a>
      <span class="card-badge">Visa Secure</span>
      <span class="card-badge">Mastercard ID Check</span>
    </div>
    <div class="foot-legal">
      <p>© {YEAR} {u["footRights"]}</p>
      <ul>{col(T["legalNav"])}</ul>
    </div>
  </div>
</footer>'''


def crumbs(trail, lang):
    u = L[lang]['ui']
    items = [(u['home'], url('index', lang))] + trail
    lis = ''.join(f'<li><a href="{h}">{t}</a></li>' if k < len(items) - 1 else f'<li><span aria-current="page">{t}</span></li>'
                  for k, (t, h) in enumerate(items))
    return f'<nav aria-label="{u["crumbsAria"]}"><ol class="crumbs">{lis}</ol></nav>'


def page_head(p, lang, trail, extra=''):
    return f'''<header class="page-head"><div class="wrap">
  {crumbs(trail, lang)}
  <h1 id="h1">{p["h1"]}</h1>
  <p class="lead">{p["lead"]}</p>{extra}
</div></header>'''


def breadcrumb_ld(trail, lang):
    u = L[lang]['ui']
    items = [(u['home'], url('index', lang))] + trail
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': k + 1, 'name': strip(t), 'item': BASE + h} for k, (t, h) in enumerate(items)]}


def lodging_ld(lang):
    T = L[lang]
    return {
        '@type': 'LodgingBusiness', '@id': BASE + '/#lodging', 'name': 'Vila Salute',
        'description': T['pages']['index']['description'], 'url': BASE + url('index', lang),
        'telephone': '+38118262490', 'email': MAIL,
        'address': {'@type': 'PostalAddress', 'streetAddress': 'Dimitrija Tucovića 153', 'addressLocality': 'Niš',
                    'postalCode': '18000', 'addressCountry': 'RS'},
        'geo': {'@type': 'GeoCoordinates', 'latitude': GEO[0], 'longitude': GEO[1]},
        'image': [BASE + IMG + n + '-1024.jpg' for n in ('hero-lux-dnevni', 'lux-soba-dzakuzi-13')] + [BASE + IMG + 'zgrada-spolja-3-1280.jpg'],
        'hasMap': GMAP, 'sameAs': [BOOKING], 'priceRange': '€28–€60', 'numberOfRooms': 11,
        'checkoutTime': '14:00', 'knowsLanguage': ['sr', 'en', 'hr', 'mk'],
        'paymentAccepted': 'Visa, Mastercard, Maestro, DinaCard', 'currenciesAccepted': 'RSD, EUR',
        'amenityFeature': [{'@type': 'LocationFeatureSpecification', 'name': f, 'value': True} for f in T['facts'][:6]],
        'petsAllowed': None,
    }


def ld_json(graph):
    for g in graph:
        if isinstance(g, dict):
            for k in [k for k, v in g.items() if v is None]:
                del g[k]
    data = {'@context': 'https://schema.org', '@graph': graph}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace('</', '<\\/') + '</script>'


def ui_js(lang, extra=None):
    u = L[lang]['ui']
    keys = ['copied', 'errReq', 'errEmail', 'formOk', 'formErr', 'tickerPause', 'tickerPlay', 'gallery', 'close', 'prev', 'next']
    d = {k: u[k] for k in keys}
    s = '<script>window.VS_T=' + json.dumps(d, ensure_ascii=False) + ';'
    if extra:
        s += 'window.VS_BOOK=' + json.dumps(extra, ensure_ascii=False) + ';'
    return s + '</script>'


def book_data(lang, room=None):
    T = L[lang]
    return {
        'lang': lang, 'api': '/api/', 'pct': DEPOSIT_PCT, 'room': room,
        'book': url('rezervacija', lang), 'ok': url('uspeh', lang), 'fail': url('neuspeh', lang),
        'rooms': {r: {'name': T['rooms'][r]['name'], 'price': ROOMS[r]['price'], 'units': ROOMS[r]['n'], 'max': ROOMS[r]['max']} for r in ROOM_IDS},
        'cal': T['ui']['cal'], 'from': T['ui']['from'],
        'msg': {k: T['pages']['rezervacija'][k] for k in ('errDates', 'errRoom', 'errTerms', 'sending', 'inqOk', 'apiDown', 'sumEmpty', 'submitPay', 'submitInq')},
        'bookDates': T['ui']['bookDates'],
    }


def page(pid, lang, body, trail=None, ld=None, book=None, scripts=''):
    T = L[lang]
    p = T['pages'][pid] if pid in T['pages'] else None
    title = p['title'] if p else ''
    desc = p['description'] if p else ''
    if pid in ROOMS:
        r = T['rooms'][pid]
        title = T['ui']['roomTitle'].replace('{name}', r['name'])
        desc = strip(r['lead'])
    canon = BASE + url(pid, lang)
    alts = ''.join(f'<link rel="alternate" hreflang="{l}" href="{BASE + url(pid, l)}">' for l in LANGS if has(pid, l))
    alts += f'<link rel="alternate" hreflang="x-default" href="{BASE + url(pid, "sr")}">'
    robots = '<meta name="robots" content="noindex, follow">' if pid in NOINDEX else ''
    og_img = BASE + IMG + (ROOMS[pid]['img'] + '-1280.jpg' if pid in ROOMS and 1280 in M[ROOMS[pid]['img']]['sirine'] else 'hero-lux-dnevni-1024.jpg')
    graph = []
    if trail is not None:
        graph.append(breadcrumb_ld(trail, lang))
    graph += ld or []
    other = [L[l]['ogLocale'] for l in LANGS if l != lang and has(pid, l)]
    body = todo(fill(body, lang))
    return f'''<!DOCTYPE html>
<html lang="{T["htmlLang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{robots}<link rel="canonical" href="{canon}">
{alts}
<meta property="og:type" content="website"><meta property="og:site_name" content="Vila Salute">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{og_img}">
<meta property="og:locale" content="{T["ogLocale"]}">{"".join(f'<meta property="og:locale:alternate" content="{o}">' for o in other)}
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F3EEE6">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/instrument-serif-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/geist-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css">
<script>document.documentElement.classList.add('js')</script>
{ld_json(graph) if graph else ''}
</head>
<body>
{header(pid, lang)}
<main id="glavno">
{body}
</main>
{footer(lang)}
{actionbar(lang)}
{ui_js(lang, book)}
<script src="/assets/js/site.js" defer></script>
{scripts}
</body>
</html>
'''


# ── kartica sobe ──
def room_card(rid, lang, tag='h3', wide=False):
    T, u = L[lang], L[lang]['ui']
    r, R = T['rooms'][rid], ROOMS[rid]
    sizes = '(min-width:800px) 700px, 100vw' if wide else '(min-width:800px) 580px, 100vw'
    inner = (f'<{tag}>{r["name"]}</{tag}><p class="facts">{guests_txt(R["max"], lang)} · {r["beds"]} · {r["special"]}</p>'
             f'<div class="row"><span class="price">{price_txt(R["price"], lang)}</span>{PRICE_NOTE}'
             f'<span class="link">{u["seeRoom"]} {ICON["arrow"]}</span></div>')
    if wide:
        inner = f'<div>{inner}</div>'
    return f'<a class="room-card{" wide" if wide else ""}" href="{url(rid, lang)}">{pic(R["img"], alt(R["img"], lang), sizes, "ph rv")}{inner}</a>'


def reviews_deck(lang):
    T, u = L[lang], L[lang]['ui']
    p = T['pages']['index']
    revs = T['reviews']
    cards = ''.join(
        f'<figure class="card" aria-hidden="{"false" if k == 0 else "true"}"><blockquote style="margin:0"><q lang="{r[3]}">{r[2]}</q></blockquote>'
        f'<figcaption class="who"><b>{r[0]}</b> · {r[1]}<br><span>{u["booking"]}</span></figcaption></figure>' for k, r in enumerate(revs))
    return f'''<section class="sec night" aria-labelledby="h-rec">
  <div class="wrap rev-grid">
    <div class="rev-side">
      <h2 id="h-rec" class="h2">{p["revH"]}</h2>
      <p>{p["revP"]}</p>
      <div class="rev-ctrl">
        <button class="rbtn" type="button" data-dir="-1"><span class="sr">{u["prevReview"]}</span>{ICON["left"]}</button>
        <button class="rbtn" type="button" data-dir="1"><span class="sr">{u["nextReview"]}</span>{ICON["arrow"]}</button>
        <span class="count" aria-live="polite">1 / {len(revs)}</span>
      </div>
      <p><a class="link" href="{BOOKING}" rel="noopener">{u["allReviews"]}</a></p>
    </div>
    <div class="deck">{cards}</div>
  </div>
</section>'''


def close_sec(lang):
    p, u = L[lang]['pages']['index'], L[lang]['ui']
    return f'''<section class="sec close" aria-labelledby="h-close">
  <div class="wrap">
    <h2 id="h-close" class="big">{p["closeA"]} <i>{p["closeB"]}</i></h2>
    <div class="close-row"><a class="btn" href="{url("rezervacija", lang)}">{u["bookRoom"]} {ICON["arrow"]}</a><a class="tel" href="{MOB_H}">{MOB}</a></div>
  </div>
</section>'''


# ═════════════ STRANICE ═════════════
def p_index(lang):
    T, u = L[lang], L[lang]['ui']
    p = T['pages']['index']
    items = ''.join(f'''<li class="ix-item{" on" if i == 0 else ""}" data-i="{i}"><a href="{url(rid, lang)}" data-cena="{price_txt(ROOMS[rid]["price"], lang)}" data-jed="{units_txt(rid, lang)}">
  <span class="no">0{i + 1}</span><h3>{T["rooms"][rid]["name"]}</h3><span class="price">{price_txt(ROOMS[rid]["price"], lang)}</span>{PRICE_NOTE}
  <p class="facts">{guests_txt(ROOMS[rid]["max"], lang)} · {T["rooms"][rid]["beds"]} · {T["rooms"][rid]["special"]}</p>
  {pic(HD_IMG[rid], alt(HD_IMG[rid], lang), "100vw", "ph")}
</a></li>''' for i, rid in enumerate(ROOM_IDS))
    stage = ''.join(pic(HD_IMG[rid], '', '(min-width:1000px) 640px, 1px', 'on' if i == 0 else '') for i, rid in enumerate(ROOM_IDS))
    facts = ''.join(f'<li>{f}{ICON["star"]}</li>' for f in T['facts'])
    why = ''.join(f'<li><span class="nr">0{i + 1}</span><span>{w}</span></li>' for i, w in enumerate(p['why']))
    bento = ''.join(f'<a href="{url("galerija", lang)}">{pic(n, alt(n, lang), "(min-width:900px) 40vw, 50vw", "ph rv")}</a>'
                    for n in ('dvoriste-1', 'zgrada-spolja-1', 'lux-kupatilo-03', 'recepcija-1', 'lux-soba-dzakuzi-17'))
    body = f'''
<section class="hero" aria-labelledby="h1">
  <div class="hero-media">{pic("hero-lux-dnevni", alt("hero-lux-dnevni", lang), "100vw", "", eager=True)}</div>
  <div class="hero-card">
    <h1 id="h1"><span class="ln"><span>{p["h1a"]}</span></span><span class="ln"><span><i>{p["h1b"]}</i></span></span></h1>
    <p>{p["lead"]}</p>
    <div class="hero-cta"><a class="btn" href="{url("rezervacija", lang)}" data-main-cta>{u["bookRoom"]} {ICON["arrow"]}</a><a class="link" href="#sobe">{u["seeRooms"]}</a></div>
  </div>
</section>

<section class="ticker" aria-label="{u["tickerAria"]}">
  <div class="ticker-track"><ul>{facts}</ul><ul aria-hidden="true">{facts}</ul></div>
  <button class="ticker-btn" type="button" aria-pressed="false"><span class="sr">{u["tickerPause"]}</span>{ICON["pause"]}</button>
</section>

<section class="sec" id="sobe" aria-labelledby="h-sobe">
  <div class="wrap">
    <div class="sec-head"><h2 id="h-sobe">{p["roomsH"]}</h2><p>{p["roomsP"]}</p></div>
    <div class="index">
      <ul class="ix-list">{items}</ul>
      <div class="ix-stage" aria-hidden="true">{stage}<div class="tag"><span class="dot"></span><span class="val"><b>{price_txt(ROOMS["lux"]["price"], lang)}</b> · {units_txt("lux", lang)}</span></div></div>
    </div>
    <p class="note" style="margin-top:24px">{u["priceNote"]}</p>
  </div>
</section>

<section class="sec flush-top" aria-labelledby="h-why">
  <div class="wrap why-grid">
    {pic("zgrada-spolja-2", alt("zgrada-spolja-2", lang), "(min-width:900px) 460px, 100vw", "ph rv why-ph")}
    <div>
      <h2 id="h-why" class="h2">{p["whyH"]}</h2>
      <ul class="list-num rv-list">{why}</ul>
      <p style="margin-top:28px"><a class="link" href="{url("sadrzaji", lang)}">{p["whyLink"]} {ICON["arrow"]}</a></p>
    </div>
  </div>
</section>

<section class="sec flush-top" aria-labelledby="h-kuca">
  <div class="wrap">
    <div class="sec-head"><h2 id="h-kuca">{p["houseH"]}</h2><a class="link" href="{url("galerija", lang)}">{p["houseLink"]} {ICON["arrow"]}</a></div>
    <div class="bento">{bento}</div>
  </div>
</section>

{reviews_deck(lang)}

<section class="sec" aria-labelledby="h-loc">
  <div class="wrap split">
    {pic("zgrada-spolja-3", alt("zgrada-spolja-3", lang), "(min-width:900px) 560px, 100vw", "ph rv")}
    <div>
      <h2 id="h-loc" class="h3">{p["locH"]}</h2>
      <p style="margin-top:20px;max-width:46ch">{p["locP"]}</p>
      <p style="margin-top:20px"><a class="link" href="{url("lokacija", lang)}">{p["locLink"]} {ICON["arrow"]}</a></p>
    </div>
  </div>
</section>

{close_sec(lang)}
'''
    graph = [{'@type': 'WebSite', '@id': BASE + '/#website', 'name': 'Vila Salute', 'url': BASE + '/', 'inLanguage': LANGS},
             {'@type': 'Organization', '@id': BASE + '/#org', 'name': 'Vila Salute', 'url': BASE + '/', 'email': MAIL,
              'telephone': '+38118262490', 'logo': BASE + '/assets/favicon.svg'},
             lodging_ld(lang)]
    return page('index', lang, body, trail=None, ld=graph)


def p_sobe(lang):
    T, u = L[lang], L[lang]['ui']
    p = T['pages']['sobe']
    trail = [(T['nav'][0][1], url('sobe', lang))]
    cards = ''.join(room_card(r, lang, 'h2', wide=(i == 0)) for i, r in enumerate(ROOM_IDS))
    ticks = ''.join(f'<li>{f}</li>' for f in T['roomFeatures'])
    body = page_head(p, lang, trail) + f'''
<section class="sec flush-top" aria-label="{p["h1"] and strip(p["h1"])}">
  <div class="wrap"><div class="rooms-grid">{cards}</div>
  <p class="note" style="margin-top:40px">{u["priceNote"]}</p></div>
</section>
<section class="sec surface" aria-labelledby="h-cmp">
  <div class="wrap split">
    <div><h2 id="h-cmp" class="h3">{p["compare"]}</h2><p class="muted" style="margin-top:16px;max-width:40ch">{p["compareP"]}</p>
    <p style="margin-top:24px"><a class="link" href="{url("cene", lang)}">{T["nav"][1][1]} {ICON["arrow"]}</a></p></div>
    <ul class="ticks">{ticks}</ul>
  </div>
</section>
{close_sec(lang)}'''
    ld = [{'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': BASE + url(r, lang), 'name': T['rooms'][r]['name']} for i, r in enumerate(ROOM_IDS)]}]
    return page('sobe', lang, body, trail, ld)


def p_room(rid, lang):
    T, u = L[lang], L[lang]['ui']
    r, R = T['rooms'][rid], ROOMS[rid]
    heads, facts = T['roomHeads'], T['roomFacts']
    trail = [(T['nav'][0][1], url('sobe', lang)), (r['name'], url(rid, lang))]
    gal = R['gal']
    few = len(gal) < 5
    btns = []
    for k, n in enumerate(gal):
        sizes = '(min-width:900px) 600px, 100vw' if k == 0 else '(min-width:900px) 300px, 50vw'
        extra = f'<span class="more" aria-hidden="true">+{len(gal) - 5} {u["morePhotos"]}</span>' if (k == 4 and len(gal) > 5) else ''
        btns.append(lb_btn(n, lang, sizes, 'extra' if k >= 5 else '', extra))
    price = price_txt(R['price'], lang)
    price_cell = price + (' ' + f'<small class="muted">({r["priceNote"]})</small>' if r.get('priceNote') else '') + PRICE_NOTE
    rows = [(facts['guests'], guests_txt(R['max'], lang)), (facts['beds'], r['beds']), (facts['special'], r['special']),
            (facts['units'], f'{R["n"]} ({units_txt(rid, lang)})'), (facts['size'], '[OD KLIJENTA]'), (facts['price'], price_cell)]
    table = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in rows)
    ticks = ''.join(f'<li>{f}</li>' for f in T['roomFeatures'])
    body_p = ''.join(f'<p>{x}</p>' for x in r['body'])
    others = ''.join(room_card(o, lang) for o in ROOM_IDS if o != rid)
    book_href = f'{url("rezervacija", lang)}?soba={rid}'
    body = page_head({'h1': r['h1'], 'lead': r['lead']}, lang, trail) + f'''
<section class="sec flush-top" aria-label="{heads["gallery"]}">
  <div class="wrap"><div class="gal{" few" if few else ""}" data-lightbox>{"".join(btns)}</div></div>
</section>
<section class="sec flush-top">
  <div class="wrap detail">
    <div>
      <h2 class="h3">{heads["about"]}</h2>
      <div class="prose" style="margin-top:20px">{body_p}</div>
      <h2 class="h3" style="margin-top:56px">{heads["equip"]}</h2>
      <ul class="ticks">{ticks}</ul>
      <h2 class="h3" style="margin-top:56px">{heads["facts"]}</h2>
      <table class="facts-table">{table}</table>
    </div>
    <aside class="book-box" aria-label="{u["book"]}">
      <p class="from">{price} <small>/ {u["perNight"]}</small></p>{PRICE_NOTE}
      <a class="btn" href="{book_href}" data-main-cta>{u["bookThis"]} {ICON["arrow"]}</a>
      <ul><li>{u["reception"]}</li><li>{u["checkout"]} <!-- POTVRDITI SA KLIJENTOM --></li><li><a class="inline-link" href="{MOB_H}">{MOB}</a> · Viber · WhatsApp</li></ul>
    </aside>
  </div>
</section>
<section class="sec surface" aria-labelledby="h-cal">
  <div class="wrap">
    <div class="sec-head"><h2 id="h-cal">{heads["cal"]}</h2><p>{u["priceNote"]}</p></div>
    <div class="cal" data-cal data-room="{rid}"><p class="muted">{u["cal"]["loading"]}</p></div>
  </div>
</section>
<section class="sec" aria-labelledby="h-other">
  <div class="wrap">
    <div class="sec-head"><h2 id="h-other">{heads["other"]}</h2><a class="link" href="{url("sobe", lang)}">{u["allRooms"]} {ICON["arrow"]}</a></div>
    <div class="rooms-grid">{others}</div>
  </div>
</section>'''
    ld = [{'@type': 'HotelRoom', 'name': r['name'], 'description': strip(r['lead']), 'url': BASE + url(rid, lang),
           'image': [BASE + IMG + n + f'-{M[n]["sirine"][-1]}.jpg' for n in gal[:4]],
           'occupancy': {'@type': 'QuantitativeValue', 'maxValue': R['max'], 'unitCode': 'C62'},
           'bed': r['beds'], 'amenityFeature': [{'@type': 'LocationFeatureSpecification', 'name': f, 'value': True} for f in T['roomFeatures']],
           'containedInPlace': {'@id': BASE + '/#lodging'},
           # cene sa starog sajta – POTVRDITI SA KLIJENTOM
           'offers': {'@type': 'Offer', 'url': BASE + url('rezervacija', lang) + '?soba=' + rid, 'priceCurrency': 'EUR',
                      'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': R['price'], 'priceCurrency': 'EUR',
                                             'unitCode': 'DAY', 'unitText': T['ui']['perNight']}}}]
    return page(rid, lang, body, trail, ld, book=book_data(lang, rid), scripts='<script src="/assets/js/kalendar.js" defer></script>')


def p_rezervacija(lang):
    T, u = L[lang], L[lang]['ui']
    p = T['pages']['rezervacija']
    trail = [(strip(p['h1']), url('rezervacija', lang))]
    pick = ''.join(f'<label><input type="radio" name="soba" value="{r}"{" checked" if i == 0 else ""}><b>{T["rooms"][r]["name"]}</b>'
                   f'<span>{price_txt(ROOMS[r]["price"], lang)} · {guests_txt(ROOMS[r]["max"], lang)}</span></label>' for i, r in enumerate(ROOM_IDS))
    f = lambda i, lab, typ='text', req=True, ac='', hint='': (
        f'<div class="field"><label for="{i}">{lab}{"" if req else ""}</label>'
        + (f'<span class="hint" id="{i}-hint">{hint}</span>' if hint else '')
        + f'<input id="{i}" name="{i}" type="{typ}"{" required" if req else ""}{f" autocomplete=\"{ac}\"" if ac else ""}'
        + (f' aria-describedby="{i}-hint {i}-err"' if hint else f' aria-describedby="{i}-err"') + f'><span class="err" id="{i}-err"></span></div>')
    body = page_head(p, lang, trail) + f'''
<section class="sec flush-top">
  <div class="wrap">
  <form id="rez-forma" class="book-grid" novalidate>
    <div class="steps">
      <fieldset class="step" style="border:0;padding:0;margin:0"><legend class="sr">{p["s1"]}</legend>
        <h2 aria-hidden="true"><span class="nr">01</span>{p["s1"]}</h2>
        <div class="rooms-pick">{pick}</div>
        <p class="err" id="soba-err" style="color:var(--bad)"></p>
      </fieldset>
      <div class="step">
        <h2><span class="nr">02</span>{p["s2"]}</h2>
        <div class="cal" data-cal data-in-form><p class="muted">{u["cal"]["loading"]}</p></div>
        <p class="err" id="datumi-err" style="color:var(--bad);margin-top:12px"></p>
      </div>
      <div class="step">
        <h2><span class="nr">03</span>{p["s3"]}</h2>
        <div class="form">
          <div class="row2">{f("ime", p["fName"], ac="given-name")}{f("prezime", p["fSurname"], ac="family-name")}</div>
          <div class="row2">{f("email", p["fEmail"], "email", ac="email")}{f("telefon", p["fPhone"], "tel", ac="tel", hint=p["fPhoneHint"])}</div>
          <div class="field"><label for="gosti">{p["fGuests"]}</label><select id="gosti" name="gosti"></select></div>
          <div class="field"><label for="napomena">{p["fNote"]}</label><span class="hint" id="napomena-hint">{p["fNoteHint"]}</span><textarea id="napomena" name="napomena" aria-describedby="napomena-hint"></textarea></div>
          <div class="hp" aria-hidden="true"><label for="website">Website</label><input id="website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
        </div>
      </div>
      <fieldset class="step" style="border:0;padding:0;margin:0"><legend class="sr">{p["s4"]}</legend>
        <h2 aria-hidden="true"><span class="nr">04</span>{p["s4"]}</h2>
        <div class="choice">
          <label><input type="radio" name="nacin" value="placanje" checked><span><b>{p["payTitle"]}</b><span>{p["payText"]} <!-- POTVRDITI SA KLIJENTOM: procenat depozita --></span></span></label>
          <label><input type="radio" name="nacin" value="upit"><span><b>{p["inqTitle"]}</b><span>{p["inqText"]}</span></span></label>
        </div>
        <label class="check" style="margin-top:24px"><input type="checkbox" id="uslovi" name="uslovi" required aria-describedby="uslovi-err"><span>{p["terms"]}</span></label>
        <p class="err" id="uslovi-err" style="color:var(--bad);margin-top:8px"></p>
        <p class="note" style="margin-top:20px">{p["secure"]}</p>
        <div class="alert" role="status" style="margin-top:20px"></div>
        <button class="btn" type="submit" style="margin-top:24px" data-main-cta>{p["submitPay"]} {ICON["arrow"]}</button>
      </fieldset>
    </div>
    <aside class="summary" aria-labelledby="h-sum">
      <h2 id="h-sum" class="h3">{p["sumTitle"]}</h2>
      <p class="muted sum-empty" style="margin-top:12px">{p["sumEmpty"]}</p>
      <dl>
        <dt>{p["sumRoom"]}</dt><dd data-s="room">—</dd>
        <dt>{p["sumIn"]}</dt><dd data-s="in">—</dd>
        <dt>{p["sumOut"]}</dt><dd data-s="out">—</dd>
        <dt>{p["sumNights"]}</dt><dd data-s="nights">—</dd>
        <dt>{p["sumPrice"]}</dt><dd data-s="price">—</dd>
      </dl>
      <div class="total"><span>{p["sumTotal"]}</span><b data-s="total">—</b></div>
      <p class="muted" style="margin-top:8px;display:flex;justify-content:space-between"><span>{p["sumDeposit"]}</span><span data-s="deposit">—</span></p>
      <p class="note" style="margin-top:16px">{p["convNote"]}</p>
    </aside>
  </form>
  </div>
</section>'''
    return page('rezervacija', lang, body, trail, book=book_data(lang), scripts='<script src="/assets/js/kalendar.js" defer></script>')


def p_cene(lang):
    T, u = L[lang], L[lang]['ui']
    p = T['pages']['cene']
    trail = [(strip(p['h1']), url('cene', lang))]
    rows = ''.join(f'<tr><td class="rn"><a href="{url(r, lang)}">{T["rooms"][r]["name"]}</a></td><td>{guests_txt(ROOMS[r]["max"], lang)}</td>'
                   f'<td>{T["rooms"][r]["beds"]}{"<br><small class=muted>" + T["rooms"]["lux"]["priceNote"] + "</small>" if r == "lux" else ""}</td>'
                   f'<td class="price">{price_txt(ROOMS[r]["price"], lang)}{PRICE_NOTE}</td></tr>' for r in ROOM_IDS)
    terms = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in p['terms'])
    body = page_head(p, lang, trail) + f'''
<section class="sec flush-top">
  <div class="wrap">
    <table class="ptable"><thead><tr><th scope="col">{p["thRoom"]}</th><th scope="col">{p["thGuests"]}</th><th scope="col">{p["thBeds"]}</th><th scope="col">{p["thPrice"]}</th></tr></thead><tbody>{rows}</tbody></table>
    <p class="note" style="margin-top:20px">{u["priceNote"]}</p>
    <p style="margin-top:24px"><a class="btn" href="{url("rezervacija", lang)}" data-main-cta>{u["bookRoom"]} {ICON["arrow"]}</a></p>
  </div>
</section>
<section class="sec flush-top" aria-labelledby="h-terms">
  <div class="wrap">
    <div class="sec-head"><h2 id="h-terms">{p["termsH"]}</h2></div>
    <dl class="terms">{terms}</dl>
  </div>
</section>'''
    return page('cene', lang, body, trail)


def p_sadrzaji(lang):
    T = L[lang]
    p = T['pages']['sadrzaji']
    trail = [(strip(p['h1']), url('sadrzaji', lang))]
    groups = ''.join(f'''<section class="sec tight" aria-labelledby="g{i}"><div class="wrap">
  <h2 id="g{i}" class="h3" style="margin-bottom:24px">{g[0]}</h2>
  <dl class="terms">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in g[1])}</dl>
</div></section>''' for i, g in enumerate(p['groups']))
    body = page_head(p, lang, trail) + f'<div class="page-photo">{pic("dvoriste-1", alt("dvoriste-1", lang), "100vw", "", eager=True)}</div>' + groups + close_sec(lang)
    return page('sadrzaji', lang, body, trail)


def gallery_cat(n):
    k = M[n]['kat']
    if k == 'kupatilo':
        return 'kupatila'
    if n in ('dvoriste-1', 'zgrada-spolja-3'):
        return 'dvoriste'
    if k == 'objekat':
        return 'objekat'
    return 'sobe'


def p_galerija(lang):
    T, u = L[lang], L[lang]['ui']
    p = T['pages']['galerija']
    trail = [(strip(p['h1']), url('galerija', lang))]
    order = ['dvoriste-1', 'zgrada-spolja-3'] + [n for r in ROOM_IDS for n in ROOMS[r]['gal']] + \
            [n for n in M if M[n]['kat'] == 'objekat' and n not in ('dvoriste-1', 'zgrada-spolja-3')]
    seen = []
    for n in order:
        if n not in seen and not n.startswith('hero'):
            seen.append(n)
    btns = ''.join(lb_btn(n, lang, '(min-width:900px) 400px, 50vw', cat=gallery_cat(n)) for n in seen)
    fl = ''.join(f'<button type="button" data-cat="{c}" aria-pressed="{"true" if c == "sve" else "false"}">{t}</button>' for c, t in u['cat'].items())
    body = page_head(p, lang, trail) + f'''
<section class="sec flush-top" aria-label="{strip(p["h1"])}">
  <div class="wrap">
    <div class="filters" role="group" aria-label="{L[lang]["ui"]["galleryFilter"]}">{fl}</div>
    <div class="masonry" data-lightbox>{btns}</div>
  </div>
</section>'''
    return page('galerija', lang, body, trail)


def p_lokacija(lang):
    T = L[lang]
    p = T['pages']['lokacija']
    trail = [(strip(p['h1']), url('lokacija', lang))]
    ways = ''.join(f'<article><h2>{a}</h2><div><p>{b}</p></div></article>' for a, b in p['ways'])
    body = page_head(p, lang, trail) + f'''
<section class="sec flush-top">
  <div class="wrap">
    <div class="cmap" data-cmap='{json.dumps(cmap_data(lang), ensure_ascii=False)}'>
      <div class="cmap-view" role="region" aria-label="{p["mapAria"]}" tabindex="0"><div class="cmap-tiles"></div><div class="cmap-pins"></div><p class="cmap-attr">&copy; <a href="https://www.openstreetmap.org/copyright" rel="noopener">OpenStreetMap</a></p></div>
      <div class="cmap-ctrl"><button type="button" data-z="1" aria-label="{p["zoomIn"]}">+</button><button type="button" data-z="-1" aria-label="{p["zoomOut"]}">&minus;</button><button type="button" data-z="0" aria-label="{p["recenter"]}">{ICON["pin"]}</button></div>
      <div class="cmap-card">
        <p class="addr">Dimitrija Tucovića 153<br>18000 Niš</p>
        <div class="cmap-act"><a class="btn" href="{DIRECTIONS}" rel="noopener">{p["directions"]} {ICON["arrow"]}</a><a class="link" href="{GMAP}" rel="noopener">{p["openMaps"]}</a></div>
      </div>
    </div>
    <!-- POTVRDITI SA KLIJENTOM: pozicija na mapi je iz OpenStreetMap-a (zgrada br. 153) -->
  </div>
</section>
<section class="sec flush-top"><div class="wrap guide">{ways}</div></section>
<section class="sec flush-top"><div class="wrap">{pic("zgrada-spolja-3", alt("zgrada-spolja-3", lang), "(min-width:1200px) 1200px, 100vw", "ph rv page-ph")}</div></section>
{close_sec(lang)}'''
    return page('lokacija', lang, body, trail, [lodging_ld(lang)])


def p_vodic(lang):
    T = L[lang]
    p = T['pages']['vodic']
    trail = [(strip(p['h1']), url('vodic', lang))]
    places = ''.join(f'<article><h2>{a}</h2><div><p>{b}</p><p class="note">{p["check"]}</p></div></article>' for a, b in p['places'])
    body = page_head(p, lang, trail) + f'''
<section class="sec flush-top"><div class="wrap guide">{places}</div></section>
<section class="sec surface" aria-labelledby="h-stay"><div class="wrap split">
  <h2 id="h-stay" class="h2">{p["closeH"]}</h2>
  <div class="prose"><p>{p["closeP"]}</p><p style="margin-top:24px"><a class="btn" href="{url("rezervacija", T["lang"])}">{T["ui"]["bookRoom"]} {ICON["arrow"]}</a></p></div>
</div></section>'''
    ld = [{'@type': 'ItemList', 'name': strip(p['h1']), 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'item': {'@type': 'TouristAttraction', 'name': a, 'description': strip(b),
                                                          'address': {'@type': 'PostalAddress', 'addressLocality': 'Niš', 'addressCountry': 'RS'}}}
        for i, (a, b) in enumerate(p['places'])]}]
    return page('vodic', lang, body, trail, ld)


def p_aerodrom(lang):
    T, u = L[lang], L[lang]['ui']
    p = T['pages']['aerodrom']
    trail = [(strip(p['h1']), url('aerodrom', lang))]
    blocks = ''.join(f'<article><h2>{a}</h2><div><p>{b}</p></div></article>' for a, b in p['blocks'])
    cta = f'<div class="head-cta"><a class="btn" href="{url("rezervacija", lang)}" data-main-cta>{u["bookRoom"]} {ICON["arrow"]}</a></div>'
    body = page_head(p, lang, trail, cta) + f'''<div class="page-photo">{pic("zgrada-spolja-1", alt("zgrada-spolja-1", lang), "100vw", "", eager=True)}</div>
<section class="sec"><div class="wrap guide">{blocks}</div></section>
<section class="sec flush-top" aria-labelledby="h-r"><div class="wrap split">
  <h2 id="h-r" class="h2">{p["roomsH"]}</h2><div class="prose"><p>{p["roomsP"]}</p></div>
</div></section>
{close_sec(lang)}'''
    return page('aerodrom', lang, body, trail, [lodging_ld(lang)])


def p_onama(lang):
    T, u = L[lang], L[lang]['ui']
    p = T['pages']['o-nama']
    trail = [(strip(p['h1']), url('o-nama', lang))]
    blocks = ''.join(f'<article><h2>{a}</h2><div><p>{b}</p></div></article>' for a, b in p['blocks'])
    revs = ''.join(f'<blockquote><q lang="{r[3]}">{r[2]}</q><p class="who"><b>{r[0]}</b> · {r[1]} · {u["booking"]}</p></blockquote>' for r in T['reviews'])
    olds = ''.join(f'<blockquote><p class="para">{r[2]}</p><p class="who"><b>{r[0]}</b> · {r[1]} · {u["oldSite"]}</p><!-- POTVRDITI SA KLIJENTOM: da li je recenzija prava; parafraza, ne citat --></blockquote>' for r in T['oldReviews'])
    body = page_head(p, lang, trail) + f'''<div class="page-photo">{pic("ulaz-hodnik-1", alt("ulaz-hodnik-1", lang), "100vw", "", eager=True)}</div>
<section class="sec"><div class="wrap guide">{blocks}</div></section>
<section class="sec flush-top" aria-labelledby="h-rv"><div class="wrap">
  <div class="sec-head"><h2 id="h-rv">{T["pages"]["index"]["revH"]}</h2><a class="link" href="{BOOKING}" rel="noopener">{u["allReviews"]} {ICON["arrow"]}</a></div>
  <div class="rev-list">{revs}{olds}</div>
</div></section>
{close_sec(lang)}'''
    return page('o-nama', lang, body, trail)


def p_kontakt(lang):
    T, u = L[lang], L[lang]['ui']
    p = T['pages']['kontakt']
    trail = [(strip(p['h1']), url('kontakt', lang))]
    row = lambda k, v, href, copy: (f'<div class="copy-row"><span class="k">{k}</span><a class="v" href="{href}">{v}</a>'
                                   f'<button class="copy-btn" type="button" data-copy="{copy}">{u["copy"]}</button></div>')
    rows = (row(p['kTel'], TEL, TEL_H, TEL) + row(p['kMob'], MOB, MOB_H, MOB) + row(p['kMail'], MAIL, f'mailto:{MAIL}', MAIL)
            + row(p['kAddr'], 'Dimitrija Tucovića 153, Niš', GMAP, 'Dimitrija Tucovića 153, 18000 Niš'))
    fld = lambda i, lab, typ='text', req=True, ac='', hint='': (
        f'<div class="field"><label for="{i}">{lab}</label>' + (f'<span class="hint" id="{i}-hint">{hint}</span>' if hint else '')
        + (f'<textarea id="{i}" name="{i}"' if typ == 'textarea' else f'<input id="{i}" name="{i}" type="{typ}"')
        + (' required' if req else '') + (f' autocomplete="{ac}"' if ac else '')
        + f' aria-describedby="{(i + "-hint ") if hint else ""}{i}-err">' + ('</textarea>' if typ == 'textarea' else '')
        + f'<span class="err" id="{i}-err"></span></div>')
    body = page_head(p, lang, trail) + f'''
<section class="sec flush-top">
  <div class="wrap split">
    <div>
      {rows}
      <p style="margin-top:28px;display:flex;flex-wrap:wrap;gap:12px"><a class="btn btn-ghost btn-small" href="{VIBER}">{u["viber"]}</a><a class="btn btn-ghost btn-small" href="{WA}" rel="noopener">{u["whatsapp"]}</a></p>
    </div>
    <div>
      <h2 class="h3" style="margin-bottom:24px">{p["formH"]}</h2>
      <form id="kontakt-forma" class="form" novalidate>
        <div class="hp" aria-hidden="true"><label for="k-website">Website</label><input id="k-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
        {fld("k-ime", p["fName"], ac="name")}
        <div class="row2">{fld("k-email", p["fEmail"], "email", ac="email")}{fld("k-tel", p["fPhone"], "tel", req=False, ac="tel")}</div>
        {fld("k-poruka", p["fMsg"], "textarea", hint=p["fMsgHint"])}
        <label class="check"><input type="checkbox" id="k-saglasnost" name="saglasnost" required aria-describedby="k-saglasnost-err"><span>{p["fConsent"]}</span></label>
        <span class="err" id="k-saglasnost-err" style="color:var(--bad);font-size:.875rem"></span>
        <div class="alert" role="status"></div>
        <p><button class="btn" type="submit">{p["send"]} {ICON["arrow"]}</button></p>
      </form>
    </div>
  </div>
</section>'''
    return page('kontakt', lang, body, trail, [lodging_ld(lang)])


def p_faq(lang):
    T = L[lang]
    p = T['pages']['faq']
    trail = [(strip(p['h1']), url('faq', lang))]
    items = ''.join(f'<details><summary>{q}<span class="pm" aria-hidden="true"></span></summary><div class="ans"><p>{a}</p></div></details>' for q, a, _ in p['items'])
    body = page_head(p, lang, trail) + f'<section class="sec flush-top"><div class="narrow faq">{items}</div></section>' + close_sec(lang)
    ld = [{'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip(fill(a, lang))}}
                                              for q, a, ok in p['items'] if ok]}]
    return page('faq', lang, body, trail, ld)


def p_legal(pid, lang):
    T = L[lang]
    p = T['pages'][pid]
    trail = [(strip(p['h1']), url(pid, lang))]
    body = page_head(p, lang, trail) + f'<section class="sec flush-top"><div class="wrap"><div class="prose">{"".join(p["body"])}</div></div></section>'
    return page(pid, lang, body, trail)


def p_status(pid, lang):
    T = L[lang]
    p = T['pages'][pid]
    ok = pid == 'uspeh'
    rows = ''.join(f'<dt>{a}</dt><dd data-k="{k}">—</dd>' for a, k in p['rows'])
    retry = '' if ok else f'<p><a class="btn" href="{url("rezervacija", lang)}">{p["retry"]} {ICON["arrow"]}</a></p>'
    body = f'''<section class="page-head"><div class="wrap status">
  <span class="ico {"ok" if ok else "bad"}">{ICON["ok" if ok else "x"]}</span>
  <h1 id="h1" style="font:400 clamp(2.6rem,6vw,4.6rem)/.98 var(--serif)">{p["h1"]}</h1>
  <p class="lead" style="color:var(--muted);font-size:1.1875rem">{p["lead"]}</p>
  <dl class="receipt" data-status="{pid}" aria-busy="true">{rows}</dl>
  <p class="note" data-loading>{p["loading"]}</p>
  <p class="note">{p["note"]}</p>
  {retry}
</div></section>'''
    return page(pid, lang, body, None, scripts='<script src="/assets/js/kalendar.js" defer></script>', book=book_data(lang))


def p_404(lang):
    T, u = L[lang], L[lang]['ui']
    p = T['pages']['404']
    links = ''.join(f'<li><a class="link" href="{url(i, lang)}">{t} {ICON["arrow"]}</a></li>'
                    for i, t in [('index', u['home'])] + [x for x in T['nav'] if x[0] in ('sobe', 'cene', 'kontakt')] + [('rezervacija', u['book'])])
    body = f'''<section class="page-head"><div class="wrap"><h1 id="h1">{p["h1"]}</h1><p class="lead">{p["lead"]}</p>
<ul style="margin-top:32px;display:grid;gap:4px">{links}</ul></div></section>'''
    return page('404', lang, body, None)


# ═════════════ IZLAZ ═════════════
def write(pid, lang, content):
    path = PATHS[pid][lang]
    if path == '' or path.endswith('/'):
        path += 'index.html'
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    open(path, 'w', encoding='utf-8', newline='\n').write(content)
    return path


def p_local(pid, lang, rooms, photo):
    """Lokalna landing stranica: blokovi činjenica + kartice soba (samo SR/EN, bez izmišljenih podataka)."""
    T, u = L[lang], L[lang]['ui']
    p = T['pages'][pid]
    trail = [(strip(p['h1']), url(pid, lang))]
    blocks = ''.join(f'<article><h2>{a}</h2><div><p>{b}</p></div></article>' for a, b in p['blocks'])
    cards = ''.join(room_card(r, lang, 'h3', wide=(i == 0)) for i, r in enumerate(rooms))
    cta = f'<div class="head-cta"><a class="btn" href="{url("rezervacija", lang)}" data-main-cta>{u["bookRoom"]} {ICON["arrow"]}</a></div>'
    body = page_head(p, lang, trail, cta) + f'''<div class="page-photo">{pic(photo, alt(photo, lang), "100vw", "", eager=True)}</div>
<section class="sec"><div class="wrap guide">{blocks}</div></section>
<section class="sec flush-top" aria-labelledby="h-r"><div class="wrap">
  <div class="sec-head"><h2 id="h-r">{p["roomsH"]}</h2></div>
  <div class="rooms-grid">{cards}</div>
  <p class="note" style="margin-top:40px">{u["priceNote"]}</p>
</div></section>
{close_sec(lang)}'''
    ld = [lodging_ld(lang), {'@type': 'ItemList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'url': BASE + url(r, lang), 'name': T['rooms'][r]['name']} for i, r in enumerate(rooms)]}]
    return page(pid, lang, body, trail, ld)


LOCAL_PAGES = {
    'dzakuzi': lambda l: p_local('dzakuzi', l, ['lux', 'romanticna'], 'lux-soba-dzakuzi-08'),
    'porodice': lambda l: p_local('porodice', l, ['porodicna', 'trokrevetna'], 'porodicna-soba-02'),
}
PAGE_IMGS = {}


def collect_imgs(pid, content):
    """Najveći JPG svake fotografije sa stranice → za mapu slika (image sitemap)."""
    out = []
    for n in re.findall(r'/assets/img/([a-z0-9-]+?)-\d+\.(?:jpg|webp)', content):
        if n in M and n not in out:
            out.append(n)
    PAGE_IMGS.setdefault(pid, out)


def sitemap():
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" '
           'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    today = datetime.date.today().isoformat()
    for pid in PATHS:
        if pid in NOINDEX:
            continue
        ls = [l for l in LANGS if has(pid, l)]
        for l in ls:
            out.append(f'  <url><loc>{BASE + url(pid, l)}</loc><lastmod>{today}</lastmod>')
            for l2 in ls:
                out.append(f'    <xhtml:link rel="alternate" hreflang="{l2}" href="{BASE + url(pid, l2)}"/>')
            out.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE + url(pid, "sr")}"/>')
            for n in PAGE_IMGS.get(pid, [])[:1000]:
                out.append(f'    <image:image><image:loc>{BASE}{IMG}{n}-{M[n]["sirine"][-1]}.jpg</image:loc></image:image>')
            out.append('  </url>')
    out.append('</urlset>')
    open('sitemap.xml', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')


def main():
    n = 0
    for lang in LANGS:
        gen = {'index': p_index, 'sobe': p_sobe, 'rezervacija': p_rezervacija, 'cene': p_cene, 'sadrzaji': p_sadrzaji,
               'galerija': p_galerija, 'lokacija': p_lokacija, 'vodic': p_vodic, 'aerodrom': p_aerodrom, 'o-nama': p_onama,
               'kontakt': p_kontakt, 'faq': p_faq, 'uspeh': lambda l: p_status('uspeh', l), 'neuspeh': lambda l: p_status('neuspeh', l),
               '404': p_404}
        gen.update({r: (lambda l, r=r: p_room(r, l)) for r in ROOM_IDS})
        gen.update({pid: (lambda l, pid=pid: p_legal(pid, l)) for pid in ('uslovi', 'otkazivanje', 'privatnost', 'kolacici')})
        gen.update(LOCAL_PAGES)
        for pid, f in gen.items():
            if not has(pid, lang):
                continue
            c = f(lang)
            write(pid, lang, c)
            collect_imgs(pid, c)
            n += 1
    sitemap()
    print(f'ok: {n} stranica + sitemap.xml')


if __name__ == '__main__':
    main()
