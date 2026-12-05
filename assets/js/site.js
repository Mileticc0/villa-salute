/* Vila Salute – zajednički JS (bez biblioteka) */
(function () {
  'use strict';
  var H = document.documentElement;
  H.classList.add('js');
  var RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var T = window.VS_T || {};

  /* ── meni ── */
  var burger = $('.burger'), nav = $('#meni');
  if (burger && nav) {
    var setMenu = function (open) {
      burger.setAttribute('aria-expanded', String(open));
      H.classList.toggle('menu-open', open);
    };
    burger.addEventListener('click', function () { setMenu(burger.getAttribute('aria-expanded') !== 'true'); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && burger.getAttribute('aria-expanded') === 'true') { setMenu(false); burger.focus(); }
    });
  }

  /* ── izbor jezika: zatvori na klik van menija i na Escape ── */
  var dd = $('.lang-dd');
  if (dd) {
    document.addEventListener('click', function (e) { if (dd.open && !dd.contains(e.target)) dd.open = false; });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && dd.open) { dd.open = false; $('summary', dd).focus(); } });
  }

  /* ── header: sakrij pri skrolu na dole ── */
  var head = $('.site-head'), lastY = scrollY;
  addEventListener('scroll', function () {
    var y = scrollY;
    if (head && !H.classList.contains('menu-open')) head.classList.toggle('sakrij', y > lastY && y > 320);
    if (dd && dd.open && y > lastY) dd.open = false;
    lastY = y;
  }, { passive: true });
  document.addEventListener('focusin', function () { if (head) head.classList.remove('sakrij'); });

  /* ── donja traka: skrivena dok je glavno dugme stranice na ekranu ── */
  var cta = $('[data-main-cta]'), bar = $('.actionbar');
  if (cta && bar && 'IntersectionObserver' in window) {
    bar.classList.add('skriven');
    new IntersectionObserver(function (es) {
      var e = es[0];
      bar.classList.toggle('skriven', e.isIntersecting || e.boundingClientRect.top > 0);
    }).observe(cta);
  }

  /* ── traka sa činjenicama ── */
  $$('.ticker').forEach(function (tk) {
    var b = $('.ticker-btn', tk);
    if (!b) return;
    b.addEventListener('click', function () {
      var p = tk.classList.toggle('pauza');
      b.setAttribute('aria-pressed', String(p));
      $('.sr', b).textContent = p ? (T.tickerPlay || 'Pokreni traku') : (T.tickerPause || 'Zaustavi traku');
    });
  });

  /* ── sobe: scena prati izabranu sobu ── */
  var stage = $$('.ix-stage picture'), items = $$('.ix-item'), val = $('.tag .val'), cur = 0, z = 1;
  function showRoom(i) {
    i = +i; if (i === cur || !stage[i]) return;
    var p = stage[i];
    p.classList.add('mir'); p.classList.remove('on'); void p.offsetWidth; p.classList.remove('mir');
    p.style.zIndex = ++z; p.classList.add('on'); cur = i;
    setTimeout(function () { stage.forEach(function (q, k) { if (k !== cur) { q.classList.add('mir'); q.classList.remove('on'); } }); }, 800);
    items.forEach(function (li, k) { li.classList.toggle('on', k === i); });
    if (val) {
      var a = $('a', items[i]);
      val.innerHTML = '<b>' + a.dataset.cena + '</b> · ' + a.dataset.jed;
      val.classList.remove('flip'); void val.offsetWidth; val.classList.add('flip');
    }
  }
  items.forEach(function (li) {
    var a = $('a', li), f = function () { showRoom(li.dataset.i); };
    a.addEventListener('mouseenter', f); a.addEventListener('focus', f);
  });

  /* ── otkrivanje fotografija i lista ── */
  var rv = $$('.rv, .rv-list');
  if ('IntersectionObserver' in window && !RM) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting || e.boundingClientRect.top < 0) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -10% 0px' });
    rv.forEach(function (e) { io.observe(e); });
  } else rv.forEach(function (e) { e.classList.add('in'); });

  /* ── recenzije: špil koji se prevlači ── */
  var deck = $('.deck');
  if (deck) {
    var cards = $$('.card', deck), cnt = $('.count'), N = cards.length, top = 0;
    var lay = function () {
      cards.forEach(function (c, k) {
        var d = (k - top + N) % N;
        c.style.zIndex = N - d;
        c.style.transform = d > 2 ? 'translateY(36px) scale(.88)' : 'translateY(' + (d * 14) + 'px) scale(' + (1 - d * 0.04) + ')';
        c.style.opacity = d > 2 ? 0 : 1;
        c.setAttribute('aria-hidden', d ? 'true' : 'false');
      });
      if (cnt) cnt.textContent = (top + 1) + ' / ' + N;
    };
    var go = function (dir) {
      if (dir > 0) {
        var c = cards[top];
        c.style.transform = 'translateX(115%) rotate(10deg)'; c.style.opacity = 0;
        setTimeout(function () { top = (top + 1) % N; lay(); }, RM ? 0 : 260);
      } else {
        top = (top - 1 + N) % N;
        var n = cards[top];
        n.classList.add('drag'); n.style.zIndex = N + 1; n.style.transform = 'translateX(-115%) rotate(-10deg)'; n.style.opacity = 0;
        void n.offsetWidth; n.classList.remove('drag'); lay();
      }
    };
    $$('.rbtn').forEach(function (b) { b.addEventListener('click', function () { go(+b.dataset.dir); }); });
    var sx = 0, dx = 0, t0 = 0, act = null;
    deck.addEventListener('pointerdown', function (e) {
      var c = e.target.closest('.card'); if (!c || c !== cards[top]) return;
      act = c; sx = e.clientX; dx = 0; t0 = performance.now(); c.classList.add('drag'); c.setPointerCapture(e.pointerId);
    });
    deck.addEventListener('pointermove', function (e) {
      if (!act) return; dx = e.clientX - sx;
      act.style.transform = 'translateX(' + dx + 'px) rotate(' + (dx / 22) + 'deg)';
    });
    var end = function () {
      if (!act) return;
      var v = Math.abs(dx) / Math.max(1, performance.now() - t0);
      act.classList.remove('drag');
      if (Math.abs(dx) > 110 || v > 0.6) {
        var s = dx > 0 ? 1 : -1;
        act.style.transform = 'translateX(' + (s * 120) + '%) rotate(' + (s * 12) + 'deg)'; act.style.opacity = 0;
        setTimeout(function () { top = (top + 1) % N; lay(); }, 260);
      } else lay();
      act = null;
    };
    deck.addEventListener('pointerup', end); deck.addEventListener('pointercancel', end);
    lay();
  }

  /* ── lightbox (galerija soba i galerija) ── */
  var lb = null, lbItems = [], lbI = 0, lbTrack, lbCount, lbCap, lbLast;
  function buildLb() {
    lb = document.createElement('div');
    lb.className = 'lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.setAttribute('aria-label', T.gallery || 'Galerija');
    var arrow = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6"/></svg>';
    var arrowL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H6M11 6l-6 6 6 6"/></svg>';
    lb.innerHTML = '<div class="lb-top"><span class="lb-count" aria-live="polite"></span><button class="lb-btn lb-close" type="button"><span class="sr">' + (T.close || 'Zatvori') + '</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button></div>' +
      '<div class="lb-stage"><button class="lb-btn lb-prev" type="button"><span class="sr">' + (T.prev || 'Prethodna') + '</span>' + arrowL + '</button><div class="lb-track"></div><button class="lb-btn lb-next" type="button"><span class="sr">' + (T.next || 'Sledeća') + '</span>' + arrow + '</button></div>' +
      '<div class="lb-bottom"></div>';
    document.body.appendChild(lb);
    lbTrack = $('.lb-track', lb); lbCount = $('.lb-count', lb); lbCap = $('.lb-bottom', lb);
    $('.lb-close', lb).addEventListener('click', closeLb);
    $('.lb-prev', lb).addEventListener('click', function () { moveLb(-1); });
    $('.lb-next', lb).addEventListener('click', function () { moveLb(1); });
    lb.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') closeLb();
      else if (e.key === 'ArrowRight') moveLb(1);
      else if (e.key === 'ArrowLeft') moveLb(-1);
      else if (e.key === 'Tab') {
        var f = $$('button', lb); var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
    var sx = 0, dx = 0, down = false, w = 1;
    lbTrack.addEventListener('pointerdown', function (e) { down = true; sx = e.clientX; dx = 0; w = lbTrack.offsetWidth; lbTrack.classList.add('drag'); lbTrack.setPointerCapture(e.pointerId); });
    lbTrack.addEventListener('pointermove', function (e) { if (!down) return; dx = e.clientX - sx; lbTrack.style.transform = 'translateX(' + (-lbI * w + dx) + 'px)'; });
    var up = function () { if (!down) return; down = false; lbTrack.classList.remove('drag'); if (Math.abs(dx) > 60) moveLb(dx < 0 ? 1 : -1); else setLb(lbI); };
    lbTrack.addEventListener('pointerup', up); lbTrack.addEventListener('pointercancel', up);
    lb.addEventListener('click', function (e) { if (e.target.classList.contains('lb-slide')) closeLb(); });
  }
  function setLb(i) {
    lbI = (i + lbItems.length) % lbItems.length;
    lbTrack.style.transform = 'translateX(' + (-lbI * 100) + '%)';
    lbCount.textContent = (lbI + 1) + ' / ' + lbItems.length;
    lbCap.textContent = lbItems[lbI].alt;
    [lbI - 1, lbI, lbI + 1].forEach(function (k) {
      var it = lbItems[(k + lbItems.length) % lbItems.length], img = it.el;
      if (!img.src) { img.src = it.src; img.srcset = it.srcset; }
    });
  }
  function moveLb(d) { setLb(lbI + d); }
  function openLb(list, i, opener) {
    if (!lb) buildLb();
    lbItems = list; lbLast = opener;
    lbTrack.innerHTML = '';
    list.forEach(function (it) {
      var s = document.createElement('div'); s.className = 'lb-slide';
      var img = document.createElement('img'); img.alt = it.alt; img.sizes = '100vw'; img.decoding = 'async';
      s.appendChild(img); lbTrack.appendChild(s); it.el = img;
    });
    lbTrack.classList.add('drag'); setLb(i); void lbTrack.offsetWidth; lbTrack.classList.remove('drag');
    lb.classList.add('open'); H.style.overflow = 'hidden';
    $('.lb-close', lb).focus();
  }
  function closeLb() { lb.classList.remove('open'); H.style.overflow = ''; if (lbLast) lbLast.focus(); }
  $$('[data-lightbox]').forEach(function (group) {
    var btns = $$('button[data-full]', group);
    btns.forEach(function (b) {
      b.addEventListener('click', function () {
        var vis = btns.filter(function (x) { return !x.hidden; });
        var list = vis.map(function (x) { return { src: x.dataset.full, srcset: x.dataset.srcset, alt: $('img', x).alt }; });
        openLb(list, vis.indexOf(b), b);
      });
    });
  });

  /* ── galerija: filteri ── */
  var filters = $$('.filters button');
  filters.forEach(function (f) {
    f.addEventListener('click', function () {
      filters.forEach(function (x) { x.setAttribute('aria-pressed', String(x === f)); });
      var c = f.dataset.cat;
      $$('.masonry button').forEach(function (b) { b.hidden = !(c === 'sve' || b.dataset.cat === c); });
    });
  });

  /* ── kopiranje kontakta ── */
  $$('.copy-btn').forEach(function (b) {
    b.addEventListener('click', function () {
      var txt = b.dataset.copy, label = b.textContent;
      var done = function () { b.textContent = T.copied || 'Kopirano'; b.classList.add('ok'); setTimeout(function () { b.textContent = label; b.classList.remove('ok'); }, 1800); };
      if (navigator.clipboard) navigator.clipboard.writeText(txt).then(done, function () {});
      else { var t = document.createElement('textarea'); t.value = txt; document.body.appendChild(t); t.select(); document.execCommand('copy'); t.remove(); done(); }
    });
  });

  /* ── mapa: OpenStreetMap pločice u boji sajta, bez biblioteka i bez ključa ── */
  $$('[data-cmap]').forEach(function (box) {
    var D = JSON.parse(box.dataset.cmap), view = $('.cmap-view', box), tl = $('.cmap-tiles', box), pl = $('.cmap-pins', box);
    var T = 256, z = 14, cx = 0, cy = 0, tiles = {}, started = false;
    function wx(lon, zz) { return (lon + 180) / 360 * T * Math.pow(2, zz); }
    function wy(lat, zz) { var r = lat * Math.PI / 180; return (1 - Math.log(Math.tan(r) + 1 / Math.cos(r)) / Math.PI) / 2 * T * Math.pow(2, zz); }
    function fit() {   // najveći zum na kom sve oznake (sa natpisima) staju pored kartice sa adresom
      var W = view.clientWidth, H = view.clientHeight, card = $('.cmap-card', box), over = card && getComputedStyle(card).position === 'absolute';
      var pL = over ? card.offsetLeft + card.offsetWidth + 32 : 24, pR = 76, pT = 28, pB = 28, b;
      function ext(zz) {
        var r = [1e12, -1e12, 1e12, -1e12];
        D.pins.forEach(function (p) {
          var x = wx(p.ll[1], zz), y = wy(p.ll[0], zz), lw = p.el ? p.el.lastChild.offsetWidth : 120;
          r[0] = Math.min(r[0], x - 14); r[1] = Math.max(r[1], x + 14 + lw); r[2] = Math.min(r[2], y - 22); r[3] = Math.max(r[3], y + 22);
        });
        return r;
      }
      var ok = false;
      for (z = 16; z >= 13; z--) { b = ext(z); if (b[1] - b[0] <= W - pL - pR && b[3] - b[2] <= H - pT - pB) { ok = true; break; } }
      if (!ok) {   // usko: kreni od vile, ostalo se vidi prevlačenjem
        var m = D.pins.filter(function (p) { return p.main; })[0]; z = 15;
        cx = wx(m.ll[1], z) + m.el.lastChild.offsetWidth / 2; cy = wy(m.ll[0], z); return;
      }
      cx = b[0] - (pL + (W - pL - pR - (b[1] - b[0])) / 2) + W / 2;
      cy = b[2] - (pT + (H - pT - pB - (b[3] - b[2])) / 2) + H / 2;
    }
    function draw() {
      var W = view.clientWidth, H = view.clientHeight, n = Math.pow(2, z), ox = cx - W / 2, oy = cy - H / 2, need = {};
      for (var tx = Math.floor(ox / T); tx <= Math.floor((ox + W) / T); tx++)
        for (var ty = Math.max(0, Math.floor(oy / T)); ty <= Math.min(n - 1, Math.floor((oy + H) / T)); ty++) {
          var k = z + '/villa-salute/' + (((tx % n) + n) % n) + '/villa-salute/' + ty, key = k + '@' + tx, im = tiles[key];
          need[key] = 1;
          if (!im) {
            im = tiles[key] = new Image(256, 256); im.alt = ''; im.decoding = 'async'; im.draggable = false;
            im.onload = function () { this.classList.add('in'); };
            im.src = 'https://tile.openstreetmap.org/' + k + '.png'; tl.appendChild(im);
          }
          im.style.transform = 'translate(' + (tx * T - ox) + 'px,' + (ty * T - oy) + 'px)';
        }
      Object.keys(tiles).forEach(function (key) { if (!need[key]) { tl.removeChild(tiles[key]); delete tiles[key]; } });
      D.pins.forEach(function (p) {
        p.el.style.transform = 'translate(' + Math.round(wx(p.ll[1], z) - ox) + 'px,' + Math.round(wy(p.ll[0], z) - oy) + 'px)';
      });
    }
    function zoom(d, px, py) {
      var nz = Math.min(18, Math.max(11, z + d)); if (nz === z) return;
      var W = view.clientWidth, H = view.clientHeight, f = Math.pow(2, nz - z);
      px = px == null ? W / 2 : px; py = py == null ? H / 2 : py;
      cx = (cx - W / 2 + px) * f - px + W / 2; cy = (cy - H / 2 + py) * f - py + H / 2; z = nz; draw();
    }
    function start() {
      if (started) return; started = true;
      D.pins.forEach(function (p) {
        var e = document.createElement('div'); e.className = 'cmap-pin' + (p.main ? ' main' : '');
        e.innerHTML = '<span class="dot"></span><span class="lbl"></span>'; e.lastChild.textContent = p.t; pl.appendChild(e); p.el = e;
      });
      fit(); draw(); box.classList.add('ready');
    }
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es, o) { if (es[0].isIntersecting) { start(); o.disconnect(); } }, { rootMargin: '300px' }).observe(box);
    else start();
    // prevlačenje: miš, olovka i prst (vertikalni potez prsta i dalje skroluje stranu – touch-action: pan-y)
    var drag = null;
    view.addEventListener('pointerdown', function (e) { if (e.button || e.target.closest('a')) return; drag = { x: e.clientX, y: e.clientY, cx: cx, cy: cy }; view.setPointerCapture(e.pointerId); view.classList.add('drag'); });
    view.addEventListener('pointermove', function (e) { if (!drag) return; cx = drag.cx - (e.clientX - drag.x); cy = drag.cy - (e.pointerType === 'touch' ? 0 : e.clientY - drag.y); draw(); });
    function end() { drag = null; view.classList.remove('drag'); }
    view.addEventListener('pointerup', end); view.addEventListener('pointercancel', end);
    view.addEventListener('dblclick', function (e) { var r = view.getBoundingClientRect(); zoom(1, e.clientX - r.left, e.clientY - r.top); });
    view.addEventListener('wheel', function (e) { if (!e.ctrlKey && !e.metaKey) return; e.preventDefault(); var r = view.getBoundingClientRect(); zoom(e.deltaY < 0 ? 1 : -1, e.clientX - r.left, e.clientY - r.top); }, { passive: false });
    view.addEventListener('keydown', function (e) {
      var m = { ArrowLeft: [-80, 0], ArrowRight: [80, 0], ArrowUp: [0, -80], ArrowDown: [0, 80] }[e.key];
      if (m) { e.preventDefault(); cx += m[0]; cy += m[1]; draw(); }
      else if (e.key === '+' || e.key === '=') zoom(1); else if (e.key === '-') zoom(-1);
    });
    $$('[data-z]', box).forEach(function (b) { b.addEventListener('click', function () { var d = +b.dataset.z; if (!started) return; if (d) zoom(d); else { fit(); draw(); } }); });
    var rt; addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { if (started) draw(); }, 120); });
  });

  /* ── kontakt forma → /api/kontakt.php (čuva se u bazi i šalje mejlom) ── */
  var cf = $('#kontakt-forma');
  if (cf) {
    cf.addEventListener('submit', function (e) {
      e.preventDefault();
      var out = $('.alert', cf), ok = true;
      $$('[required]', cf).forEach(function (f) {
        var err = $('#' + f.id + '-err'); var bad = !f.checkValidity();
        f.setAttribute('aria-invalid', String(bad)); if (err) err.textContent = bad ? (f.type === 'email' ? T.errEmail : T.errReq) : '';
        if (bad && ok) { f.focus(); ok = false; }
      });
      if (!ok) return;
      var btn = $('button[type=submit]', cf), api = '/villa-salute/api/', fd = new FormData();
      fd.append('ime', cf['k-ime'].value); fd.append('email', cf['k-email'].value); fd.append('telefon', cf['k-tel'].value);
      fd.append('poruka', cf['k-poruka'].value); fd.append('saglasnost', cf.saglasnost.checked ? 'on' : ''); fd.append('website', cf.website.value);
      fd.append('jezik', /^sr/.test(document.documentElement.lang) ? 'sr' : 'en');
      btn.disabled = true; out.className = 'alert'; out.textContent = '';
      fetch(api + 'csrf.php', { credentials: 'same-origin' })
        .then(function (r) { return r.json(); })
        .then(function (c) { fd.append('csrf', c.token || ''); return fetch(api + 'kontakt.php', { method: 'POST', body: fd, credentials: 'same-origin' }); })
        .then(function (r) { return r.json().then(function (d) { return { ok: r.ok && d.ok, d: d }; }); })
        .then(function (x) { out.className = 'alert ' + (x.ok ? 'ok' : 'bad'); out.textContent = x.ok ? T.formOk : (x.d.error || T.formErr); if (x.ok) cf.reset(); })
        .catch(function () { out.className = 'alert bad'; out.textContent = T.formErr; })
        .then(function () { btn.disabled = false; });
    });
  }
})();
