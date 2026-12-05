<?php
/* POST /api/rezervacija.php – prima formu sa rezervacija.html.
   Cena se računa ovde (config), termin se proverava i zaključava 15 min dok traje plaćanje. */
declare(strict_types=1);
require __DIR__ . '/lib/dostupnost.php';
require __DIR__ . '/lib/placanje.php';
require __DIR__ . '/lib/mejl.php';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') greska('Samo POST.', 405);
$jezik = ($_POST['jezik'] ?? 'sr') === 'sr' ? 'sr' : 'en';   // de/bg/mk/ro → poruke i mejlovi na engleskom
$t = fn(string $sr, string $en) => $jezik === 'en' ? $en : $sr;

// honeypot: botovima tiho „uspeh“, ništa se ne upisuje
if (trim((string)($_POST['website'] ?? '')) !== '') json_out(['ok' => true, 'ref' => 'VS-' . strtoupper(bin2hex(random_bytes(3)))]);
if (!csrf_ok($_POST['csrf'] ?? null)) greska($t('Sesija je istekla. Osvežite stranicu i pokušajte ponovo.', 'Your session has expired. Please reload the page and try again.'), 403);
if (!limit('rezervacija', 6, 600)) greska($t('Previše pokušaja. Pokušajte ponovo za nekoliko minuta ili nas pozovite.', 'Too many attempts. Please try again in a few minutes or call us.'), 429);

/* ── validacija ── */
$s = (string)($_POST['soba'] ?? '');
$soba = soba($s);
$od = datum($_POST['od'] ?? null);
$do = datum($_POST['do'] ?? null);
$polje = fn(string $k, int $max) => trim(mb_substr(preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', (string)($_POST[$k] ?? '')), 0, $max));
$ime = $polje('ime', 80); $prezime = $polje('prezime', 80); $email = $polje('email', 160);
$tel = $polje('telefon', 30); $napomena = $polje('napomena', 1000);
$gosti = (int)($_POST['gosti'] ?? 0);
$nacin = ($_POST['nacin'] ?? '') === 'upit' ? 'upit' : 'placanje';

if (!$soba) greska($t('Izaberite sobu.', 'Please choose a room.'));
if (!$od || !$do || $od < danas() || $do <= $od) greska($t('Izaberite ispravne datume dolaska i odlaska.', 'Please choose valid arrival and departure dates.'));
$noci = (int)$od->diff($do)->days;
if ($noci > (int)cfg('max_nocenja') || $od > danas()->modify('+366 days')) greska($t('Za duže boravke pišite nam direktno.', 'For longer stays please contact us directly.'));
if ($ime === '' || $prezime === '') greska($t('Unesite ime i prezime.', 'Please enter your first and last name.'));
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) greska($t('Unesite ispravan email.', 'Please enter a valid email address.'));
if (!preg_match('/^\+?[0-9 ()\/.-]{6,25}$/', $tel)) greska($t('Unesite ispravan broj telefona.', 'Please enter a valid phone number.'));
if ($gosti < 1 || $gosti > (int)$soba['max_osoba']) greska($t('Broj osoba nije dozvoljen za ovu sobu.', 'This number of guests is not allowed for this room.'));
if (($_POST['uslovi'] ?? '') !== 'on') greska($t('Potvrdite da ste pročitali uslove.', 'Please confirm that you have read the terms.'));

try {
    $obr = obracun($s, $od, $do);
    $gw = $nacin === 'placanje' ? gateway() : null;
} catch (Throwable $e) {
    zabelezi('Rezervacija: ' . $e->getMessage());
    greska($t('Plaćanje karticom trenutno nije dostupno. Pošaljite upit bez plaćanja ili nas pozovite.', 'Card payment is not available right now. Please send an enquiry without payment or call us.'), 503);
}

/* ── upis: provera dostupnosti i zaključavanje u jednoj transakciji ── */
$db = db();
$db->exec('BEGIN IMMEDIATE');
try {
    if (!period_slobodan($s, $od, $do)) {
        $db->exec('ROLLBACK');
        greska($t('Nažalost, ovi datumi su u međuvremenu zauzeti. Izaberite druge datume.', 'Sorry, these dates have just been booked. Please choose other dates.'), 409);
    }
    $ref = 'VS-' . strtoupper(substr(base_convert(bin2hex(random_bytes(5)), 16, 36), 0, 7));
    $oid = 'VS' . date('ymd') . strtoupper(bin2hex(random_bytes(4)));
    $r = [
        'ref' => $ref, 'oid' => $oid, 'soba' => $s, 'od' => $od->format('Y-m-d'), 'do' => $do->format('Y-m-d'),
        'nocenja' => $noci, 'gosti' => $gosti, 'ime' => $ime, 'prezime' => $prezime, 'email' => $email, 'telefon' => $tel,
        'napomena' => $napomena, 'nacin' => $nacin, 'ukupno' => $obr['ukupno'], 'avans' => $nacin === 'placanje' ? $obr['avans'] : 0,
        'valuta' => $obr['valuta'], 'status' => $nacin === 'placanje' ? 'ceka_placanje' : 'upit', 'gateway' => $gw?->ime(),
        'jezik' => $jezik, 'zakljucano_do' => $nacin === 'placanje' ? time() + 60 * (int)cfg('zakljucavanje_minuta') : null,
    ];
    $kol = array_keys($r);
    $db->prepare('INSERT INTO rezervacije (' . implode(',', $kol) . ') VALUES (' . implode(',', array_fill(0, count($kol), '?')) . ')')
       ->execute(array_values($r));
    $db->exec('COMMIT');
} catch (Throwable $e) {
    if ($db->inTransaction()) $db->exec('ROLLBACK');
    zabelezi('Rezervacija upis: ' . $e->getMessage());
    greska($t('Greška pri čuvanju. Pozovite nas na +381 65 940 0200.', 'Could not save your booking. Please call +381 65 940 0200.'), 500);
}

if ($nacin === 'upit') {
    mejl_gostu($r);
    mejl_vlasniku($r);
    json_out(['ok' => true, 'ref' => $ref]);
}

sesija();
$_SESSION['oid'] = $oid;
try {
    json_out(['ok' => true, 'ref' => $ref, 'redirect' => $gw->kreirajPlacanje($r)]);
} catch (Throwable $e) {
    $db->prepare("UPDATE rezervacije SET status='neuspesno', razlog=?, zakljucano_do=NULL WHERE oid=?")->execute(['Gateway: ' . $e->getMessage(), $oid]);
    zabelezi('Gateway: ' . $e->getMessage());
    greska($t('Plaćanje karticom trenutno nije dostupno. Pošaljite upit bez plaćanja ili nas pozovite.', 'Card payment is not available right now. Please send an enquiry without payment or call us.'), 503);
}
