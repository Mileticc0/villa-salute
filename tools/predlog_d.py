"""Smer D – „Moderna kuća“: profesionalna osnova + savremeni pokret.
Koristi sadržaj i pomoćne funkcije iz tools/predlozi.py.
Pokretanje:  py tools/predlog_d.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from predlozi import pic, SOBE, REC, ICON, BASE_CSS, header, footer, actionbar, COMMON_JS, logo_svg, cena

REC_D = REC + [('Milos', 'Srbija', 'Sve mi se dopalo, sve preporuke za hotel i za vlasnika.', 'sr')]

STAR = '<svg class="star" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2v20M2 12h20M4.9 4.9l14.2 14.2M19.1 4.9 4.9 19.1"/></svg>'
PAUSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path class="i-pause" d="M9 6v12M15 6v12"/><path class="i-play" d="M8 5.5v13l11-6.5z"/></svg>'
LEFT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H6M11 6l-6 6 6 6"/></svg>'

CSS = '''
:root{--bg:#F3EEE6;--surface:#E9E1D4;--ink:#1C1713;--muted:#5E544A;--line:#D8CDBD;--accent:#B0502A;--accent-hover:#963F1E;--on-accent:#FFF8F1;--night:#1C1713;
--serif:"Instrument Serif",Georgia,serif;--sans:"Geist",system-ui,sans-serif;--radius:999px;--head-bg:transparent;--head-ink:#1C1713;--bar-bg:#F3EEE6;--bar-ink:#1C1713;
--ease-out:cubic-bezier(.23,1,.32,1);--ease-io:cubic-bezier(.77,0,.175,1)}
body{font-size:1.0625rem}

/* ── plutajući header ── */
.site-head{position:fixed;top:12px;left:0;right:0;height:auto;background:none;border:0;transition:transform .45s var(--ease-out)}
.site-head.sakrij{transform:translateY(calc(-100% - 16px))}
.head-row{height:60px;background:var(--bg);border-radius:999px;padding:0 8px 0 24px;box-shadow:0 1px 2px rgba(28,23,19,.06),0 10px 30px -10px rgba(28,23,19,.25)}
.logo svg{height:34px}
.btn-head{min-height:44px}
@media (max-width:1023px){
  .head-row{padding:0 6px 0 20px}
  .nav{z-index:-1;inset:0;padding-top:110px;background:var(--bg);transform:translateY(-8px);transition:opacity .25s var(--ease-out),transform .35s var(--ease-out),visibility 0s .35s}
  .menu-open .nav{transform:none;transition:opacity .25s var(--ease-out),transform .35s var(--ease-out)}
  .nav ul a{font-size:2.6rem;font-family:var(--serif)}
  .menu-open .nav li{animation:menuIn .5s var(--ease-out) both}
  .menu-open .nav li:nth-child(2){animation-delay:.04s}.menu-open .nav li:nth-child(3){animation-delay:.08s}
  .menu-open .nav li:nth-child(4){animation-delay:.12s}.menu-open .nav li:nth-child(5){animation-delay:.16s}.menu-open .nav li:nth-child(6){animation-delay:.2s}
}
@keyframes menuIn{from{opacity:0;transform:translateY(16px)}}

.btn{border-radius:999px;padding:0 28px;min-height:52px;position:relative;overflow:hidden}
.btn-ghost{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink)}
.btn-ghost:hover{background:var(--ink);color:var(--bg)}
.link{text-underline-offset:6px}

/* ── hero ── */
.hero{position:relative;height:100svh;min-height:640px;padding:12px}
.hero-media{position:relative;height:100%;border-radius:24px;overflow:hidden;animation:heroClip 1.3s var(--ease-out) both}
.hero-media picture,.hero-media img{height:100%;width:100%}
.hero-media img{object-fit:cover;object-position:50% 40%;animation:heroZoom 2.2s var(--ease-out) both}
@keyframes heroClip{from{clip-path:inset(7% 5% 7% 5% round 32px)}to{clip-path:inset(0 0 0 0 round 24px)}}
@keyframes heroZoom{from{transform:scale(1.14)}}
.hero-card{position:absolute;left:calc(12px + clamp(20px,3.4vw,48px));bottom:calc(12px + clamp(20px,3.4vw,48px));width:min(620px,calc(100% - 64px));background:var(--bg);border-radius:20px;padding:40px 44px 44px;animation:cardUp .9s .5s var(--ease-out) both}
@keyframes cardUp{from{opacity:0;transform:translateY(28px)}}
.hero h1{font:400 clamp(2.7rem,5.6vw,4.8rem)/.98 var(--serif);letter-spacing:-.02em}
.hero h1 .ln{display:block;overflow:hidden;padding-bottom:.08em;margin-bottom:-.08em}
.hero h1 .ln>span{display:inline-block;animation:lineUp .9s var(--ease-out) both}
.hero h1 .ln:nth-child(1)>span{animation-delay:.62s}.hero h1 .ln:nth-child(2)>span{animation-delay:.7s}
.hero h1 i{color:var(--accent)}
@keyframes lineUp{from{transform:translateY(105%)}}
.hero p{margin:20px 0 28px;color:var(--muted);max-width:46ch;animation:cardUp .8s .85s var(--ease-out) both}
.hero-cta{display:flex;flex-wrap:wrap;gap:12px 20px;align-items:center;animation:cardUp .8s .95s var(--ease-out) both}
@media (max-width:767px){
  .hero{height:auto;min-height:0;padding:8px}
  .hero-media{height:58svh;min-height:340px;border-radius:18px}
  .hero-card{position:relative;left:auto;bottom:auto;width:auto;margin:-56px 12px 0;padding:28px 22px 28px;border-radius:18px}
  .hero-cta .btn{width:100%}
}
@media (max-width:767px) and (max-height:700px){.hero-media{height:44svh;min-height:240px}.hero p{margin:14px 0 20px}}

/* ── traka sa činjenicama ── */
.ticker{display:flex;align-items:center;border-block:1px solid var(--line);margin-top:56px;overflow:hidden}
.ticker-track{display:flex;flex:none;animation:tick 48s linear infinite}
.ticker:hover .ticker-track,.ticker.pauza .ticker-track{animation-play-state:paused}
.ticker ul{display:flex;flex:none;align-items:center}
.ticker li{display:flex;align-items:center;gap:36px;padding-right:36px;font:400 clamp(1.8rem,3.4vw,3rem)/1 var(--serif);white-space:nowrap;padding-block:26px}
.ticker li:nth-child(even){font-style:italic;color:var(--accent)}
.star{width:22px;height:22px;fill:none;stroke:var(--accent);stroke-width:1.6;animation:spin 12s linear infinite}
@keyframes tick{to{transform:translateX(-50%)}}
@keyframes spin{to{transform:rotate(360deg)}}
.ticker-btn{flex:none;display:grid;place-items:center;width:44px;height:44px;margin:0 12px;border-radius:50%;border:1px solid var(--line);background:var(--bg);color:var(--ink);cursor:pointer;position:relative;z-index:1}
.ticker-btn svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.8}
.ticker-btn .i-play{display:none;fill:currentColor;stroke:none}
.ticker.pauza .i-pause{display:none}.ticker.pauza .i-play{display:block}

/* ── sekcije ── */
.sec{padding:120px 0}
@media (max-width:767px){.sec{padding:72px 0}}
.sec-head{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:16px 40px;margin-bottom:56px}
.sec-head h2,.big-h{font:400 clamp(2.4rem,5.4vw,4.6rem)/.98 var(--serif);letter-spacing:-.02em}
.sec-head p{color:var(--muted);max-width:38ch}

/* ── sobe: indeks + scena ── */
.index{display:grid;gap:40px}
@media (min-width:1000px){.index{grid-template-columns:5fr 6fr;gap:72px;align-items:start}}
.ix-list{counter-reset:ix}
.ix-item a{position:relative;display:grid;grid-template-columns:auto 1fr auto;gap:6px 18px;align-items:baseline;padding:24px 0;border-top:1px solid var(--line);text-decoration:none}
.ix-item:last-child a{border-bottom:1px solid var(--line)}
.ix-item .no{font:500 .8125rem/1 var(--sans);color:var(--muted);font-variant-numeric:tabular-nums;letter-spacing:.04em;width:28px}
.ix-item h3{font:400 clamp(1.7rem,2.6vw,2.2rem)/1.1 var(--serif);transition:transform .35s var(--ease-out),color .2s}
.ix-item .price{font-size:1rem;white-space:nowrap}
.ix-item .facts{grid-column:2/-1;color:var(--muted);font-size:1rem}
@media (min-width:1000px){.ix-item.on h3{color:var(--accent);transform:translateX(10px)}}
@media (hover:hover) and (pointer:fine){.ix-item a:hover h3{color:var(--accent);transform:translateX(10px)}}
.ix-item .ph{grid-column:1/-1;aspect-ratio:4/3;margin-top:16px;border-radius:16px}
.ix-stage{display:none}
@media (min-width:1000px){
  .ix-item .ph{display:none}
  .ix-stage{display:block;position:sticky;top:96px;aspect-ratio:4/5;border-radius:24px;overflow:hidden;background:var(--surface)}
  .ix-stage picture{position:absolute;inset:0;clip-path:inset(100% 0 0 0);transition:clip-path .75s var(--ease-io)}
  .ix-stage picture.on{clip-path:inset(0 0 0 0)}
  .ix-stage picture.mir{transition:none}
  .ix-stage img{width:100%;height:100%;object-fit:cover;transform:scale(1.08);transition:transform 1.2s var(--ease-out)}
  .ix-stage picture.on img{transform:none}
  .tag{position:absolute;left:20px;bottom:20px;z-index:20;display:flex;gap:10px;align-items:center;background:var(--bg);border-radius:999px;padding:10px 18px 10px 12px;font-size:.9375rem;box-shadow:0 8px 24px -8px rgba(28,23,19,.35);overflow:hidden}
  .tag b{font-weight:600;font-variant-numeric:tabular-nums}
  .tag .dot{width:8px;height:8px;border-radius:50%;background:var(--accent)}
  .tag .val{display:inline-block}
  .tag .val.flip{animation:flip .45s var(--ease-out)}
}
@keyframes flip{from{transform:translateY(100%);opacity:0}}

/* ── zašto mi: mirna lista ── */
.why-grid{display:grid;gap:40px;align-items:center}
@media (min-width:900px){.why-grid{grid-template-columns:5fr 7fr;gap:80px}}
.why-ph{aspect-ratio:4/5;border-radius:20px}
.why h2{font:400 clamp(2.4rem,5vw,4.2rem)/.98 var(--serif);letter-spacing:-.02em;margin-bottom:36px}
.why-list li{display:flex;align-items:baseline;gap:20px;padding:20px 0;border-top:1px solid var(--line);font:400 clamp(1.5rem,2.4vw,2rem)/1.2 var(--serif)}
.why-list li:last-child{border-bottom:1px solid var(--line)}
.why-list .no{flex:none;width:28px;font:500 .8125rem/1 var(--sans);color:var(--muted);font-variant-numeric:tabular-nums}
.why-list em{color:var(--accent)}
.why-foot{margin-top:28px}
.js .why-list li{opacity:0;transform:translateY(14px);transition:opacity .6s var(--ease-out),transform .6s var(--ease-out)}
.js .why-list.in li{opacity:1;transform:none}
.why-list.in li:nth-child(2){transition-delay:.06s}.why-list.in li:nth-child(3){transition-delay:.12s}
.why-list.in li:nth-child(4){transition-delay:.18s}.why-list.in li:nth-child(5){transition-delay:.24s}

/* ── kuća: mozaik ── */
.bento{display:grid;gap:12px;grid-template-columns:repeat(2,1fr)}
.bento a{display:block;border-radius:18px;overflow:hidden;position:relative}
.bento .ph{height:100%}
.bento a:nth-child(1){grid-column:1/-1;aspect-ratio:4/3}
.bento a:nth-child(n+2){aspect-ratio:1}
@media (min-width:900px){
  .bento{grid-template-columns:repeat(12,1fr);grid-template-rows:300px 300px;gap:16px}
  .bento a{aspect-ratio:auto!important}
  .bento a:nth-child(1){grid-column:1/6;grid-row:1/3}
  .bento a:nth-child(2){grid-column:6/9;grid-row:1}
  .bento a:nth-child(3){grid-column:9/13;grid-row:1}
  .bento a:nth-child(4){grid-column:6/10;grid-row:2}
  .bento a:nth-child(5){grid-column:10/13;grid-row:2}
}
.js .rv{clip-path:inset(0 0 100% 0 round 18px);transition:clip-path 1s var(--ease-io)}
.js .rv.in{clip-path:inset(0 0 0 0 round 18px)}
.js .rv img{transform:scale(1.15);transition:transform 1.4s var(--ease-out)}
.js .rv.in img{transform:none}
@media (hover:hover) and (pointer:fine){.js .rv.in:hover img{transform:scale(1.04)}}

/* ── recenzije: špil koji se prevlači ── */
.night{background:var(--night);color:#F3EEE6;--muted:#BDB1A3;--line:#3A322B}
.rev-grid{display:grid;gap:48px;align-items:center}
@media (min-width:1000px){.rev-grid{grid-template-columns:4fr 6fr;gap:80px}}
.rev-side p{color:var(--muted);margin-top:20px;max-width:34ch}
.rev-ctrl{display:flex;align-items:center;gap:12px;margin-top:36px}
.rbtn{display:grid;place-items:center;width:52px;height:52px;border-radius:50%;border:1px solid #5A4F45;background:none;color:inherit;cursor:pointer;transition:background-color .2s,transform .16s var(--ease-out)}
.rbtn:hover{background:#2B241E}.rbtn:active{transform:scale(.94)}
.rbtn svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.6}
.count{margin-left:8px;font-variant-numeric:tabular-nums;color:var(--muted)}
.night .link{color:#F3EEE6}
.deck{position:relative;height:420px;touch-action:pan-y;user-select:none;-webkit-user-select:none}
.card{position:absolute;inset:0 0 auto 0;min-height:360px;background:#F3EEE6;color:#1C1713;border-radius:22px;padding:40px 40px 36px;display:flex;flex-direction:column;justify-content:space-between;gap:28px;
  transform-origin:50% 120%;transition:transform .55s var(--ease-out),opacity .4s var(--ease-out);cursor:grab;will-change:transform}
.card.drag{transition:none;cursor:grabbing}
.card q{font:400 clamp(1.4rem,2.2vw,1.9rem)/1.3 var(--serif);quotes:"„" "“"}
.card .who{font-size:.9375rem;color:#5E544A}
.card .who b{color:#1C1713;font-weight:600}
.card .bk{display:inline-flex;align-items:center;gap:8px;margin-top:4px}
@media (max-width:767px){.deck{height:470px}.card{padding:28px 24px;min-height:410px}}

/* ── poziv na kraju ── */
.close{text-align:left}
.close .big{font:400 clamp(3.2rem,10vw,9rem)/.92 var(--serif);letter-spacing:-.03em}
.close .big i{color:var(--accent)}
.close-row{display:flex;flex-wrap:wrap;gap:16px 24px;align-items:center;margin-top:40px}
.close-row a.tel{font-size:1.125rem;text-decoration:none;border-bottom:1px solid currentColor;padding:10px 0}

@media (prefers-reduced-motion:reduce){
  .js .why-list li{opacity:1;transform:none}
  .js .rv{clip-path:none}.js .rv img{transform:none}
  .ticker-track{flex-wrap:wrap}
}
'''


def build():
    items = ''.join(f'''
<li class="ix-item{' on' if i == 0 else ''}" data-i="{i}"><a href="#" data-cena="{s['cena']}" data-jed="{'Soba' if s['broj']==1 else 'Sobe'} br. {s['jedinice']}">
  <span class="no">0{i+1}</span><h3>{s["ime"]}</h3>{cena(s)}
  <p class="facts">{s["osobe"]} {"osobe" if s["osobe"] < 5 else "osoba"} · {s["kreveti"]} · {s["posebno"]}</p>
  {pic(s["img"], s["alt"], "100vw", "ph")}
</a></li>''' for i, s in enumerate(SOBE))
    stage = ''.join(pic(s["img"], "", "(min-width:1000px) 640px, 0px", "on" if i == 0 else "") for i, s in enumerate(SOBE))
    s0 = SOBE[0]

    facts = ['Besplatan privatni parking', 'Recepcija 24/7', 'Aerodrom na 3 km', 'Đakuzi u lux sobama',
             'Brzi WiFi', 'Klima u svakoj sobi', 'Dvorište sa suncobranima']
    lis = ''.join(f'<li>{f}{STAR}</li>' for f in facts)

    bento = [('dvoriste-1', 'Popločano dvorište sa zelenilom u Vili Salute u Nišu'),
             ('zgrada-spolja-1', 'Vila Salute u Nišu noću, natpis na fasadi'),
             ('lux-kupatilo-03', 'Kupatilo sa tušem u lux sobi Vile Salute'),
             ('recepcija-1', 'Prijemni prostor Vile Salute sa aparatom za kafu'),
             ('lux-soba-dzakuzi-17', 'Dnevni deo lux sobe u Vili Salute u Nišu')]
    bento_html = ''.join(f'<a href="#">{pic(n, a, "(min-width:900px) 40vw, 50vw", "ph rv")}</a>' for n, a in bento)

    cards = ''.join(f'''<figure class="card" data-k="{k}" aria-hidden="{'false' if k == 0 else 'true'}"><blockquote style="margin:0"><q lang="{r[3]}">{r[2]}</q></blockquote>
<figcaption class="who"><b>{r[0]}</b> · {r[1]}<br><span class="bk">recenzija sa Booking.com</span></figcaption></figure>''' for k, r in enumerate(REC_D))

    body = f'''
<section class="hero" aria-labelledby="h1">
  <div class="hero-media">{pic("hero-lux-dnevni", "Dnevni deo lux sobe u Vili Salute u Nišu", "100vw", "", eager=True)}</div>
  <div class="hero-card">
    <h1 id="h1"><span class="ln"><span>Sobe u Nišu,</span></span><span class="ln"><span><i>neke i sa đakuzijem</i></span></span></h1>
    <p>Jedanaest soba, od dvokrevetne do lux sobe sa đakuzijem. Besplatan parking, recepcija 24/7 i&nbsp;aerodrom na 3&nbsp;km.</p>
    <div class="hero-cta"><a class="btn" href="#">Rezerviši sobu {ICON["arrow"]}</a><a class="link" href="#sobe">Pogledaj sobe</a></div>
  </div>
</section>

<section class="ticker" aria-label="Ukratko o Vili Salute">
  <div class="ticker-track"><ul>{lis}</ul><ul aria-hidden="true">{lis}</ul></div>
  <button class="ticker-btn" type="button" aria-pressed="false"><span class="sr">Zaustavi traku</span>{PAUSE}</button>
</section>

<section class="sec" id="sobe" aria-labelledby="h-sobe">
  <div class="wrap">
    <div class="sec-head"><h2 id="h-sobe">Pet tipova soba</h2><p>Svaka ima svoje kupatilo, klimu, TV i aparat za kafu i čaj. Cene su po noćenju.</p></div>
    <div class="index">
      <ul class="ix-list">{items}</ul>
      <div class="ix-stage" aria-hidden="true">{stage}<div class="tag"><span class="dot"></span><span class="val"><b>od {s0["cena"]} €</b> · {'Sobe'} br. {s0["jedinice"]}</span></div></div>
    </div>
  </div>
</section>

<section class="sec why" aria-labelledby="h-why" style="padding-top:0">
  <div class="wrap why-grid">
    {pic("zgrada-spolja-2", "Ulaz u Vilu Salute u Nišu uveče", "(min-width:900px) 460px, 100vw", "ph rv why-ph")}
    <div>
      <h2 id="h-why">Ukratko o&nbsp;kući</h2>
      <ul class="why-list"><li><span class="no">01</span><span>Besplatan privatni parking</span></li><li><span class="no">02</span><span>Recepcija 24/7, i&nbsp;kad stignete u&nbsp;ponoć</span></li><li><span class="no">03</span><span>Aerodrom Konstantin Veliki na 3&nbsp;km</span></li><li><span class="no">04</span><span><em>Đakuzi</em> u&nbsp;svakoj lux sobi</span></li><li><span class="no">05</span><span>Klima, brzi WiFi i&nbsp;aparat za kafu u&nbsp;svim sobama</span></li></ul>
      <div class="why-foot"><a class="link" href="#">Svi sadržaji i usluge {ICON["arrow"]}</a></div>
    </div>
  </div>
</section>

<section class="sec" aria-labelledby="h-kuca" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head"><h2 id="h-kuca">Kuća, dvorište i&nbsp;kupatila</h2><a class="link" href="#">Cela galerija {ICON["arrow"]}</a></div>
    <div class="bento">{bento_html}</div>
  </div>
</section>

<section class="sec night" aria-labelledby="h-rec">
  <div class="wrap rev-grid">
    <div class="rev-side">
      <h2 id="h-rec" class="big-h">Šta gosti pišu</h2>
      <p>Prave recenzije, prenete doslovno sa Booking.com. Prevucite karticu ili koristite strelice.</p>
      <div class="rev-ctrl">
        <button class="rbtn" type="button" data-dir="-1"><span class="sr">Prethodna recenzija</span>{LEFT}</button>
        <button class="rbtn" type="button" data-dir="1"><span class="sr">Sledeća recenzija</span>{ICON["arrow"]}</button>
        <span class="count" aria-live="polite">1 / {len(REC_D)}</span>
      </div>
      <p><a class="link" href="https://www.booking.com/hotel/rs/guest-house-vila-salute.html" rel="noopener">Sve recenzije na Booking.com</a></p>
    </div>
    <div class="deck">{cards}</div>
  </div>
</section>

<section class="sec close" aria-labelledby="h-close">
  <div class="wrap">
    <h2 id="h-close" class="big">Vidimo se <i>u Nišu.</i></h2>
    <div class="close-row"><a class="btn" href="#">Rezerviši sobu {ICON["arrow"]}</a><a class="tel" href="tel:+381659400200">+381 65 940 0200</a></div>
  </div>
</section>
'''
    js = '''<script>
(function(){
var H=document.documentElement;H.classList.add('js');
var RM=matchMedia('(prefers-reduced-motion: reduce)').matches;

/* header: sakrij pri skrolu na dole, pokaži na gore */
var head=document.querySelector('.site-head'),ly=scrollY;
addEventListener('scroll',function(){var y=scrollY;if(!H.classList.contains('menu-open'))head.classList.toggle('sakrij',y>ly&&y>300);ly=y;},{passive:true});

/* traka: pauza */
var tk=document.querySelector('.ticker'),tb=tk.querySelector('.ticker-btn');
tb.addEventListener('click',function(){var p=tk.classList.toggle('pauza');tb.setAttribute('aria-pressed',String(p));tb.querySelector('.sr').textContent=p?'Pokreni traku':'Zaustavi traku';});

/* sobe: scena prati izabranu sobu */
var st=[].slice.call(document.querySelectorAll('.ix-stage picture')),it=[].slice.call(document.querySelectorAll('.ix-item')),
    val=document.querySelector('.tag .val'),cur=0,z=1;
function on(i){i=+i;if(i===cur)return;var p=st[i];p.classList.add('mir');p.classList.remove('on');p.offsetWidth;p.classList.remove('mir');
  p.style.zIndex=++z;p.classList.add('on');var old=cur;cur=i;
  setTimeout(function(){st.forEach(function(q,k){if(k!==cur){q.classList.add('mir');q.classList.remove('on');}});},800);
  it.forEach(function(li,k){li.classList.toggle('on',k===i)});
  var a=it[i].querySelector('a');val.innerHTML='<b>od '+a.dataset.cena+' €</b> · '+a.dataset.jed;val.classList.remove('flip');val.offsetWidth;val.classList.add('flip');}
it.forEach(function(li){var a=li.querySelector('a'),f=function(){on(li.dataset.i)};a.addEventListener('mouseenter',f);a.addEventListener('focus',f);});

/* otkrivanje fotografija */
var rv=document.querySelectorAll('.rv,.why-list');
if('IntersectionObserver' in window&&!RM){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -12% 0px'});rv.forEach(function(e){io.observe(e)});}
else rv.forEach(function(e){e.classList.add('in')});

/* recenzije: špil */
var deck=document.querySelector('.deck'),cards=[].slice.call(deck.querySelectorAll('.card')),cnt=document.querySelector('.count'),N=cards.length,top=0;
function lay(){cards.forEach(function(c,k){var d=(k-top+N)%N;c.style.zIndex=N-d;
  c.style.transform=d>2?'translateY(36px) scale(.88)':'translateY('+(d*14)+'px) scale('+(1-d*.04)+')';
  c.style.opacity=d>2?0:1;c.setAttribute('aria-hidden',d?'true':'false');});cnt.textContent=(top+1)+' / '+N;}
function go(dir){var c=cards[top];
  if(dir>0){c.style.transform='translateX(115%) rotate(10deg)';c.style.opacity=0;setTimeout(function(){top=(top+1)%N;lay();},RM?0:260);}
  else{top=(top-1+N)%N;var n=cards[top];n.classList.add('drag');n.style.zIndex=N+1;n.style.transform='translateX(-115%) rotate(-10deg)';n.style.opacity=0;n.offsetWidth;n.classList.remove('drag');lay();}}
document.querySelectorAll('.rbtn').forEach(function(b){b.addEventListener('click',function(){go(+b.dataset.dir)})});
var sx=0,dx=0,t0=0,act=null;
deck.addEventListener('pointerdown',function(e){var c=e.target.closest('.card');if(!c||c!==cards[top])return;act=c;sx=e.clientX;dx=0;t0=performance.now();c.classList.add('drag');c.setPointerCapture(e.pointerId);});
deck.addEventListener('pointermove',function(e){if(!act)return;dx=e.clientX-sx;act.style.transform='translateX('+dx+'px) rotate('+(dx/22)+'deg)';});
function end(){if(!act)return;var v=Math.abs(dx)/(performance.now()-t0);act.classList.remove('drag');
  if(Math.abs(dx)>110||v>.6){var s=dx>0?1:-1;act.style.transform='translateX('+(s*120)+'%) rotate('+(s*12)+'deg)';act.style.opacity=0;setTimeout(function(){top=(top+1)%N;lay();},260);}
  else lay();act=null;}
deck.addEventListener('pointerup',end);deck.addEventListener('pointercancel',end);
lay();
})();
</script>'''
    logo = logo_svg('Instrument Serif', 400)
    return f'''<!DOCTYPE html>
<html lang="sr-Latn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Smer D · Moderna kuća – Vila Salute</title>
<meta name="description" content="Predlog dizajna početne stranice – Vila Salute, Niš. Interni predlog agencije Avella.">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#F3EEE6">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Geist:wght@400;500;600&display=swap">
<!-- Predlog: fontovi se u finalnoj verziji hostuju lokalno (preload + swap). -->
<style>{BASE_CSS}{CSS}</style>
</head>
<body>
{header(logo)}
<main id="glavno">
{body}
</main>
{footer()}
{actionbar()}
{COMMON_JS}
{js}
</body>
</html>
'''


if __name__ == '__main__':
    open('predlozi/smer-d.html', 'w', encoding='utf-8').write(build())
    print('ok')
