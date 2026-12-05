<?php
/* Izvoz našeg kalendara za Booking/Airbnb: /api/ics.php?soba=lux&k=ICS_KLJUC
   Sadrži samo rezervacije sa sajta (plaćene/potvrđene) i ručne blokade – NE i ono što je stiglo sa Booking-a
   (da se zauzeća ne vrte u krug). */
declare(strict_types=1);
require __DIR__ . '/lib/boot.php';

$k = (string)cfg('ics_kljuc');
if (strlen($k) < 16 || !hash_equals($k, (string)($_GET['k'] ?? ''))) { http_response_code(403); exit('Zabranjeno'); }
$soba = (string)($_GET['soba'] ?? '');
if (!soba($soba)) { http_response_code(404); exit('Nepoznata soba'); }

$red = fn(string $s) => $s . "\r\n";
$esc = fn(string $s) => addcslashes($s, ",;\\");
$host = parse_url(sajt_url(), PHP_URL_HOST) ?: 'vilasalute.com';
$stamp = gmdate('Ymd\THis\Z');
$out = $red('BEGIN:VCALENDAR') . $red('VERSION:2.0') . $red('PRODID:-//Vila Salute//Kalendar//SR') . $red('CALSCALE:GREGORIAN') . $red('METHOD:PUBLISH');
$ev = function (string $uid, string $od, string $do, string $naziv) use ($red, $esc, $host, $stamp) {
    return $red('BEGIN:VEVENT') . $red("UID:$uid@$host") . $red("DTSTAMP:$stamp")
        . $red('DTSTART;VALUE=DATE:' . str_replace('-', '', $od)) . $red('DTEND;VALUE=DATE:' . str_replace('-', '', $do))
        . $red('SUMMARY:' . $esc($naziv)) . $red('END:VEVENT');
};
$q = db()->prepare("SELECT ref, od, do FROM rezervacije WHERE soba = ? AND status IN ('placeno','potvrdjena') AND do >= date('now')");
$q->execute([$soba]);
foreach ($q as $r) $out .= $ev('rez-' . $r['ref'], $r['od'], $r['do'], 'Vila Salute – rezervacija ' . $r['ref']);
$q = db()->prepare("SELECT id, od, do, jedinica FROM blokade WHERE soba = ? AND do >= date('now')");
$q->execute([$soba]);
foreach ($q as $r) for ($j = 1; $j <= max(1, (int)$r['jedinica']); $j++) $out .= $ev("blok-{$r['id']}-$j", $r['od'], $r['do'], 'Vila Salute – blokirano');
$out .= $red('END:VCALENDAR');

header('Content-Type: text/calendar; charset=utf-8');
header('Content-Disposition: inline; filename="vila-salute-' . $soba . '.ics"');
header('Cache-Control: no-cache');
echo $out;
