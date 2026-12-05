<?php
/* POST /api/kontakt.php – poruka sa kontakt forme. Čuva se u bazi (vidi se u /admin/) i šalje mejlom vlasniku.
   Bez spoljnog servisa: CSRF, honeypot, ograničenje pokušaja, provera polja. */
declare(strict_types=1);
require __DIR__ . '/lib/boot.php';
require __DIR__ . '/lib/mejl.php';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') greska('Samo POST.', 405);
$en = ($_POST['jezik'] ?? 'sr') !== 'sr';
$t = fn(string $sr, string $e) => $en ? $e : $sr;

if (trim((string)($_POST['website'] ?? '')) !== '') json_out(['ok' => true]);   // bot: tiho „uspeh“
if (!csrf_ok($_POST['csrf'] ?? null)) greska($t('Sesija je istekla. Osvežite stranicu i pokušajte ponovo.', 'Your session has expired. Please reload the page and try again.'), 403);
if (!limit('kontakt', 5, 600)) greska($t('Previše poruka za kratko vreme. Pokušajte ponovo za nekoliko minuta ili nas pozovite.', 'Too many messages in a short time. Please try again in a few minutes or call us.'), 429);

$polje = fn(string $k, int $max) => trim(mb_substr(preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', (string)($_POST[$k] ?? '')), 0, $max));
$ime = $polje('ime', 120); $email = $polje('email', 160); $tel = $polje('telefon', 30); $poruka = $polje('poruka', 3000);
if ($ime === '') greska($t('Unesite ime i prezime.', 'Please enter your name.'));
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) greska($t('Unesite ispravan email.', 'Please enter a valid email address.'));
if ($tel !== '' && !preg_match('/^\+?[0-9 ()\/.-]{6,25}$/', $tel)) greska($t('Unesite ispravan broj telefona.', 'Please enter a valid phone number.'));
if (mb_strlen($poruka) < 2) greska($t('Napišite poruku.', 'Please write a message.'));
if (($_POST['saglasnost'] ?? '') !== 'on') greska($t('Potvrdite saglasnost za obradu podataka.', 'Please confirm the consent.'));

$db = db();
$db->prepare('INSERT INTO poruke (ime, email, telefon, poruka, jezik) VALUES (?, ?, ?, ?, ?)')->execute([$ime, $email, $tel, $poruka, $en ? 'en' : 'sr']);
$id = (int)$db->lastInsertId();

$tekst = "Nova poruka sa sajta vilasalute.com\n\nIme: $ime\nEmail: $email\nTelefon: " . ($tel ?: '—') . "\nJezik: " . ($en ? 'engleski' : 'srpski') . "\n\n$poruka\n\n"
       . "Odgovorite direktno na ovaj mejl (stiže na adresu gosta). Poruka je sačuvana i u /admin/.";
if (posalji_mejl((string)cfg('email_vlasnik'), 'Poruka sa sajta: ' . $ime, $tekst, $email)) {
    $db->prepare('UPDATE poruke SET mejl_poslat = 1 WHERE id = ?')->execute([$id]);
}
json_out(['ok' => true]);
