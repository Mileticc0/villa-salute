/* Vila Salute – kalendar dostupnosti, forma za rezervaciju i stranice statusa plaćanja.
   Podaci: GET {api}kalendar.php?soba=lux&od=YYYY-MM-DD&do=YYYY-MM-DD
           → { "units": 5, "free": { "2026-12-10": 0, "2026-12-11": 2 }, "demo": false }
   (datum kojeg nema u "free" = sve jedinice slobodne).
   Kad API ne radi (lokalno, bez PHP-a) prikazuju se DEMO podaci, jasno označeni.
   Cena ovde je samo orijentaciona – konačni iznos računa server. */
(function () {
  'use strict';
  var B = window.VS_BOOK;
  if (!B) return;
  var C = B.cal, $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var LOC = { sr: 'sr-Latn', en: 'en-GB', de: 'de-DE', bg: 'bg-BG', mk: 'mk-MK', ro: 'ro-RO' }[B.lang] || 'en-GB';
  var ARR_L = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg>';
  var ARR_R = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>';
  var Q = new URLSearchParams(location.search);

  /* ── datumi ── */
  function iso(d) { return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); }
  function parse(s) { var p = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || ''); return p ? new Date(+p[1], +p[2] - 1, +p[3]) : null; }
  function addDays(d, n) { return new Date(d.getFullYear(), d.getMonth(), d.getDate() + n); }
  function nightsBetween(a, b) { return Math.round((b - a) / 864e5); }
  var fmtDate = new Intl.DateTimeFormat(LOC, { day: 'numeric', month: 'short', year: 'numeric' });
  var fmtLong = new Intl.DateTimeFormat(LOC, { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
  function money(n) { return B.lang === 'en' ? '€' + n : n + ' €'; }
  function nightsWord(n) {
    if (B.lang !== 'sr') return n === 1 ? C.nights1 : C.nights2;
    var a = n % 10, b = n % 100;
    return a === 1 && b !== 11 ? C.nights1 : (a >= 2 && a <= 4 && (b < 12 || b > 14) ? C.nights2 : C.nights5);
  }
  var TODAY = new Date(); TODAY = new Date(TODAY.getFullYear(), TODAY.getMonth(), TODAY.getDate());
  var MAX = addDays(TODAY, 365);

  /* ── dostupnost ── */
  var cache = {};
  function demoData(room) {
    var units = B.rooms[room].units, free = {};
    for (var d = TODAY; d < MAX; d = addDays(d, 1)) {
      var h = ((d.getFullYear() * 372 + d.getMonth() * 31 + d.getDate()) * 2654435761 + room.length * 97) % 1000 / 10;
      if (h < 24) free[iso(d)] = 0;
      else if (h < 30 && units > 1) free[iso(d)] = units - 1;
    }
    return { units: units, free: free, demo: true };
  }
  function load(room) {
    if (cache[room]) return Promise.resolve(cache[room]);
    var u = B.api + 'kalendar.php?soba=' + encodeURIComponent(room) + '&od=' + iso(TODAY) + '&do=' + iso(MAX);
    return fetch(u, { headers: { Accept: 'application/json' } })
      .then(function (r) { if (!r.ok) throw 0; return r.json(); })
      .then(function (d) { if (!d || typeof d.free !== 'object') throw 0; return d; })
      .catch(function () {
        console.info('[DEMO] Kalendar: API nije dostupan, prikazuju se primer podaci za „' + room + '“.');
        return demoData(room);
      })
      .then(function (d) { cache[room] = d; return d; });
  }
  function freeOn(data, d) { var k = iso(d); return k in data.free ? data.free[k] : data.units; }
  function rangeOk(data, a, b) { for (var d = a; d < b; d = addDays(d, 1)) if (freeOn(data, d) < 1) return false; return true; }

  /* ── kalendar ── */
  function Calendar(el, opts) {
    this.el = el; this.room = opts.room; this.onChange = opts.onChange || function () {};
    this.start = null; this.end = null; this.data = null;
    var two = matchMedia('(min-width:760px)');
    this.two = two.matches;
    var self = this;
    two.addEventListener && two.addEventListener('change', function (e) { self.two = e.matches; self.render(); });
    this.view = new Date(TODAY.getFullYear(), TODAY.getMonth(), 1);
    el.addEventListener('click', function (e) {
      var b = e.target.closest('button');
      if (!b || !el.contains(b)) return;
      if (b.dataset.nav) { self.view = new Date(self.view.getFullYear(), self.view.getMonth() + +b.dataset.nav, 1); self.render(); return; }
      if (b.dataset.clear !== undefined) { self.set(null, null); return; }
      if (b.dataset.d && b.getAttribute('aria-disabled') !== 'true') self.pick(parse(b.dataset.d), b.dataset.d);
    });
    el.addEventListener('keydown', function (e) {
      var b = e.target.closest('.day'); if (!b) return;
      var step = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -7, ArrowDown: 7 }[e.key];
      if (!step) return;
      e.preventDefault();
      var t = iso(addDays(parse(b.dataset.d), step)), n = $('.day[data-d="' + t + '"]', el);
      if (n) n.focus();
    });
  }
  Calendar.prototype.setRoom = function (room) {
    var self = this; this.room = room; this.el.setAttribute('aria-busy', 'true');
    return load(room).then(function (d) {
      self.data = d; self.el.removeAttribute('aria-busy');
      if (self.start && self.end && !rangeOk(d, self.start, self.end)) { self.start = self.end = null; self.msg = C.busyRange; }
      self.render(); self.onChange(self);
    });
  };
  Calendar.prototype.set = function (a, b) { this.start = a; this.end = b; this.msg = ''; this.render(); this.onChange(this); };
  Calendar.prototype.pick = function (d, key) {
    this.msg = '';
    if (!this.start || this.end || d <= this.start) {
      if (freeOn(this.data, d) < 1) return;
      this.start = d; this.end = null;
    } else if (rangeOk(this.data, this.start, d)) {
      this.end = d;
    } else {
      this.msg = C.busyRange;
      if (freeOn(this.data, d) > 0) { this.start = d; this.end = null; }
    }
    this.render(); this.onChange(this);
    var f = $('.day[data-d="' + key + '"]', this.el); if (f) f.focus();
  };
  Calendar.prototype.month = function (first) {
    var y = first.getFullYear(), m = first.getMonth(), days = new Date(y, m + 1, 0).getDate();
    var lead = (first.getDay() + 6) % 7, html = '';
    html += '<div class="cal-month"><h3 id="cm-' + y + '-' + m + '">' + C.months[m] + ' ' + y + '</h3>';
    html += '<div class="cal-grid" role="group" aria-labelledby="cm-' + y + '-' + m + '">';
    C.dows.forEach(function (w) { html += '<span class="dow" aria-hidden="true">' + w + '</span>'; });
    for (var i = 0; i < lead; i++) html += '<span aria-hidden="true"></span>';
    for (var dd = 1; dd <= days; dd++) {
      var d = new Date(y, m, dd), k = iso(d), cls = ['day'], dis = false, state;
      var past = d < TODAY || d >= MAX, free = this.data ? freeOn(this.data, d) : this.data;
      var choosingEnd = this.start && !this.end && d > this.start;
      if (past) { cls.push('past'); dis = true; state = ''; }
      else if (free < 1) {
        cls.push('busy'); state = C.busy;
        dis = !(choosingEnd && rangeOk(this.data, this.start, d));
      } else {
        cls.push(free === 1 && this.data.units > 1 ? 'free few' : 'free');
        state = C.free + (this.data.units > 1 ? ' (' + free + ' ' + (free === 1 ? C.free1 : C.freeN) + ')' : '');
      }
      if (+d === +TODAY) cls.push('today');
      var sel = false;
      if (this.start && +d === +this.start) { cls.push('start'); sel = true; }
      if (this.end && +d === +this.end) { cls.push('end'); sel = true; }
      if (this.start && this.end && d > this.start && d < this.end) cls.push('in-range');
      html += '<button type="button" class="' + cls.join(' ') + '" data-d="' + k + '"' + (dis ? ' aria-disabled="true" tabindex="-1"' : '') +
        (sel ? ' aria-pressed="true"' : '') + ' aria-label="' + fmtLong.format(d) + (state ? ', ' + state : '') + '">' + dd + '</button>';
    }
    return html + '</div></div>';
  };
  Calendar.prototype.render = function () {
    if (!this.data) return;
    var first = this.view, second = new Date(first.getFullYear(), first.getMonth() + 1, 1);
    var minV = new Date(TODAY.getFullYear(), TODAY.getMonth(), 1), maxV = new Date(MAX.getFullYear(), MAX.getMonth() - (this.two ? 1 : 0), 1);
    var head = '<div class="cal-head"><p class="h">' + C.title + (this.data.demo ? ' <span class="cal-demo">' + C.demo + '</span>' : '') + '</p>' +
      '<div class="cal-nav"><button type="button" data-nav="-1"' + (first <= minV ? ' disabled' : '') + '><span class="sr">' + C.prevM + '</span>' + ARR_L + '</button>' +
      '<button type="button" data-nav="1"' + (first >= maxV ? ' disabled' : '') + '><span class="sr">' + C.nextM + '</span>' + ARR_R + '</button></div></div>';
    var hint = !this.start ? C.pick : (!this.end ? C.pickOut : '');
    var months = '<div class="cal-months' + (this.two ? ' two' : '') + '">' + this.month(first) + (this.two ? this.month(second) : '') + '</div>';
    var legend = '<div class="cal-legend"><span><i class="l-free"></i>' + C.free + '</span><span><i class="l-busy"></i>' + C.busy + '</span>' + (this.data && this.data.units > 1 ? '<span><i class="l-few"></i>' + C.few + '</span>' : '') + '<span><i class="l-sel"></i>' + C.sel + '</span></div>';
    var sum = '<div class="cal-sum" aria-live="polite">';
    if (this.start && this.end) {
      var n = nightsBetween(this.start, this.end), price = B.rooms[this.room].price;
      sum += '<div><p class="muted">' + fmtDate.format(this.start) + ' – ' + fmtDate.format(this.end) + ' · ' + n + ' ' + nightsWord(n) + '</p>' +
        '<p class="tot">' + B.from + ' ' + money(n * price) + '</p></div><div style="display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center">' +
        '<button type="button" class="link" data-clear style="background:none;border:0;cursor:pointer;padding:0;color:inherit">' + C.clear + '</button>' +
        (this.el.hasAttribute('data-in-form') ? '' : '<a class="btn" data-main-cta href="' + B.book + '?soba=' + this.room + '&od=' + iso(this.start) + '&do=' + iso(this.end) + '">' + B.bookDates + '</a>') + '</div>';
    } else {
      sum += '<p class="muted">' + (this.msg || hint) + '</p>';
    }
    sum += '</div>';
    if (this.msg && this.start && this.end) sum += '<p class="muted">' + this.msg + '</p>';
    var demo = this.data.demo ? '<p class="note" style="margin-top:12px">' + C.demoNote + '</p>' : '';
    var focused = document.activeElement && this.el.contains(document.activeElement) ? document.activeElement.dataset.d : null;
    this.el.innerHTML = head + months + legend + sum + demo;
    if (focused) { var f = $('.day[data-d="' + focused + '"]', this.el); if (f) f.focus(); }
  };

  /* ── kalendar na stranici sobe ── */
  $$('[data-cal]:not([data-in-form])').forEach(function (el) {
    var cal = new Calendar(el, { room: el.dataset.room });
    cal.setRoom(el.dataset.room);
  });

  /* ── forma za rezervaciju ── */
  var form = $('#rez-forma');
  if (form) {
    var calEl = $('[data-cal]', form), P = B.msg, out = $('.alert', form), submit = $('button[type=submit]', form);
    var S = function (k) { return $('[data-s="' + k + '"]', form); };
    var guests = $('#gosti', form);
    var room = function () { var r = $('input[name=soba]:checked', form); return r ? r.value : null; };
    var cal = new Calendar(calEl, { room: room(), onChange: summary });

    function fillGuests() {
      var max = B.rooms[room()].max, cur = +guests.value || Math.min(2, max);
      guests.innerHTML = '';
      for (var i = 1; i <= max; i++) { var o = document.createElement('option'); o.value = i; o.textContent = i; if (i === Math.min(cur, max)) o.selected = true; guests.appendChild(o); }
    }
    function summary() {
      var r = B.rooms[room()], ok = cal.start && cal.end;
      $('.sum-empty', form).hidden = !!ok;
      S('room').textContent = r ? r.name : '—';
      S('in').textContent = cal.start ? fmtDate.format(cal.start) : '—';
      S('out').textContent = cal.end ? fmtDate.format(cal.end) : '—';
      var n = ok ? nightsBetween(cal.start, cal.end) : 0;
      S('nights').textContent = n ? n + ' ' + nightsWord(n) : '—';
      S('price').textContent = r ? B.from + ' ' + money(r.price) : '—';
      S('total').textContent = n ? B.from + ' ' + money(n * r.price) : '—';
      S('deposit').textContent = n ? money(Math.round(n * r.price * B.pct) / 100) : '—';
      if (ok) $('#datumi-err').textContent = '';
    }
    function setMode() {
      var pay = $('input[name=nacin]:checked', form).value === 'placanje';
      submit.firstChild.textContent = (pay ? P.submitPay : P.submitInq) + ' ';
    }
    $$('input[name=soba]', form).forEach(function (r) {
      r.addEventListener('change', function () { $('#soba-err').textContent = ''; fillGuests(); cal.setRoom(room()); });
    });
    $$('input[name=nacin]', form).forEach(function (r) { r.addEventListener('change', setMode); });

    /* početno stanje iz adrese: ?soba=lux&od=2026-12-10&do=2026-12-12 */
    var qs = Q.get('soba');
    if (qs && B.rooms[qs]) { var inp = $('input[name=soba][value="' + qs + '"]', form); if (inp) inp.checked = true; cal.room = qs; }
    fillGuests(); setMode();
    cal.setRoom(room()).then(function () {
      var a = parse(Q.get('od')), b = parse(Q.get('do'));
      if (a && b && a >= TODAY && b > a && b <= MAX && rangeOk(cal.data, a, b)) { cal.view = new Date(a.getFullYear(), a.getMonth(), 1); cal.set(a, b); }
    });

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      out.className = 'alert'; out.textContent = '';
      var first = null, bad = function (el, msgEl, msg) { if (msgEl) msgEl.textContent = msg; if (el) el.setAttribute('aria-invalid', 'true'); if (!first) first = el || msgEl; };
      if (!room()) bad($('input[name=soba]', form), $('#soba-err'), P.errRoom);
      if (!(cal.start && cal.end)) bad($('.day:not([aria-disabled="true"])', calEl), $('#datumi-err'), P.errDates); else $('#datumi-err').textContent = '';
      $$('.form [required]', form).forEach(function (f) {
        var err = $('#' + f.id + '-err'), ok = f.checkValidity();
        f.setAttribute('aria-invalid', String(!ok));
        if (err) err.textContent = ok ? '' : (f.type === 'email' ? window.VS_T.errEmail : window.VS_T.errReq);
        if (!ok && !first) first = f;
      });
      var terms = $('#uslovi', form);
      if (!terms.checked) bad(terms, $('#uslovi-err'), P.errTerms); else { $('#uslovi-err').textContent = ''; terms.removeAttribute('aria-invalid'); }
      if (first) { first.focus(); first.scrollIntoView({ block: 'center' }); return; }

      var fd = new FormData(form);
      fd.set('od', iso(cal.start)); fd.set('do', iso(cal.end)); fd.set('jezik', B.lang);
      submit.disabled = true; out.textContent = P.sending;
      fetch(B.api + 'csrf.php', { credentials: 'same-origin' })
        .then(function (r) { if (!r.ok) throw 0; return r.json(); })
        .then(function (t) { fd.set('csrf', t.token); return fetch(B.api + 'rezervacija.php', { method: 'POST', body: fd, credentials: 'same-origin' }); })
        .then(function (r) { return r.json().then(function (d) { return { ok: r.ok, d: d }; }); })
        .then(function (res) {
          var d = res.d || {};
          if (!res.ok || d.error) { out.className = 'alert bad'; out.textContent = d.error || P.apiDown; submit.disabled = false; return; }
          if (d.redirect && d.redirect.action) {
            /* hosted stranica banke: POST sa poljima koja je potpisao server */
            var f = document.createElement('form'); f.method = 'post'; f.action = d.redirect.action;
            Object.keys(d.redirect.fields || {}).forEach(function (k) { var i = document.createElement('input'); i.type = 'hidden'; i.name = k; i.value = d.redirect.fields[k]; f.appendChild(i); });
            document.body.appendChild(f); f.submit(); return;
          }
          if (d.redirect && d.redirect.url) { location.href = d.redirect.url; return; }
          out.className = 'alert ok'; out.textContent = P.inqOk.replace('{ref}', d.ref || '');
          form.reset(); cal.set(null, null); fillGuests(); setMode(); submit.disabled = false;
        })
        .catch(function () { out.className = 'alert bad'; out.textContent = P.apiDown; submit.disabled = false; });
    });
  }

  /* ── stranice uspeh / neuspeh ── */
  var rec = $('[data-status]');
  if (rec) {
    var id = Q.get('oid');
    var done = function () { rec.removeAttribute('aria-busy'); var l = $('[data-loading]'); if (l) l.hidden = true; };
    if (!id) { done(); return; }
    fetch(B.api + 'status.php?oid=' + encodeURIComponent(id) + '&t=' + encodeURIComponent(Q.get('t') || ''), { credentials: 'same-origin' })
      .then(function (r) { if (!r.ok) throw 0; return r.json(); })
      .then(function (d) { $$('dd[data-k]', rec).forEach(function (dd) { if (d[dd.dataset.k] != null) dd.textContent = d[dd.dataset.k]; }); })
      .catch(function () { console.info('[DEMO] Status plaćanja: API nije dostupan.'); })
      .then(done);
  }
})();
