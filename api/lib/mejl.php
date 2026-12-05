<?php
/* Slanje mejla: SMTP iz config-a (STARTTLS ili SSL, AUTH LOGIN) ili PHP mail() kad SMTP nije podešen. Samo običan tekst. */
declare(strict_types=1);
require_once __DIR__ . '/boot.php';

function posalji_mejl(string $za, string $naslov, string $tekst, ?string $odgovoriNa = null): bool
{
    $od = (string)cfg('email_od');
    $subj = '=?UTF-8?B?' . base64_encode($naslov) . '?=';
    $zaglavlja = [
        'From' => '=?UTF-8?B?' . base64_encode('Vila Salute') . "?= <$od>",
        'Reply-To' => $odgovoriNa ?: (string)cfg('email_vlasnik'),
        'MIME-Version' => '1.0',
        'Content-Type' => 'text/plain; charset=UTF-8',
        'Content-Transfer-Encoding' => 'base64',
    ];
    $telo = chunk_split(base64_encode($tekst));
    $smtp = (array)cfg('smtp');
    try {
        if (empty($smtp['host'])) {
            $h = '';
            foreach ($zaglavlja as $k => $v) $h .= "$k: $v\r\n";
            $ok = @mail($za, $subj, $telo, $h, '-f' . $od);
        } else {
            $ok = smtp_posalji($smtp, $od, $za, $subj, $zaglavlja, $telo);
        }
    } catch (Throwable $e) {
        $ok = false;
        zabelezi('Mejl greška: ' . $e->getMessage());
    }
    if (!$ok) zabelezi("Mejl nije poslat: $za / $naslov");
    return $ok;
}

function smtp_posalji(array $c, string $od, string $za, string $subj, array $zaglavlja, string $telo): bool
{
    $host = ($c['secure'] ?? '') === 'ssl' ? 'ssl://' . $c['host'] : $c['host'];
    $s = @stream_socket_client($host . ':' . (int)$c['port'], $en, $es, 15);
    if (!$s) throw new RuntimeException("SMTP veza: $es");
    stream_set_timeout($s, 15);
    $cita = function () use ($s) { $r = ''; while (($l = fgets($s, 515)) !== false) { $r .= $l; if (($l[3] ?? '') === ' ') break; } return $r; };
    $kaze = function (string $cmd, array $ocek) use ($s, $cita) {
        if ($cmd !== '') fwrite($s, $cmd . "\r\n");
        $r = $cita();
        if (!in_array(substr($r, 0, 3), $ocek, true)) throw new RuntimeException('SMTP: ' . trim($r));
        return $r;
    };
    $domen = parse_url(sajt_url(), PHP_URL_HOST) ?: 'localhost';
    $kaze('', ['220']);
    $kaze("EHLO $domen", ['250']);
    if (($c['secure'] ?? '') === 'tls') {
        $kaze('STARTTLS', ['220']);
        if (!stream_socket_enable_crypto($s, true, STREAM_CRYPTO_METHOD_TLSv1_2_CLIENT | STREAM_CRYPTO_METHOD_TLSv1_3_CLIENT)) throw new RuntimeException('SMTP: TLS nije uspeo');
        $kaze("EHLO $domen", ['250']);
    }
    if (!empty($c['user'])) {
        $kaze('AUTH LOGIN', ['334']);
        $kaze(base64_encode($c['user']), ['334']);
        $kaze(base64_encode($c['pass']), ['235']);
    }
    $kaze("MAIL FROM:<$od>", ['250']);
    $kaze("RCPT TO:<$za>", ['250', '251']);
    $kaze('DATA', ['354']);
    $h = 'Date: ' . date('r') . "\r\nTo: <$za>\r\nSubject: $subj\r\n";
    foreach ($zaglavlja as $k => $v) $h .= "$k: $v\r\n";
    $h .= 'Message-ID: <' . bin2hex(random_bytes(8)) . "@$domen>\r\n";
    $kaze($h . "\r\n" . $telo . "\r\n.", ['250']);
    fwrite($s, "QUIT\r\n");
    fclose($s);
    return true;
}

/* ── tekstovi mejlova ── */
function ime_sobe(string $soba, string $jezik): string
{
    static $j = [];
    $f = VS_ROOT . '/i18n/' . ($jezik === 'en' ? 'en' : 'sr') . '.json';
    $j[$jezik] ??= is_file($f) ? json_decode((string)file_get_contents($f), true) : [];
    return $j[$jezik]['rooms'][$soba]['name'] ?? $soba;
}
function dmy(string $d): string { return date('d.m.Y.', strtotime($d)); }

function mejl_gostu(array $r): void
{
    $en = $r['jezik'] === 'en';
    $soba = ime_sobe($r['soba'], $r['jezik']);
    $period = dmy($r['od']) . ' – ' . dmy($r['do']) . " ({$r['nocenja']})";
    if ($r['status'] === 'placeno') {
        $naslov = $en ? "Booking confirmed – Vila Salute ({$r['ref']})" : "Potvrda rezervacije – Vila Salute ({$r['ref']})";
        $tekst = $en
            ? "Dear {$r['ime']},\n\nthank you, your booking is confirmed.\n\nBooking reference: {$r['ref']}\nOrder number: {$r['oid']}\nRoom: $soba\nDates: $period\nGuests: {$r['gosti']}\nDeposit paid: " . novac((float)$r['avans'], $r['valuta']) . "\nTotal for the stay: " . novac((float)$r['ukupno'], $r['valuta']) . "\nAuthorisation code: {$r['auth_code']}\n\nThe rest is paid on arrival.\n"
            : "Poštovani/a {$r['ime']},\n\nhvala, vaša rezervacija je potvrđena.\n\nBroj rezervacije: {$r['ref']}\nBroj narudžbine: {$r['oid']}\nSoba: $soba\nDatumi: $period\nBroj osoba: {$r['gosti']}\nPlaćen avans: " . novac((float)$r['avans'], $r['valuta']) . "\nUkupno za boravak: " . novac((float)$r['ukupno'], $r['valuta']) . "\nAutorizacioni kod: {$r['auth_code']}\n\nOstatak se plaća po dolasku.\n";
    } else {
        $naslov = $en ? "We received your enquiry – Vila Salute ({$r['ref']})" : "Primili smo vaš upit – Vila Salute ({$r['ref']})";
        $tekst = $en
            ? "Dear {$r['ime']},\n\nthank you for your enquiry. We will check availability and get back to you soon.\n\nReference: {$r['ref']}\nRoom: $soba\nDates: $period\nGuests: {$r['gosti']}\nIndicative total: " . novac((float)$r['ukupno'], $r['valuta']) . "\n\nThis is not yet a confirmed booking.\n"
            : "Poštovani/a {$r['ime']},\n\nhvala na upitu. Proverićemo dostupnost i javiti vam se uskoro.\n\nBroj upita: {$r['ref']}\nSoba: $soba\nDatumi: $period\nBroj osoba: {$r['gosti']}\nOrijentaciono ukupno: " . novac((float)$r['ukupno'], $r['valuta']) . "\n\nOvo još nije potvrđena rezervacija.\n";
    }
    $potpis = "\n—\nVila Salute\nDimitrija Tucovića 153, 18000 Niš\n+381 18 262 490 · +381 65 940 0200 (Viber, WhatsApp)\n" . cfg('email_vlasnik') . "\n";
    posalji_mejl($r['email'], $naslov, $tekst . $potpis);
}

function mejl_vlasniku(array $r, string $napomena = ''): void
{
    $vrsta = $r['status'] === 'placeno' ? 'PLAĆENA REZERVACIJA' : 'NOVI UPIT';
    $tekst = "$vrsta {$r['ref']}\n" . ($napomena ? "\n!!! $napomena\n" : '') . "\n"
        . 'Soba: ' . ime_sobe($r['soba'], 'sr') . "\nDolazak: " . dmy($r['od']) . "\nOdlazak: " . dmy($r['do']) . " ({$r['nocenja']} noći)\n"
        . "Gosti: {$r['gosti']}\nIme: {$r['ime']} {$r['prezime']}\nEmail: {$r['email']}\nTelefon: {$r['telefon']}\nNapomena: {$r['napomena']}\n\n"
        . 'Ukupno: ' . novac((float)$r['ukupno'], $r['valuta']) . "\nAvans: " . novac((float)$r['avans'], $r['valuta'])
        . ($r['status'] === 'placeno' ? "\nAutorizacioni kod: {$r['auth_code']}\nBroj narudžbine: {$r['oid']}\nAdapter: {$r['gateway']}" : '')
        . "\n\nAdmin: " . sajt_url() . "/admin/\n\nNe zaboravite: zauzeće prenesite i na Booking ako se kalendari ne sinhronizuju automatski.\n";
    posalji_mejl((string)cfg('email_vlasnik'), "[Vila Salute] $vrsta {$r['ref']} – " . dmy($r['od']), $tekst, $r['email']);
}
