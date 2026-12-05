<?php
/* Povratak sa stranice banke i callback.
   /api/placanje.php?gw=nestpay&povratak=1  – pregledač gosta (POST od banke ili GET kod Monri-ja) → preusmerenje na uspeh/neuspeh
   /api/placanje.php?gw=nestpay&callback=1  – server banke → server (potvrda u pozadini)
   Status se menja samo ako je potpis/hash ispravan. Upis je idempotentan (dupli povratak ništa ne kvari). */
declare(strict_types=1);
require __DIR__ . '/lib/dostupnost.php';
require __DIR__ . '/lib/placanje.php';
require __DIR__ . '/lib/mejl.php';

$gwIme = (string)($_GET['gw'] ?? '');
$callback = isset($_GET['callback']);

try {
    $gw = gateway($gwIme);
    $zahtev = $_SERVER['REQUEST_METHOD'] === 'POST' ? $_POST : $_GET;
    if ($gwIme === 'monri' && $callback) $zahtev = ['_telo' => (string)file_get_contents('php://input')];
    $o = $gw->proveriOdgovor($zahtev);
} catch (Throwable $e) {
    zabelezi("Plaćanje ($gwIme): " . $e->getMessage());
    if ($callback) { http_response_code(400); exit('ERROR'); }
    header('Location: ' . stranica('neuspeh', 'sr'), true, 303);
    exit;
}

$db = db();
$q = $db->prepare('SELECT * FROM rezervacije WHERE oid = ?');
$q->execute([$o['oid']]);
$r = $q->fetch();
if (!$r) {
    zabelezi("Plaćanje: nepoznat oid {$o['oid']}");
    if ($callback) { http_response_code(404); exit('UNKNOWN'); }
    header('Location: ' . stranica('neuspeh', 'sr'), true, 303);
    exit;
}

if (empty($o['nepotpisano']) && in_array($r['status'], ['ceka_placanje', 'neuspesno'], true)) {
    if ($o['uspeh']) {
        $napomena = '';
        // ako je zaključavanje isteklo i neko je u međuvremenu zauzeo termin – naplaćeno je, ali vlasnik mora da proveri
        if (!period_slobodan($r['soba'], new DateTimeImmutable($r['od']), new DateTimeImmutable($r['do']), (int)$r['id'])) {
            $napomena = 'PREKLAPANJE: termin je u međuvremenu zauzet – proveriti ručno i javiti se gostu.';
        }
        $db->prepare("UPDATE rezervacije SET status='placeno', auth_code=?, trans_id=?, proc_code=?, odgovor=?, razlog=?, placeno_u=datetime('now'), zakljucano_do=NULL
                      WHERE id=? AND status IN ('ceka_placanje','neuspesno')")
           ->execute([$o['auth_code'], $o['trans_id'], $o['proc_code'], json_encode($o['sirovo'], JSON_UNESCAPED_UNICODE), $napomena ?: null, $r['id']]);
        $q->execute([$o['oid']]);
        $r = $q->fetch();
        // mejlovi samo jednom
        if ((int)$db->exec("UPDATE rezervacije SET mejl_poslat=1 WHERE id=" . (int)$r['id'] . " AND mejl_poslat=0") === 1) {
            mejl_gostu($r);
            mejl_vlasniku($r, $napomena);
        }
    } else {
        $db->prepare("UPDATE rezervacije SET status='neuspesno', proc_code=?, odgovor=?, razlog=?, zakljucano_do=NULL WHERE id=? AND status='ceka_placanje'")
           ->execute([$o['proc_code'], json_encode($o['sirovo'], JSON_UNESCAPED_UNICODE), $o['razlog'], $r['id']]);
        $q->execute([$o['oid']]);
        $r = $q->fetch();
    }
}

if ($callback) {
    // TODO (banka): tačan očekivani odgovor na callbackUrl potvrditi u dokumentaciji banke (NestPay) – Monri traži HTTP 200.
    header('Content-Type: text/plain');
    exit('OK');
}
header('Location: ' . status_link($r, $r['status'] === 'placeno'), true, 303);
