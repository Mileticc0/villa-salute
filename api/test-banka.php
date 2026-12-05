<?php
/* DEMO „banka“ – radi SAMO kad je u config.php 'gateway' => 'test'. Nema kartice, nema novca.
   Pokazuje kako izgleda plaćanje kod banke: 1) kartica  2) 3-D Secure  3) obrada → povratak na sajt.
   Polja kartice su samo primer: nemaju "name", ne šalju se nigde i ne mogu da se menjaju. */
declare(strict_types=1);
require __DIR__ . '/lib/boot.php';

if (cfg('gateway') !== 'test') { http_response_code(404); exit; }
$oid = (string)($_POST['oid'] ?? '');
if (!hash_equals(potpis('test|' . $oid), (string)($_POST['s'] ?? ''))) { http_response_code(403); exit('Neispravan zahtev.'); }
$en = ($_POST['jezik'] ?? 'sr') !== 'sr';
$t = fn(string $sr, string $e) => $en ? $e : $sr;
$iznos = novac((float)($_POST['iznos'] ?? 0), (string)($_POST['valuta'] ?? 'EUR'));
$akcija = '/api/placanje.php?gw=test&povratak=1';
$forma = fn(string $ishod, string $id) => '<form id="' . $id . '" method="post" action="' . $akcija . '" hidden><input type="hidden" name="oid" value="' . e($oid) . '">'
    . '<input type="hidden" name="ishod" value="' . $ishod . '"><input type="hidden" name="sig" value="' . potpis("test-odg|$oid|$ishod") . '"></form>';
header('X-Robots-Tag: noindex');
header('Cache-Control: no-store');
?><!DOCTYPE html>
<html lang="<?= $en ? 'en' : 'sr' ?>"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title><?= $t('Plaćanje karticom (DEMO)', 'Card payment (DEMO)') ?> – Vila Salute</title>
<style>
*{box-sizing:border-box}
body{font:16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif;background:#EEF1F4;color:#18212B;margin:0;min-height:100vh;display:flex;flex-direction:column;align-items:center;padding:16px}
.demo{width:100%;max-width:460px;background:#FFF1C2;color:#5A4300;border-radius:10px;padding:10px 14px;font-size:.875rem;margin-bottom:12px}
main{width:100%;max-width:460px;background:#fff;border-radius:16px;box-shadow:0 1px 2px rgba(0,0,0,.06),0 18px 40px -18px rgba(16,24,40,.35);overflow:hidden}
.top{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:16px 22px;border-bottom:1px solid #E5E9EE}
.bank{display:flex;align-items:center;gap:10px;font-weight:700;letter-spacing:.01em}
.bank i{width:28px;height:28px;border-radius:8px;background:#1F3A5F;display:grid;place-items:center}
.bank i svg,.lock svg{width:16px;height:16px;fill:none;stroke:#fff;stroke-width:1.8}
.lock{display:flex;align-items:center;gap:6px;font-size:.8125rem;color:#2F6B3F}
.lock svg{stroke:#2F6B3F}
.ord{padding:18px 22px;background:#F7F9FB;border-bottom:1px solid #E5E9EE;display:grid;grid-template-columns:1fr auto;gap:2px 16px;font-size:.875rem;color:#5B6675}
.ord b{grid-row:span 2;align-self:center;font-size:1.5rem;color:#18212B;font-variant-numeric:tabular-nums}
.steps{display:flex;gap:6px;padding:18px 22px 0;list-style:none;margin:0}
.steps li{flex:1;font-size:.75rem;color:#8A95A3}
.steps li::before{content:"";display:block;height:4px;border-radius:4px;background:#E2E7ED;margin-bottom:8px;transition:background-color .3s}
.steps li.on{color:#18212B;font-weight:600}.steps li.on::before,.steps li.done::before{background:#1F3A5F}
section{padding:20px 22px 24px}
section[hidden]{display:none}
h1{font-size:1.125rem;margin:0 0 16px}
label{display:block;font-size:.8125rem;color:#5B6675;margin:14px 0 6px}
.in{width:100%;height:48px;border:1px solid #CDD5DF;border-radius:10px;padding:0 14px;font:500 1rem system-ui;color:#18212B;background:#F7F9FB;font-variant-numeric:tabular-nums;letter-spacing:.03em}
.row{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.card{position:relative;height:170px;border-radius:14px;padding:18px 20px;color:#fff;background:linear-gradient(135deg,#1F3A5F,#3B5F8C);display:flex;flex-direction:column;justify-content:space-between;font-variant-numeric:tabular-nums}
.card .chip{width:38px;height:28px;border-radius:6px;background:#D9C38A}
.card .num{font-size:1.25rem;letter-spacing:.12em}
.card .meta{display:flex;justify-content:space-between;font-size:.8125rem;opacity:.9}
.btn{width:100%;min-height:50px;border:0;border-radius:10px;background:#1F3A5F;color:#fff;font:600 1rem system-ui;margin-top:20px;cursor:pointer;transition:background-color .15s,transform .1s}
.btn:hover{background:#17304F}.btn:active{transform:scale(.98)}
.btn:focus-visible,.lnk:focus-visible{outline:2px solid #1F3A5F;outline-offset:3px}
.lnk{display:block;margin:14px auto 0;background:none;border:0;color:#A4321F;font:500 .875rem system-ui;text-decoration:underline;text-underline-offset:3px;cursor:pointer;min-height:44px}
.note{font-size:.8125rem;color:#5B6675;margin:12px 0 0}
.sec3{display:flex;align-items:center;gap:12px;padding:14px;border:1px solid #E5E9EE;border-radius:12px;margin-bottom:6px}
.sec3 i{width:40px;height:40px;border-radius:10px;background:#EAF0F7;display:grid;place-items:center;flex:none}
.sec3 svg{width:22px;height:22px;fill:none;stroke:#1F3A5F;stroke-width:1.6}
.wait{text-align:center;padding:36px 0 20px}
.spin{width:44px;height:44px;margin:0 auto 18px;border-radius:50%;border:3px solid #E2E7ED;border-top-color:#1F3A5F;animation:s .8s linear infinite}
@keyframes s{to{transform:rotate(360deg)}}
@media (prefers-reduced-motion:reduce){.spin{animation-duration:2s}.btn:active{transform:none}}
footer{max-width:460px;font-size:.75rem;color:#8A95A3;text-align:center;margin-top:14px}
</style></head>
<body>
<p class="demo"><strong>DEMO.</strong> <?= $t('Ovako izgleda stranica banke na kojoj gost plaća. Ovo nije prava banka: polja su popunjena primerom i ništa se ne naplaćuje.', 'This is what the bank payment page looks like. It is not a real bank: the fields hold sample values and nothing is charged.') ?></p>
<main>
  <div class="top">
    <span class="bank"><i><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 9.5 12 4l9 5.5M5 10v8M19 10v8M9.5 10v8M14.5 10v8M3 20h18"/></svg></i><?= $t('Demo banka', 'Demo bank') ?></span>
    <span class="lock"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="10.5" width="14" height="10" rx="1.5"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/></svg><?= $t('Zaštićena veza', 'Secure connection') ?></span>
  </div>
  <div class="ord"><span><?= $t('Trgovac', 'Merchant') ?>: Vila Salute, Niš</span><b><?= e($iznos) ?></b><span><?= $t('Narudžbina', 'Order') ?>: <?= e($oid) ?></span></div>
  <ol class="steps" aria-label="<?= $t('Koraci plaćanja', 'Payment steps') ?>">
    <li class="on" data-st="1"><?= $t('Kartica', 'Card') ?></li><li data-st="2">3-D Secure</li><li data-st="3"><?= $t('Rezultat', 'Result') ?></li>
  </ol>

  <section id="k1" aria-labelledby="h1a">
    <h1 id="h1a"><?= $t('Podaci o kartici', 'Card details') ?></h1>
    <div class="card" aria-hidden="true"><span class="chip"></span><span class="num">4111 1111 1111 1111</span><span class="meta"><span>MARKO MARKOVIĆ</span><span>12/29</span></span></div>
    <label for="d-num"><?= $t('Broj kartice', 'Card number') ?></label><input class="in" id="d-num" value="4111 1111 1111 1111" readonly autocomplete="off">
    <div class="row">
      <div><label for="d-exp"><?= $t('Važi do', 'Expiry') ?></label><input class="in" id="d-exp" value="12/29" readonly autocomplete="off"></div>
      <div><label for="d-cvv">CVV</label><input class="in" id="d-cvv" value="•••" readonly autocomplete="off"></div>
    </div>
    <label for="d-name"><?= $t('Ime na kartici', 'Name on card') ?></label><input class="in" id="d-name" value="MARKO MARKOVIĆ" readonly autocomplete="off">
    <button class="btn" type="button" data-go="2"><?= $t('Plati', 'Pay') ?> <?= e($iznos) ?></button>
    <p class="note"><?= $t('Na pravoj stranici banke gost ovde upisuje svoju karticu. Sajt Vile Salute nikada ne vidi broj kartice.', 'On the real bank page the guest enters their card here. The Vila Salute website never sees the card number.') ?></p>
  </section>

  <section id="k2" hidden aria-labelledby="h1b">
    <h1 id="h1b" tabindex="-1"><?= $t('Potvrda plaćanja (3-D Secure)', 'Payment confirmation (3-D Secure)') ?></h1>
    <div class="sec3"><i><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 18h2"/></svg></i>
      <span><?= $t('Banka je poslala kod na telefon vlasnika kartice', 'The bank sent a code to the cardholder’s phone') ?> (+381 •• ••• ••45).</span></div>
    <label for="d-code"><?= $t('Kod iz SMS poruke', 'Code from the text message') ?></label><input class="in" id="d-code" value="482 913" readonly autocomplete="off">
    <button class="btn" type="button" data-go="3"><?= $t('Potvrdi', 'Confirm') ?></button>
    <button class="lnk" type="button" data-fail><?= $t('Simuliraj odbijeno plaćanje', 'Simulate a declined payment') ?></button>
  </section>

  <section id="k3" hidden aria-live="polite">
    <div class="wait"><div class="spin" aria-hidden="true"></div><p><strong><?= $t('Obrada plaćanja…', 'Processing payment…') ?></strong></p><p class="note"><?= $t('Ne zatvarajte stranicu. Vraćamo vas na sajt Vile Salute.', 'Please don’t close this page. Taking you back to Vila Salute.') ?></p></div>
  </section>
</main>
<footer><?= $t('Prava stranica banke izgleda drugačije, zavisno od banke (NestPay / Monri).', 'The real bank page looks different depending on the bank (NestPay / Monri).') ?></footer>
<?= $forma('ok', 'f-ok') ?><?= $forma('fail', 'f-fail') ?>
<script>
(function () {
  function korak(n) {
    [1, 2, 3].forEach(function (i) { document.getElementById('k' + i).hidden = i !== n; });
    document.querySelectorAll('.steps li').forEach(function (li) { var s = +li.dataset.st; li.className = s === n ? 'on' : (s < n ? 'done' : ''); if (s === n) li.setAttribute('aria-current', 'step'); else li.removeAttribute('aria-current'); });
    var h = document.querySelector('#k' + n + ' h1'); if (h) h.focus();
  }
  function kraj(id) { korak(3); setTimeout(function () { document.getElementById(id).submit(); }, 1400); }
  document.querySelector('[data-go="2"]').addEventListener('click', function () { korak(2); });
  document.querySelector('[data-go="3"]').addEventListener('click', function () { kraj('f-ok'); });
  document.querySelector('[data-fail]').addEventListener('click', function () { kraj('f-fail'); });
})();
</script>
</body></html>
