<?php
/* Vila Salute – mali admin: rezervacije, status plaćanja, ručne blokade, linkovi za .ics izvoz. */
declare(strict_types=1);
require __DIR__ . '/../api/lib/dostupnost.php';
require __DIR__ . '/../api/lib/mejl.php';

header('X-Robots-Tag: noindex, nofollow');
header('X-Frame-Options: DENY');
header("Content-Security-Policy: default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; form-action 'self'; frame-ancestors 'none'");
header('Cache-Control: no-store');
sesija();

$poruka = '';
$greska = '';
$akcija = $_POST['akcija'] ?? '';

/* ── prijava / odjava ── */
if ($akcija === 'prijava') {
    if (!csrf_ok($_POST['csrf'] ?? null)) $greska = 'Sesija je istekla, pokušajte ponovo.';
    elseif (!limit('login', 5, 900)) $greska = 'Previše pokušaja. Sačekajte 15 minuta.';
    else {
        $hash = (string)cfg('admin_lozinka_hash');
        $ok = $hash !== '' && hash_equals((string)cfg('admin_korisnik'), (string)($_POST['korisnik'] ?? ''))
            && password_verify((string)($_POST['lozinka'] ?? ''), $hash);
        if ($ok) {
            session_regenerate_id(true);
            $_SESSION['admin'] = time();
            $_SESSION['csrf'] = bin2hex(random_bytes(32));
            limit_ponisti('login');
            header('Location: ./', true, 303);
            exit;
        }
        $greska = $hash === '' ? 'Lozinka nije podešena u config.php (admin_lozinka_hash).' : 'Pogrešno korisničko ime ili lozinka.';
        usleep(400000);
    }
}
if ($akcija === 'odjava' && csrf_ok($_POST['csrf'] ?? null)) {
    $_SESSION = [];
    session_destroy();
    header('Location: ./', true, 303);
    exit;
}
$ulogovan = !empty($_SESSION['admin']) && $_SESSION['admin'] > time() - 7200;
if ($ulogovan) $_SESSION['admin'] = time();

/* ── radnje (samo ulogovan + CSRF) ── */
if ($ulogovan && $akcija && $akcija !== 'prijava') {
    if (!csrf_ok($_POST['csrf'] ?? null)) $greska = 'Sesija je istekla, pokušajte ponovo.';
    else {
        $db = db();
        switch ($akcija) {
            case 'potvrdi':
                $q = $db->prepare("SELECT * FROM rezervacije WHERE id=? AND status='upit'");
                $q->execute([(int)$_POST['id']]);
                $u = $q->fetch();
                if (!$u) break;
                if (!period_slobodan($u['soba'], new DateTimeImmutable($u['od']), new DateTimeImmutable($u['do']), (int)$u['id'])) {
                    $greska = "Upit {$u['ref']} ne može da se potvrdi: termin više nije slobodan (druga rezervacija, blokada ili Booking).";
                    break;
                }
                $db->prepare("UPDATE rezervacije SET status='potvrdjena' WHERE id=? AND status='upit'")->execute([(int)$u['id']]);
                $poruka = "Upit {$u['ref']} je potvrđen – termin je sada zauzet na sajtu. Javite se gostu.";
                break;
            case 'otkazi':
                $db->prepare("UPDATE rezervacije SET status='otkazana', zakljucano_do=NULL WHERE id=?")->execute([(int)$_POST['id']]);
                $poruka = 'Rezervacija je otkazana. Ako je plaćen avans, povraćaj se radi u panelu banke.';
                break;
            case 'blokiraj':
                $s = (string)($_POST['soba'] ?? '');
                $od = datum($_POST['od'] ?? null);
                $do = datum($_POST['do'] ?? null);
                $n = max(1, min((int)($_POST['jedinica'] ?? 1), (int)(soba($s)['jedinice'] ?? 1)));
                if (!soba($s) || !$od || !$do || $do <= $od) { $greska = 'Proverite sobu i datume (odlazak mora biti posle dolaska).'; break; }
                $db->prepare('INSERT INTO blokade (soba, od, do, jedinica, napomena) VALUES (?,?,?,?,?)')
                   ->execute([$s, $od->format('Y-m-d'), $do->format('Y-m-d'), $n, mb_substr(trim((string)($_POST['napomena'] ?? '')), 0, 200)]);
                $poruka = 'Datumi su blokirani.';
                break;
            case 'odblokiraj':
                $db->prepare('DELETE FROM blokade WHERE id=?')->execute([(int)$_POST['id']]);
                $poruka = 'Blokada je obrisana.';
                break;
        }
    }
}

$csrf = csrf_token();
$skriveno = '<input type="hidden" name="csrf" value="' . e($csrf) . '">';
$STATUS = ['upit' => 'Upit', 'ceka_placanje' => 'Čeka plaćanje', 'placeno' => 'Plaćen avans', 'neuspesno' => 'Plaćanje neuspešno',
           'potvrdjena' => 'Potvrđena', 'otkazana' => 'Otkazana'];
?><!DOCTYPE html>
<html lang="sr-Latn"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Admin – Vila Salute</title>
<link rel="icon" href="/assets/favicon.svg">
<style>
:root{--bg:#F3EEE6;--card:#FAF7F2;--ink:#1C1713;--muted:#5E544A;--line:#D8CDBD;--accent:#B0502A}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}
.wrap{max-width:1200px;margin:0 auto;padding:24px 16px 80px}h1{font:400 2rem Georgia,serif;margin:0}h2{font:400 1.5rem Georgia,serif;margin:40px 0 12px}
header{display:flex;flex-wrap:wrap;gap:12px;justify-content:space-between;align-items:center;margin-bottom:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px}
table{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden}
th,td{padding:10px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}th{font-weight:600;color:var(--muted);font-size:.8125rem}
.tw{overflow-x:auto}
input,select,button{font:inherit;min-height:42px;padding:8px 12px;border:1px solid #BFB2A1;border-radius:8px;background:#fff;color:var(--ink)}
button{background:var(--accent);color:#fff;border:0;cursor:pointer}button.sec{background:#fff;color:var(--ink);border:1px solid #BFB2A1}
form.inl{display:inline}.row{display:flex;flex-wrap:wrap;gap:10px;align-items:end}.row label{display:grid;gap:4px;font-size:.8125rem;color:var(--muted)}
.b{display:inline-block;padding:2px 8px;border-radius:999px;font-size:.8125rem;background:#eee}
.s-placeno,.s-potvrdjena{background:#E3EEE3;color:#1F4A2A}.s-upit{background:#F7E3C9;color:#5A2E12}.s-neuspesno,.s-otkazana{background:#F6E0DA;color:#6E2214}
.msg{padding:12px 16px;border-radius:10px;margin:12px 0}.ok{background:#E3EEE3}.bad{background:#F6E0DA}.warn{background:#F7E3C9}
.muted{color:var(--muted)}code{background:#fff;border:1px solid var(--line);padding:2px 6px;border-radius:6px;word-break:break-all}
.login{max-width:380px;margin:12vh auto}.login form{display:grid;gap:12px}
</style></head><body><div class="wrap">
<?php if (!$ulogovan): ?>
  <div class="login card">
    <h1>Vila Salute</h1><p class="muted">Administracija</p>
    <?php if ($greska): ?><p class="msg bad"><?= e($greska) ?></p><?php endif; ?>
    <form method="post"><?= $skriveno ?><input type="hidden" name="akcija" value="prijava">
      <label>Korisničko ime<br><input name="korisnik" autocomplete="username" required style="width:100%"></label>
      <label>Lozinka<br><input name="lozinka" type="password" autocomplete="current-password" required style="width:100%"></label>
      <button>Prijava</button>
    </form>
  </div>
<?php else:
    $db = db();
    $filter = (string)($_GET['status'] ?? '');
    $sql = 'SELECT * FROM rezervacije' . (isset($STATUS[$filter]) ? ' WHERE status = :s' : " WHERE do >= date('now','-30 days')") . ' ORDER BY od ASC, id DESC LIMIT 300';
    $q = $db->prepare($sql);
    $q->execute(isset($STATUS[$filter]) ? [':s' => $filter] : []);
    $rez = $q->fetchAll();
    $blok = $db->query("SELECT * FROM blokade WHERE do >= date('now') ORDER BY od")->fetchAll();
    $poruke = $db->query("SELECT * FROM poruke ORDER BY id DESC LIMIT 50")->fetchAll();
?>
  <header><h1>Rezervacije</h1>
    <form method="post" class="inl"><?= $skriveno ?><input type="hidden" name="akcija" value="odjava"><button class="sec">Odjava</button></form></header>
  <?php if (cfg('_demo_config')): ?><p class="msg warn">Radi se sa config.example.php – napravite api/config.php.</p><?php endif; ?>
  <?php if (demo_rezim()): ?><p class="msg warn">Kalendar je u DEMO režimu: iCal linkovi sa Booking-a nisu uneti u config.php.</p><?php endif; ?>
  <?php if (cfg('gateway') === 'test'): ?><p class="msg warn">Plaćanje je u TEST režimu – ništa se stvarno ne naplaćuje.</p><?php endif; ?>
  <?php if ($poruka): ?><p class="msg ok"><?= e($poruka) ?></p><?php endif; ?>
  <?php if ($greska): ?><p class="msg bad"><?= e($greska) ?></p><?php endif; ?>

  <form class="row" method="get" style="margin:16px 0">
    <label>Prikaz<select name="status"><option value="">Aktuelne (od pre 30 dana)</option>
      <?php foreach ($STATUS as $k => $v): ?><option value="<?= $k ?>"<?= $filter === $k ? ' selected' : '' ?>><?= $v ?></option><?php endforeach; ?></select></label>
    <button class="sec">Prikaži</button>
  </form>
  <div class="tw"><table>
    <thead><tr><th>Broj</th><th>Soba</th><th>Dolazak – odlazak</th><th>Gost</th><th>Iznos</th><th>Status</th><th></th></tr></thead>
    <tbody>
    <?php if (!$rez): ?><tr><td colspan="7" class="muted">Nema rezervacija.</td></tr><?php endif; ?>
    <?php foreach ($rez as $r): ?>
      <tr>
        <td><b><?= e($r['ref']) ?></b><br><span class="muted"><?= e($r['oid']) ?></span></td>
        <td><?= e(ime_sobe($r['soba'], 'sr')) ?></td>
        <td><?= e(dmy($r['od'])) ?> – <?= e(dmy($r['do'])) ?><br><span class="muted"><?= (int)$r['nocenja'] ?> noći · <?= (int)$r['gosti'] ?> os.</span></td>
        <td><?= e($r['ime'] . ' ' . $r['prezime']) ?><br><a href="mailto:<?= e($r['email']) ?>"><?= e($r['email']) ?></a><br><a href="tel:<?= e(preg_replace('/[^0-9+]/', '', $r['telefon'])) ?>"><?= e($r['telefon']) ?></a>
          <?php if ($r['napomena']): ?><br><span class="muted"><?= nl2br(e($r['napomena'])) ?></span><?php endif; ?></td>
        <td><?= e(novac((float)$r['ukupno'], $r['valuta'])) ?><?php if ((float)$r['avans'] > 0): ?><br><span class="muted">avans <?= e(novac((float)$r['avans'], $r['valuta'])) ?></span><?php endif; ?></td>
        <td><span class="b s-<?= e($r['status']) ?>"><?= e($STATUS[$r['status']] ?? $r['status']) ?></span>
          <?php if ($r['auth_code']): ?><br><span class="muted">auth <?= e($r['auth_code']) ?></span><?php endif; ?>
          <?php if ($r['razlog']): ?><br><span class="muted"><?= e($r['razlog']) ?></span><?php endif; ?>
          <br><span class="muted"><?= e($r['gateway'] ?: $r['nacin']) ?> · <?= e(date('d.m.Y. H:i', strtotime($r['kreirano'] . ' UTC'))) ?></span></td>
        <td>
          <?php if ($r['status'] === 'upit'): ?><form method="post" class="inl"><?= $skriveno ?><input type="hidden" name="akcija" value="potvrdi"><input type="hidden" name="id" value="<?= (int)$r['id'] ?>"><button>Potvrdi</button></form><?php endif; ?>
          <?php if (!in_array($r['status'], ['otkazana', 'neuspesno'], true)): ?><form method="post" class="inl" data-potvrda="Otkazati rezervaciju <?= e($r['ref']) ?>?"><?= $skriveno ?><input type="hidden" name="akcija" value="otkazi"><input type="hidden" name="id" value="<?= (int)$r['id'] ?>"><button class="sec">Otkaži</button></form><?php endif; ?>
        </td>
      </tr>
    <?php endforeach; ?>
    </tbody></table></div>

  <h2>Poruke sa kontakt forme</h2>
  <?php if (!$poruke): ?><p class="muted">Još nema poruka.</p><?php else: ?>
  <div class="tw"><table><thead><tr><th>Stiglo</th><th>Od</th><th>Poruka</th><th>Mejl</th></tr></thead><tbody>
    <?php foreach ($poruke as $m): ?><tr><td><?= e((new DateTimeImmutable($m['kreirano'], new DateTimeZone('UTC')))->setTimezone(new DateTimeZone('Europe/Belgrade'))->format('d.m.Y. H:i')) ?></td>
      <td><b><?= e($m['ime']) ?></b><br><a href="mailto:<?= e($m['email']) ?>"><?= e($m['email']) ?></a><?php if ($m['telefon']): ?><br><a href="tel:<?= e(preg_replace('/[^0-9+]/', '', $m['telefon'])) ?>"><?= e($m['telefon']) ?></a><?php endif; ?></td>
      <td style="white-space:pre-line;min-width:240px"><?= e($m['poruka']) ?></td><td><?= $m['mejl_poslat'] ? 'poslat' : '<span class="muted">nije poslat</span>' ?></td></tr><?php endforeach; ?>
  </tbody></table></div><?php endif; ?>

  <h2>Ručno blokiranje datuma</h2>
  <form method="post" class="card row"><?= $skriveno ?><input type="hidden" name="akcija" value="blokiraj">
    <label>Soba<select name="soba"><?php foreach (cfg('sobe') as $k => $s): ?><option value="<?= e($k) ?>"><?= e(ime_sobe($k, 'sr')) ?> (<?= (int)$s['jedinice'] ?>)</option><?php endforeach; ?></select></label>
    <label>Od (prva noć)<input type="date" name="od" required></label>
    <label>Do (dan odlaska)<input type="date" name="do" required></label>
    <label>Broj jedinica<input type="number" name="jedinica" value="1" min="1" max="5" style="width:90px"></label>
    <label>Napomena<input name="napomena" maxlength="200" placeholder="npr. renoviranje"></label>
    <button>Blokiraj</button>
  </form>
  <?php if ($blok): ?><div class="tw" style="margin-top:12px"><table><thead><tr><th>Soba</th><th>Period</th><th>Jedinica</th><th>Napomena</th><th></th></tr></thead><tbody>
    <?php foreach ($blok as $b): ?><tr><td><?= e(ime_sobe($b['soba'], 'sr')) ?></td><td><?= e(dmy($b['od'])) ?> – <?= e(dmy($b['do'])) ?></td><td><?= (int)$b['jedinica'] ?></td><td><?= e($b['napomena']) ?></td>
      <td><form method="post" class="inl"><?= $skriveno ?><input type="hidden" name="akcija" value="odblokiraj"><input type="hidden" name="id" value="<?= (int)$b['id'] ?>"><button class="sec">Obriši</button></form></td></tr><?php endforeach; ?>
  </tbody></table></div><?php endif; ?>

  <h2>Izvoz kalendara (.ics) za Booking i Airbnb</h2>
  <div class="card">
  <?php if (strlen((string)cfg('ics_kljuc')) < 16): ?><p class="msg warn">Upišite 'ics_kljuc' u config.php (najmanje 16 nasumičnih znakova) da bi linkovi radili.</p>
  <?php else: foreach (array_keys(cfg('sobe')) as $k): ?>
    <p><b><?= e(ime_sobe($k, 'sr')) ?></b><br><code><?= e(sajt_url() . '/api/ics.php?soba=' . $k . '&k=' . cfg('ics_kljuc')) ?></code></p>
  <?php endforeach; endif; ?>
  <p class="muted">Ovaj link se unosi u Booking extranet kao „uvoz kalendara“. Uputstvo: README-KALENDAR.md.</p>
  </div>
<?php endif; ?>
</div><script src="admin.js"></script></body></html>
