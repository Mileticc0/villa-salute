<?php
/* Dostupnost: iCal sa Booking-a/Airbnb-a (keš 15 min) + ručne blokade + rezervacije sa sajta.
   Noć = datum dolaska; odlazak se ne računa. Rezultat: [datum => broj slobodnih jedinica]. */
declare(strict_types=1);
require_once __DIR__ . '/boot.php';

/** Preuzima i kešira jedan .ics; vraća listu [od, do) kao 'Y-m-d' parove. */
function ical_dogadjaji(string $url): array
{
    $kes = VS_DATA . '/ical-' . sha1($url) . '.json';
    $ttl = 60 * (int)(cfg('ical_kes_minuta') ?: 15);
    if (is_file($kes) && filemtime($kes) > time() - $ttl) {
        return json_decode((string)file_get_contents($kes), true) ?: [];
    }
    $ctx = stream_context_create(['http' => ['timeout' => 8, 'user_agent' => 'VilaSalute-Kalendar/1.0', 'follow_location' => 1],
                                  'ssl' => ['verify_peer' => true, 'verify_peer_name' => true]]);
    $txt = @file_get_contents($url, false, $ctx);
    if ($txt === false || stripos($txt, 'BEGIN:VCALENDAR') === false) {
        zabelezi('iCal greška: ' . preg_replace('/[?#].*/', '', $url));
        // ne može da se preuzme: vrati stari keš ako postoji (bolje staro nego ništa)
        return is_file($kes) ? (json_decode((string)file_get_contents($kes), true) ?: []) : [];
    }
    $out = ical_parsiraj($txt);
    file_put_contents($kes, json_encode($out), LOCK_EX);
    return $out;
}

function ical_parsiraj(string $txt): array
{
    $txt = preg_replace("/\r?\n[ \t]/", '', str_replace("\r\n", "\n", $txt));   // spajanje prelomljenih redova (RFC 5545 §3.1)
    $out = [];
    foreach (explode('BEGIN:VEVENT', $txt) as $k => $ev) {
        if ($k === 0) continue;
        $ev = explode('END:VEVENT', $ev)[0];
        if (preg_match('/^STATUS:CANCELLED/mi', $ev)) continue;
        if (!preg_match('/^DTSTART[^:\n]*:(\d{8})/mi', $ev, $a)) continue;
        $od = DateTimeImmutable::createFromFormat('!Ymd', $a[1]);
        $do = preg_match('/^DTEND[^:\n]*:(\d{8})/mi', $ev, $b) ? DateTimeImmutable::createFromFormat('!Ymd', $b[1]) : $od->modify('+1 day');
        if ($od && $do && $do > $od) $out[] = [$od->format('Y-m-d'), $do->format('Y-m-d')];
    }
    return $out;
}

function demo_rezim(): bool
{
    foreach ((array)cfg('ical') as $lista) if (array_filter((array)$lista)) return false;
    return true;
}

/** Broj slobodnih jedinica po noći za sobu u periodu [od, do). */
function slobodno(string $soba, DateTimeImmutable $od, DateTimeImmutable $do, ?int $bez_rezervacije = null): array
{
    $s = soba($soba);
    if (!$s) return [];
    $zauzeto = [];
    $dodaj = function (string $a, string $b, int $n = 1) use (&$zauzeto, $od, $do) {
        $x = max($a, $od->format('Y-m-d'));
        $kraj = min($b, $do->format('Y-m-d'));
        for ($d = new DateTimeImmutable($x); $d->format('Y-m-d') < $kraj; $d = $d->modify('+1 day')) {
            $k = $d->format('Y-m-d');
            $zauzeto[$k] = ($zauzeto[$k] ?? 0) + $n;
        }
    };
    // 1) iCal – svaki link je jedna jedinica
    foreach ((array)(cfg('ical')[$soba] ?? []) as $url) {
        if (!$url) continue;
        foreach (ical_dogadjaji($url) as [$a, $b]) $dodaj($a, $b);
    }
    // 2) ručne blokade
    $q = db()->prepare('SELECT od, do, jedinica FROM blokade WHERE soba = ? AND od < ? AND do > ?');
    $q->execute([$soba, $do->format('Y-m-d'), $od->format('Y-m-d')]);
    foreach ($q as $r) $dodaj($r['od'], $r['do'], max(1, (int)$r['jedinica']));
    // 3) rezervacije sa sajta: plaćene/potvrđene + one koje su upravo u plaćanju (zaključano 15 min)
    $q = db()->prepare("SELECT od, do FROM rezervacije WHERE soba = ? AND od < ? AND do > ? AND id IS NOT ?
        AND (status IN ('placeno','potvrdjena') OR (status = 'ceka_placanje' AND zakljucano_do > ?))");
    $q->execute([$soba, $do->format('Y-m-d'), $od->format('Y-m-d'), $bez_rezervacije, time()]);
    foreach ($q as $r) $dodaj($r['od'], $r['do']);

    $out = [];
    for ($d = $od; $d < $do; $d = $d->modify('+1 day')) {
        $k = $d->format('Y-m-d');
        $out[$k] = max(0, (int)$s['jedinice'] - ($zauzeto[$k] ?? 0));
    }
    return $out;
}

/** DEMO podaci (dok iCal linkovi nisu uneti) – isti obrazac kao u assets/js/kalendar.js. */
function demo_slobodno(string $soba, DateTimeImmutable $od, DateTimeImmutable $do): array
{
    $n = (int)soba($soba)['jedinice'];
    $out = [];
    for ($d = $od; $d < $do; $d = $d->modify('+1 day')) {
        $h = fmod(((int)$d->format('Y') * 372 + ((int)$d->format('n') - 1) * 31 + (int)$d->format('j')) * 2654435761 + strlen($soba) * 97, 1000) / 10;
        $out[$d->format('Y-m-d')] = $h < 24 ? 0 : (($h < 30 && $n > 1) ? $n - 1 : $n);
    }
    // i u demo režimu poštuj blokade i rezervacije sa sajta
    $pravo = slobodno($soba, $od, $do);
    foreach ($out as $k => $v) $out[$k] = min($v, $pravo[$k] ?? $v);
    return $out;
}

function slobodno_sve(string $soba, DateTimeImmutable $od, DateTimeImmutable $do, ?int $bez = null): array
{
    return demo_rezim() ? demo_slobodno($soba, $od, $do) : slobodno($soba, $od, $do, $bez);
}

function period_slobodan(string $soba, DateTimeImmutable $od, DateTimeImmutable $do, ?int $bez = null): bool
{
    foreach (slobodno_sve($soba, $od, $do, $bez) as $n) if ($n < 1) return false;
    return true;
}
