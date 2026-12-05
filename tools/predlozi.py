"""Generiše 3 dizajn pravca početne stranice: predlozi/smer-a.html, smer-b.html, smer-c.html.
Sadržaj je zajednički (iz PROMPT.md), razlikuju se svet, raspored i tipografija.
Pokretanje:  py tools/predlozi.py
"""
import json, html

M = json.load(open('assets/img/manifest.json', encoding='utf-8'))
IMG = '../assets/img/'


def pic(name, alt, sizes, cls='', eager=False):
    m = M[name]
    ws = m['sirine']
    webp = ', '.join(f'{IMG}{name}-{w}.webp {w}w' for w in ws)
    jpg = ', '.join(f'{IMG}{name}-{w}.jpg {w}w' for w in ws)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<picture class="{cls}"><source type="image/webp" srcset="{webp}" sizes="{sizes}">'
            f'<img src="{IMG}{name}-{ws[0]}.jpg" srcset="{jpg}" sizes="{sizes}" '
            f'width="{m["w"]}" height="{m["h"]}" alt="{html.escape(alt)}" {load}></picture>')


# Sobe: cene sa starog sajta, period nije naveden → POTVRDITI
SOBE = [
    dict(slug='lux-soba-dzakuzi', ime='Lux soba sa đakuzijem', osobe=2, kreveti='King-size krevet i dnevni deo',
         posebno='Đakuzi u sobi', cena=50, jedinice='7, 8, 9, 10, 11', broj=5, img='lux-soba-dzakuzi-13',
         alt='Lux soba sa đakuzijem i king-size krevetom u Vili Salute u Nišu',
         opis='Pet soba sa đakuzijem, king-size krevetom i odvojenim dnevnim delom.'),
    dict(slug='romanticna-soba', ime='Romantična dvokrevetna soba', osobe=2, kreveti='Queen krevet',
         posebno='Balkon', cena=38, jedinice='6', broj=1, img='romanticna-soba-01',
         alt='Romantična dvokrevetna soba sa queen krevetom u Vili Salute u Nišu',
         opis='Soba za dvoje sa queen krevetom i balkonom.'),
    dict(slug='porodicna-soba', ime='Porodična soba', osobe=5, kreveti='Pet kreveta',
         posebno='Sopstveno kupatilo', cena=50, jedinice='1', broj=1, img='porodicna-soba-01',
         alt='Porodična soba sa pet kreveta u Vili Salute u Nišu',
         opis='Pet kreveta u jednoj sobi, za porodicu ili ekipu na putu.'),
    dict(slug='trokrevetna-soba', ime='Trokrevetna soba', osobe=3, kreveti='Bračni i singl krevet',
         posebno='Sopstveno kupatilo', cena=33, jedinice='4, 5', broj=2, img='trokrevetna-soba-01',
         alt='Trokrevetna soba sa bračnim i singl krevetom u Vili Salute u Nišu',
         opis='Bračni i singl krevet, za troje.'),
    dict(slug='dvokrevetna-soba', ime='Dvokrevetna soba', osobe=2, kreveti='Dva odvojena kreveta',
         posebno='Sopstveno kupatilo', cena=28, jedinice='2, 3', broj=2, img='dvokrevetna-soba-04',
         alt='Dvokrevetna soba sa dva odvojena kreveta u Vili Salute u Nišu',
         opis='Dva odvojena kreveta, za kolege na službenom putu ili prijatelje.'),
]

# Prave recenzije sa Booking.com (doslovno, iz PROMPT.md)
REC = [
    ('Jovanović', 'Srbija', 'Boravak je bio apsolutno savršen! Hotel je izuzetno čist, sobe su prostrane, moderno uređene i veoma udobne. Osoblje je neverovatno ljubazno, profesionalno i uvek spremno da pomogne sa osmehom. Lokacija je odlična i dobro povezana sa centrom.', 'sr'),
    ('Djulejic', 'Italija', 'Ljubazno osoblje, udoban smeštaj, lepa popločana bašta sa suncobranima, dobar enterijer, pristup objektu, parking-mesto.', 'sr'),
    ('Vieira', 'Portugal', 'Perfect! People are very nice and kind, the room is very clean and comfortable. Thank you so much!', 'en'),
    ('Brigitta', 'Rumunija', 'Clean, 24h front desk, private parking. Good for transit stay.', 'en'),
    ('Oliver', 'Srbija', 'Domaćin vrh, svaka čast. Sve pohvale, uredno, čisto.', 'sr'),
    ('Milan', 'Srbija', 'Profesionalan odnos osoblja, potpuno transparentno i super komunikacija.', 'sr'),
]

TEL = '+381 18 262 490'
MOB = '+381 65 940 0200'
TEL_HREF = 'tel:+38118262490'
MOB_HREF = 'tel:+381659400200'
VIBER = 'viber://chat?number=%2B381659400200'

ICON = {
    'tel': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3.5h3.2l1.6 4.2-2.1 1.5a11 11 0 0 0 7.1 7.1l1.5-2.1 4.2 1.6V19a1.5 1.5 0 0 1-1.6 1.5C10.6 20 4 13.4 3.5 5.1A1.5 1.5 0 0 1 5 3.5Z"/></svg>',
    'chat': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5.5A1.5 1.5 0 0 1 5.5 4h13A1.5 1.5 0 0 1 20 5.5v9a1.5 1.5 0 0 1-1.5 1.5H10l-4.5 4v-4h0A1.5 1.5 0 0 1 4 14.5Z"/></svg>',
    'cal': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15.5" rx="1.5"/><path d="M3.5 9.5h17M8 3v4M16 3v4"/></svg>',
    'arrow': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6"/></svg>',
}

NAV = [('Sobe', '#sobe'), ('Cene', '#'), ('Sadržaji', '#'), ('Galerija', '#'), ('Lokacija', '#'), ('Kontakt', '#')]


def header(logo_svg):
    links = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if i == 0 and False else ""}>{t}</a></li>' for i, (t, h) in enumerate(NAV))
    return f'''<a class="skip" href="#glavno">Preskoči na sadržaj</a>
<header class="site-head">
  <div class="wrap head-row">
    <a class="logo" href="#" aria-label="Vila Salute, početna">{logo_svg}</a>
    <nav class="nav" id="meni" aria-label="Glavni meni">
      <ul>{links}</ul>
      <div class="lang"><a href="#" aria-current="true" lang="sr">SR</a><span aria-hidden="true">|</span><a href="#" lang="en">EN</a></div>
    </nav>
    <a class="btn btn-head" href="#">Rezerviši</a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="meni"><span class="sr">Meni</span><i></i><i></i><i></i></button>
  </div>
</header>'''


def actionbar():
    return f'''<nav class="actionbar" aria-label="Brze akcije">
  <a href="{TEL_HREF}">{ICON['tel']}<span>Pozovi</span></a>
  <a href="{VIBER}">{ICON['chat']}<span>Viber</span></a>
  <a class="ab-main" href="#">{ICON['cal']}<span>Rezerviši</span></a>
</nav>'''


def footer():
    return f'''<footer class="site-foot">
  <div class="wrap foot-grid">
    <div><p class="foot-name">Vila Salute</p><p>Dimitrija Tucovića 153<br>18000 Niš, Srbija</p></div>
    <div><p><a href="{TEL_HREF}">{TEL}</a><br><a href="{MOB_HREF}">{MOB}</a> · Viber · WhatsApp<br><a href="mailto:vilasalutelux@gmail.com">vilasalutelux@gmail.com</a></p></div>
    <div><p>Recepcija 24/7<br>Odjava do 14:00 <!-- POTVRDITI SA KLIJENTOM --><br>Prijava od [OD KLIJENTA] <!-- OD KLIJENTA --></p></div>
  </div>
</footer>'''


COMMON_JS = '''<script>
(function(){
  var b=document.querySelector('.burger'),n=document.getElementById('meni');
  b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));document.documentElement.classList.toggle('menu-open',!o);});
  n.addEventListener('click',function(e){if(e.target.closest('a')){b.setAttribute('aria-expanded','false');document.documentElement.classList.remove('menu-open');}});
  var cta=document.querySelector('.hero .btn'),bar=document.querySelector('.actionbar');
  if(cta&&bar&&'IntersectionObserver' in window){bar.classList.add('skriven');new IntersectionObserver(function(e){bar.classList.toggle('skriven',e[0].isIntersecting||e[0].boundingClientRect.top>0);}).observe(cta);}
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&b.getAttribute('aria-expanded')==='true'){b.click();b.focus();}});
})();
</script>'''

# Osnova zajednička za sva tri pravca: reset, pristupačnost, meni, donja traka.
BASE_CSS = '''
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:400 1rem/1.6 var(--sans);-webkit-font-smoothing:antialiased;-webkit-tap-highlight-color:transparent}
img{display:block;max-width:100%;height:auto}
picture{display:block;overflow:hidden}
a{color:inherit}
h1,h2,h3{margin:0;font-weight:400;text-wrap:balance}
p{margin:0;text-wrap:pretty}
ul{margin:0;padding:0;list-style:none}
::selection{background:var(--accent);color:var(--on-accent)}
:focus-visible{outline:2px solid var(--focus,var(--accent));outline-offset:3px;border-radius:2px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.skip{position:absolute;left:16px;top:-60px;z-index:100;background:var(--ink);color:var(--bg);padding:10px 16px;text-decoration:none}
.skip:focus{top:12px}
.wrap{width:min(100% - 2*var(--gut), 1200px);margin-inline:auto}
:root{--gut:20px;--head:64px}
@media (min-width:768px){:root{--gut:40px;--head:76px}}
.site-head{position:sticky;top:0;z-index:50;height:var(--head);background:var(--head-bg);color:var(--head-ink);border-bottom:1px solid var(--line)}
.head-row{height:100%;display:flex;align-items:center;gap:24px}
.logo{display:flex;align-items:center;color:inherit;text-decoration:none;margin-right:auto;min-height:44px}
.logo svg{height:30px;width:auto}
.nav ul{display:flex;gap:28px}
.nav a{text-decoration:none;font-size:.9375rem;padding:10px 0;background:linear-gradient(currentColor,currentColor) 0 calc(100% - 6px)/0 1px no-repeat;transition:background-size .25s cubic-bezier(.2,.8,.2,1)}
.nav a:hover,.nav a[aria-current="page"]{background-size:100% 1px}
.nav{display:flex;align-items:center;gap:32px}
.lang{display:flex;gap:6px;font-size:.875rem;color:var(--muted)}
.lang a{text-decoration:none;padding:10px 2px}
.lang a[aria-current="true"]{color:var(--head-ink);font-weight:600}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:48px;padding:0 26px;background:var(--accent);color:var(--on-accent);text-decoration:none;font:500 1rem/1 var(--sans);letter-spacing:.01em;border:0;border-radius:var(--radius);transition:transform .16s cubic-bezier(.2,.8,.2,1),background-color .2s}
.btn:hover{background:var(--accent-hover)}
.btn:active{transform:scale(.97)}
.btn svg,.link svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.6;transition:transform .2s cubic-bezier(.2,.8,.2,1)}
.btn:hover svg,.link:hover svg{transform:translateX(3px)}
.btn-head{min-height:44px;padding:0 20px;font-size:.9375rem}
.burger{display:none}
@media (max-width:1023px){
  .nav{position:fixed;inset:var(--head) 0 0 0;background:var(--bg);color:var(--ink);flex-direction:column;align-items:flex-start;padding:32px var(--gut);gap:24px;visibility:hidden;opacity:0;transition:opacity .2s,visibility 0s .2s}
  .menu-open .nav{visibility:visible;opacity:1;transition:opacity .2s}
  .menu-open body{overflow:hidden}
  .nav ul{flex-direction:column;gap:4px}
  .nav ul a{font:400 2rem/1.2 var(--serif);display:block;padding:8px 0}
  .burger{display:inline-flex;flex-direction:column;justify-content:center;gap:6px;width:44px;height:44px;padding:0 10px;background:none;border:0;color:inherit;cursor:pointer}
  .burger i{display:block;height:1.5px;background:currentColor;transition:transform .2s,opacity .2s}
  .burger[aria-expanded="true"] i:nth-child(2){transform:translateY(7.5px) rotate(45deg)}
  .burger[aria-expanded="true"] i:nth-child(3){opacity:0}
  .burger[aria-expanded="true"] i:nth-child(4){transform:translateY(-7.5px) rotate(-45deg)}
  .btn-head{display:none}
}
.actionbar{display:none}
@media (max-width:767px){
  body{padding-bottom:calc(64px + env(safe-area-inset-bottom))}
  .actionbar{display:grid;grid-template-columns:1fr 1fr 1.4fr;position:fixed;left:0;right:0;bottom:0;z-index:60;background:var(--bar-bg);border-top:1px solid var(--line);padding-bottom:env(safe-area-inset-bottom)}
  .actionbar a{display:flex;align-items:center;justify-content:center;gap:8px;min-height:64px;text-decoration:none;font-size:.9375rem;font-weight:500;color:var(--bar-ink)}
  .actionbar a+a{border-left:1px solid var(--line)}
  .actionbar svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.6}
  .actionbar .ab-main{background:var(--accent);color:var(--on-accent);border-left:0}
  .actionbar{transition:transform .25s cubic-bezier(.2,.8,.2,1)}
  .actionbar.skriven{transform:translateY(100%)}
}
.link{display:inline-flex;align-items:center;gap:8px;min-height:44px;font-weight:500;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:5px}
.ph{transition:transform .5s cubic-bezier(.2,.8,.2,1)}
a:hover .ph img,a:focus-visible .ph img{transform:scale(1.03)}
.ph img{transition:transform .5s cubic-bezier(.2,.8,.2,1);width:100%;height:100%;object-fit:cover}
[data-enter]{animation:enter .7s cubic-bezier(.2,.8,.2,1) both}
[data-enter="2"]{animation-delay:.08s}[data-enter="3"]{animation-delay:.16s}
@keyframes enter{from{opacity:0;transform:translateY(12px)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
.site-foot{padding:56px 0 48px;border-top:1px solid var(--line);font-size:.9375rem;color:var(--muted)}
.foot-grid{display:grid;gap:24px}
@media (min-width:768px){.foot-grid{grid-template-columns:repeat(3,1fr)}}
.foot-name{font:400 1.5rem/1.2 var(--serif);color:var(--ink);margin-bottom:8px}
.site-foot a{text-decoration:none;color:var(--ink)}
.site-foot a:hover{text-decoration:underline}
.price{font-variant-numeric:tabular-nums lining-nums}
'''


def page(slug, title, fonts, logo, css, body, theme):
    return f'''<!DOCTYPE html>
<html lang="sr-Latn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="Predlog dizajna početne stranice – Vila Salute, Niš. Interni predlog agencije Avella.">
<meta name="robots" content="noindex">
<meta name="theme-color" content="{theme}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<!-- Predlog: fontovi se u finalnoj verziji hostuju lokalno (preload + swap). -->
<style>{BASE_CSS}{css}</style>
</head>
<body>
{header(logo)}
<main id="glavno">
{body}
</main>
{footer()}
{actionbar()}
{COMMON_JS}
</body>
</html>
'''


def logo_svg(font, weight=400, extra=''):
    # Tekstualni logotip: font iz pravca; u finalnoj verziji tekst se pretvara u putanje.
    return (f'<svg viewBox="0 0 220 40" role="img" aria-label="Vila Salute"><text x="0" y="29" '
            f'font-family="{font}" font-size="30" font-weight="{weight}" fill="currentColor" {extra}>Vila Salute</text></svg>')


def cena(s):
    return f'<span class="price">od {s["cena"]} €</span><!-- POTVRDITI CENE: sa starog sajta, period nije naveden -->'


# ───────────────────────── SMER A: Noćni dolazak ─────────────────────────
def smer_a():
    css = '''
:root{--bg:#17120E;--surface:#211A14;--ink:#F2EADF;--muted:#B9AC9A;--line:#3A3027;--accent:#E3A857;--accent-hover:#EDB96F;--on-accent:#1A120A;
--serif:"Fraunces",Georgia,serif;--sans:"Manrope",system-ui,sans-serif;--radius:2px;--head-bg:#17120E;--head-ink:#F2EADF;--bar-bg:#211A14;--bar-ink:#F2EADF}
.hero{position:relative;min-height:calc(100svh - var(--head));display:grid;align-items:end}
.hero .ph{position:absolute;inset:0}
.hero .ph img{height:100%}
.hero-panel{position:relative;background:var(--bg);padding:28px 24px 32px;margin:0 0 0 0;max-width:600px}
.hero-wrap{position:relative;padding-bottom:0}
.hero h1{font:300 clamp(2.4rem,6.2vw,4.6rem)/1.02 var(--serif);letter-spacing:-.02em;font-variation-settings:"opsz" 144}
.hero h1 em{font-style:italic;color:var(--accent)}
.hero p{margin:18px 0 26px;color:var(--muted);font-size:1.0625rem;max-width:44ch}
@media (min-width:768px){.hero-panel{padding:44px 48px 48px}}
@media (max-width:767px){.hero{display:block;min-height:0}.hero .ph{position:relative;height:56svh}.hero-wrap{width:100%}.hero-panel{padding:28px var(--gut) 36px}.hero .btn{width:100%}}
.sec{padding:96px 0}
@media (max-width:767px){.sec{padding:64px 0}}
.sec-head{display:flex;justify-content:space-between;align-items:baseline;gap:24px;margin-bottom:48px;flex-wrap:wrap}
.sec-head h2{font:300 clamp(2rem,4vw,3.2rem)/1.05 var(--serif);letter-spacing:-.015em}
.sec-head p{color:var(--muted);max-width:40ch}
.rooms{border-top:1px solid var(--line)}
.room{display:grid;gap:20px;padding:28px 0;border-bottom:1px solid var(--line);text-decoration:none;align-items:center}
@media (min-width:900px){.room{grid-template-columns:120px 1fr 380px;gap:40px;padding:32px 0}}
.room .nums{font:400 .875rem/1.4 var(--sans);color:var(--accent);letter-spacing:.04em;font-variant-numeric:tabular-nums}
.room .nums b{display:block;font:300 2.6rem/1 var(--serif);color:var(--ink);letter-spacing:0}
.room h3{font:400 clamp(1.5rem,2.6vw,2.1rem)/1.15 var(--serif)}
.room .facts{margin-top:10px;color:var(--muted)}
.room .row2{display:flex;gap:24px;align-items:center;margin-top:14px}
.room .row2 .price{font-size:1.125rem;color:var(--ink)}
.room .row2 .link{color:var(--accent)}
.room .ph{aspect-ratio:3/2;order:-1}
@media (min-width:900px){.room .ph{order:0}}
.room:hover h3{color:var(--accent)}
.quote-lead{font:300 clamp(1.6rem,3.2vw,2.6rem)/1.25 var(--serif);max-width:28ch;letter-spacing:-.01em}
.who{margin-top:20px;color:var(--muted);font-size:.9375rem}
.who b{color:var(--ink);font-weight:600}
.revs{display:grid;gap:0;margin-top:64px;border-top:1px solid var(--line)}
@media (min-width:768px){.revs{grid-template-columns:1fr 1fr;column-gap:48px}}
.revs li{padding:28px 0;border-bottom:1px solid var(--line)}
.revs q{font-size:1.0625rem;quotes:"„" "“"}
.src{margin-top:48px;font-size:.875rem;color:var(--muted)}
'''
    rooms = ''.join(f'''
<a class="room" href="#">
  <p class="nums"><b>{s["broj"]}</b>{"soba" if s["broj"]==1 else "sobe" if s["broj"]<5 else "soba"} · br. {s["jedinice"]}</p>
  <div><h3>{s["ime"]}</h3><p class="facts">{s["osobe"]} {"osobe" if s["osobe"]<5 else "osoba"} · {s["kreveti"]} · {s["posebno"]}</p>
  <div class="row2">{cena(s)}<span class="link">Pogledaj sobu {ICON["arrow"]}</span></div></div>
  {pic(s["img"], s["alt"], "(min-width:900px) 380px, 100vw", "ph")}
</a>''' for s in SOBE)
    lead = REC[0]
    revs = ''.join(f'<li><q lang="{r[3]}">{r[2]}</q><p class="who"><b>{r[0]}</b> · {r[1]} · recenzija sa Booking.com</p></li>' for r in REC[1:])
    body = f'''
<section class="hero" aria-labelledby="h1">
  {pic("lux-soba-dzakuzi-04", "Lux soba sa đakuzijem u Vili Salute u Nišu, uveče pod toplim svetlom", "100vw", "ph", eager=True)}
  <div class="wrap hero-wrap"><div class="hero-panel">
    <h1 id="h1" data-enter>Smeštaj u Nišu, <em>budni smo</em> i&nbsp;kad stignete u&nbsp;ponoć</h1>
    <p data-enter="2">Jedanaest soba, besplatan parking i recepcija 24/7, tri kilometra od aerodroma.</p>
    <a class="btn" href="#" data-enter="3">Rezerviši sobu {ICON["arrow"]}</a>
  </div></div>
</section>
<section class="sec" id="sobe" aria-labelledby="h-sobe">
  <div class="wrap">
    <div class="sec-head"><h2 id="h-sobe">Pet tipova soba, jedanaest vrata</h2><p>Svaka soba ima svoje kupatilo, klimu, TV i aparat za kafu i čaj.</p></div>
    <div class="rooms">{rooms}</div>
  </div>
</section>
<section class="sec" aria-labelledby="h-rec" style="background:var(--surface)">
  <div class="wrap">
    <h2 id="h-rec" class="sr">Utisci gostiju</h2>
    <blockquote style="margin:0"><p class="quote-lead">„{lead[2]}“</p><p class="who"><b>{lead[0]}</b> · {lead[1]} · recenzija sa Booking.com</p></blockquote>
    <ul class="revs">{revs}</ul>
    <p class="src">Recenzije su prenete doslovno sa Booking.com. <a class="link" href="https://www.booking.com/hotel/rs/guest-house-vila-salute.html" rel="noopener">Sve recenzije na Booking.com</a></p>
  </div>
</section>'''
    return page('a', 'Smer A · Noćni dolazak – Vila Salute', 'family=Fraunces:ital,opsz,wght@0,9..144,300..500;1,9..144,300..500&family=Manrope:wght@400;500;600',
                logo_svg('Fraunces', 400), css, body, '#17120E')


# ───────────────────────── SMER B: Knjiga gostiju ─────────────────────────
def smer_b():
    css = '''
:root{--bg:#F4EEE4;--surface:#EBE3D6;--ink:#211B16;--muted:#5F554B;--line:#D6CBBB;--accent:#9C4A2B;--accent-hover:#863D22;--on-accent:#FFF8F0;
--serif:"Newsreader",Georgia,serif;--sans:"Instrument Sans",system-ui,sans-serif;--radius:0;--head-bg:#F4EEE4;--head-ink:#211B16;--bar-bg:#F4EEE4;--bar-ink:#211B16}
.hero{min-height:calc(100svh - var(--head));display:flex;flex-direction:column;padding-bottom:32px}
.hero .ph{flex:1 1 auto;min-height:320px;height:58svh}
.hero-text{display:grid;gap:20px;padding-top:28px}
.hero h1{font:400 clamp(2.6rem,7.4vw,6rem)/.98 var(--serif);letter-spacing:-.03em;font-variation-settings:"opsz" 72}
.hero h1 i{font-style:italic}
.hero p{font-size:1.125rem;color:var(--muted);max-width:42ch}
@media (min-width:900px){.hero-text{grid-template-columns:1fr 400px;align-items:end;gap:48px}.hero-cta{display:grid;gap:22px;justify-items:start}}
@media (max-width:767px){.hero .ph{height:46svh;margin-inline:calc(-1*var(--gut))}.hero .btn{width:100%}.hero-cta{display:grid;gap:20px}}
.sec{padding:104px 0}
@media (max-width:767px){.sec{padding:64px 0}}
.sec h2{font:400 clamp(2rem,4.4vw,3.4rem)/1.04 var(--serif);letter-spacing:-.02em}
.index{display:grid;gap:48px;margin-top:48px}
@media (min-width:1000px){.index{grid-template-columns:5fr 6fr;gap:64px;align-items:start}}
.ix-list{border-top:1px solid var(--ink)}
.ix-item a{display:grid;grid-template-columns:1fr auto;gap:4px 20px;padding:22px 0;border-bottom:1px solid var(--line);text-decoration:none}
.ix-item h3{font:400 1.75rem/1.15 var(--serif);letter-spacing:-.01em;transition:color .2s}
.ix-item .facts{grid-column:1/-1;color:var(--muted)}
.ix-item .price{align-self:center;font-size:1.0625rem}
.ix-item a:hover h3,.ix-item a:focus-visible h3,.ix-item.on h3{color:var(--accent)}
.ix-item .ph{grid-column:1/-1;aspect-ratio:4/3;margin-top:14px}
.ix-stage{display:none}
@media (min-width:1000px){
  .ix-item .ph{display:none}
  .ix-stage{display:block;position:sticky;top:calc(var(--head) + 24px);aspect-ratio:4/5;overflow:hidden;background:var(--surface)}
  .ix-stage picture{position:absolute;inset:0;opacity:0;transition:opacity .3s cubic-bezier(.2,.8,.2,1)}
  .ix-stage picture.on{opacity:1}
  .ix-stage img{width:100%;height:100%;object-fit:cover}
}
.guest{display:grid;gap:40px;margin-top:56px}
@media (min-width:768px){.guest{grid-template-columns:repeat(3,1fr);column-gap:40px}}
.guest blockquote{margin:0;padding-top:20px;border-top:1px solid var(--ink)}
.guest q{font:400 1.25rem/1.45 var(--serif);quotes:"„" "“"}
.guest .big q{font-size:clamp(1.5rem,2.4vw,1.9rem);line-height:1.3}
@media (min-width:768px){.guest .big{grid-column:span 2;grid-row:span 2}}
.who{margin-top:14px;font-size:.9375rem;color:var(--muted)}
.who b{color:var(--ink);font-weight:600}
.src{margin-top:56px;color:var(--muted);font-size:.9375rem}
'''
    items = ''.join(f'''
<li class="ix-item{' on' if i==0 else ''}" data-i="{i}"><a href="#">
  <h3>{s["ime"]}</h3>{cena(s)}
  <p class="facts">{s["osobe"]} {"osobe" if s["osobe"]<5 else "osoba"} · {s["kreveti"]} · {s["posebno"]}</p>
  {pic(s["img"], s["alt"], "100vw", "ph")}
</a></li>''' for i, s in enumerate(SOBE))
    stage = ''.join(pic(s["img"], "", "(min-width:1000px) 640px, 0px", "on" if i == 0 else "") for i, s in enumerate(SOBE))
    big = REC[0]
    rest = ''.join(f'<blockquote><q lang="{r[3]}">{r[2]}</q><p class="who"><b>{r[0]}</b> · {r[1]} · recenzija sa Booking.com</p></blockquote>' for r in REC[1:5])
    body = f'''
<section class="hero wrap" aria-labelledby="h1">
  {pic("lux-soba-dzakuzi-11", "Lux soba u Vili Salute u Nišu sa king-size krevetom i drvenom pregradom", "(min-width:1240px) 1200px, 100vw", "ph", eager=True)}
  <div class="hero-text">
    <h1 id="h1" data-enter>Pansion Vila Salute, <i>sobe u&nbsp;Nišu</i></h1>
    <div class="hero-cta"><p data-enter="2">Od dvokrevetne sobe do lux sobe sa đakuzijem, uz besplatan parking i recepciju koja radi 24 sata.</p>
    <a class="btn" href="#" data-enter="3">Rezerviši sobu {ICON["arrow"]}</a></div>
  </div>
</section>
<section class="sec" id="sobe" aria-labelledby="h-sobe" style="background:var(--surface)">
  <div class="wrap">
    <h2 id="h-sobe">Sobe i cene po noćenju</h2>
    <div class="index">
      <ul class="ix-list">{items}</ul>
      <div class="ix-stage" aria-hidden="true">{stage}</div>
    </div>
  </div>
</section>
<section class="sec" aria-labelledby="h-rec">
  <div class="wrap">
    <h2 id="h-rec">Šta gosti pišu posle boravka</h2>
    <div class="guest">
      <blockquote class="big"><q>{big[2]}</q><p class="who"><b>{big[0]}</b> · {big[1]} · recenzija sa Booking.com</p></blockquote>
      {rest}
    </div>
    <p class="src">Prenete doslovno sa Booking.com. <a class="link" href="https://www.booking.com/hotel/rs/guest-house-vila-salute.html" rel="noopener">Sve recenzije</a></p>
  </div>
</section>
<script>
(function(){{var st=document.querySelectorAll('.ix-stage picture'),it=document.querySelectorAll('.ix-item');
function on(i){{st.forEach(function(p,k){{p.classList.toggle('on',k==i)}});it.forEach(function(p,k){{p.classList.toggle('on',k==i)}});}}
it.forEach(function(li){{var a=li.querySelector('a');var f=function(){{on(li.dataset.i)}};a.addEventListener('mouseenter',f);a.addEventListener('focus',f);}});}})();
</script>'''
    return page('b', 'Smer B · Knjiga gostiju – Vila Salute', 'family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&family=Instrument+Sans:wght@400;500;600',
                logo_svg('Newsreader', 500), css, body, '#F4EEE4')


# ───────────────────────── SMER C: Mermer i somot ─────────────────────────
def smer_c():
    css = '''
:root{--bg:#EEE8DF;--surface:#F8F5EF;--ink:#16161A;--muted:#55534F;--line:#D3C9B9;--accent:#1F2B57;--accent-hover:#162042;--on-accent:#F8F5EF;--gold:#9A7845;
--serif:"DM Serif Display",Georgia,serif;--sans:"Jost",system-ui,sans-serif;--radius:0;--head-bg:#EEE8DF;--head-ink:#16161A;--bar-bg:#F8F5EF;--bar-ink:#16161A}
.hero{min-height:calc(100svh - var(--head));display:flex;flex-direction:column;padding-top:clamp(24px,4vw,48px)}
.hero h1{font:400 clamp(2.5rem,8.2vw,7rem)/.98 var(--serif);letter-spacing:-.02em}
.hero h1 span{display:block;font-style:italic;color:var(--accent)}
.hero-row{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:20px 40px;margin:28px 0 28px;padding-top:20px;border-top:1px solid var(--gold)}
.hero-row p{max-width:46ch;font-size:1.0625rem;color:var(--muted)}
.hero .ph{flex:1 1 auto;min-height:280px;width:100vw;margin-left:calc(50% - 50vw);height:40svh}
@media (max-width:767px){.hero .btn{width:100%}.hero .ph{height:38svh}}
.sec{padding:104px 0}
@media (max-width:767px){.sec{padding:64px 0}}
.sec h2{font:400 clamp(2rem,4.6vw,3.6rem)/1.04 var(--serif);letter-spacing:-.015em}
.lux{display:grid;gap:24px;margin-top:48px;text-decoration:none}
@media (min-width:900px){.lux{grid-template-columns:7fr 5fr;grid-template-rows:auto auto;gap:24px}}
.lux .p1{aspect-ratio:4/3}
.lux .side{display:grid;gap:24px;align-content:start}
.lux .p2{aspect-ratio:3/2}
.lux h3{font:400 clamp(1.8rem,3vw,2.6rem)/1.05 var(--serif);letter-spacing:-.02em}
.lux .facts{color:var(--muted);margin-top:10px}
.meta{display:flex;gap:20px;align-items:center;margin-top:14px;flex-wrap:wrap}
.meta .price{font-size:1.125rem}
.meta .link{color:var(--accent)}
.lux:hover h3,.card:hover h3{color:var(--accent)}
.grid4{display:grid;gap:40px 24px;margin-top:72px}
@media (min-width:600px){.grid4{grid-template-columns:1fr 1fr}}
@media (min-width:1000px){.grid4{grid-template-columns:repeat(4,1fr)}}
.card{text-decoration:none;display:block}
.card .ph{aspect-ratio:4/5}
.card h3{font:400 1.5rem/1.15 var(--serif);margin-top:18px;letter-spacing:-.01em;transition:color .2s}
.card .facts{color:var(--muted);margin-top:6px}
.revs{display:grid;gap:48px;margin-top:56px}
@media (min-width:900px){.revs{grid-template-columns:6fr 5fr;gap:72px}}
.lead q{font:400 clamp(1.5rem,2.6vw,2.1rem)/1.32 var(--serif);quotes:"„" "“"}
.mini{display:grid;gap:28px;align-content:start}
.mini blockquote{margin:0;padding-top:18px;border-top:1px solid var(--gold)}
.mini q{quotes:"„" "“";font-size:1.0625rem}
blockquote{margin:0}
.who{margin-top:12px;font-size:.9375rem;color:var(--muted)}
.who b{color:var(--ink);font-weight:500}
.src{margin-top:56px;color:var(--muted);font-size:.9375rem}
'''
    L = SOBE[0]
    cards = ''.join(f'''
<a class="card" href="#">{pic(s["img"], s["alt"], "(min-width:1000px) 282px, (min-width:600px) 50vw, 100vw", "ph")}
<h3>{s["ime"]}</h3><p class="facts">{s["osobe"]} {"osobe" if s["osobe"]<5 else "osoba"} · {s["kreveti"]}</p>
<div class="meta">{cena(s)}</div></a>''' for s in SOBE[1:])
    lead = REC[0]
    mini = ''.join(f'<blockquote><q lang="{r[3]}">{r[2]}</q><p class="who"><b>{r[0]}</b> · {r[1]} · recenzija sa Booking.com</p></blockquote>' for r in REC[1:5])
    body = f'''
<section class="hero wrap" aria-labelledby="h1">
  <h1 id="h1" data-enter>Lux sobe sa đakuzijem <span>u Nišu</span></h1>
  <div class="hero-row" data-enter="2"><p>King-size krevet, dnevni deo i đakuzi u sobi. Besplatan parking, recepcija 24/7 i aerodrom na 3 km.</p>
  <a class="btn" href="#">Rezerviši sobu {ICON["arrow"]}</a></div>
  {pic("lux-soba-dzakuzi-08", "Đakuzi u lux sobi Vile Salute u Nišu, uz prozor i tamne pločice", "100vw", "ph", eager=True)}
</section>
<section class="sec" id="sobe" aria-labelledby="h-sobe">
  <div class="wrap">
    <h2 id="h-sobe">Pet tipova soba</h2>
    <a class="lux" href="#">
      {pic("lux-soba-dzakuzi-13", L["alt"], "(min-width:900px) 690px, 100vw", "ph p1")}
      <div class="side">
        {pic("lux-kupatilo-01", "Kupatilo sa tušem u lux sobi Vile Salute u Nišu", "(min-width:900px) 486px, 100vw", "ph p2")}
        <div><h3>{L["ime"]}</h3><p class="facts">{L["opis"]} Za {L["osobe"]} osobe.</p>
        <div class="meta">{cena(L)}<span class="link">Pogledaj sobu {ICON["arrow"]}</span></div></div>
      </div>
    </a>
    <div class="grid4">{cards}</div>
  </div>
</section>
<section class="sec" aria-labelledby="h-rec" style="background:var(--surface)">
  <div class="wrap">
    <h2 id="h-rec">Gosti o Vili Salute</h2>
    <div class="revs">
      <blockquote class="lead"><q>{lead[2]}</q><p class="who"><b>{lead[0]}</b> · {lead[1]} · recenzija sa Booking.com</p></blockquote>
      <div class="mini">{mini}</div>
    </div>
    <p class="src">Prenete doslovno sa Booking.com. <a class="link" href="https://www.booking.com/hotel/rs/guest-house-vila-salute.html" rel="noopener">Sve recenzije</a></p>
  </div>
</section>'''
    return page('c', 'Smer C · Mermer i somot – Vila Salute', 'family=DM+Serif+Display:ital@0;1&family=Jost:wght@400;500',
                logo_svg('DM Serif Display', 400), css, body, '#EEE8DF')


if __name__ == '__main__':
    for name, fn in [('smer-a', smer_a), ('smer-b', smer_b), ('smer-c', smer_c)]:
        open(f'predlozi/{name}.html', 'w', encoding='utf-8').write(fn())
    print('ok')
