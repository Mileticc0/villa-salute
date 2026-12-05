<?php
/* Adapteri za plaćanje. Kartice se NIKAD ne unose na našem sajtu: kreirajPlacanje() vraća formu
   koja vodi na hosted stranicu banke / Monri-ja, proveriOdgovor() proverava potpis povratka.
   Izbor adaptera: 'gateway' u config.php. */
declare(strict_types=1);
require_once __DIR__ . '/boot.php';

interface PaymentGateway
{
    /** @return array{action:string, fields:array<string,string>} – POST forma ka banci */
    public function kreirajPlacanje(array $rez): array;

    /** Proverava potpis povratka. Baca RuntimeException ako potpis ne valja.
     *  @return array{oid:string, uspeh:bool, auth_code:?string, trans_id:?string, proc_code:?string, razlog:?string, sirovo:array} */
    public function proveriOdgovor(array $zahtev): array;

    public function ime(): string;
}

function gateway(?string $ime = null): PaymentGateway
{
    $ime = $ime ?? (string)cfg('gateway');
    if ($ime !== cfg('gateway')) throw new RuntimeException('Adapter nije uključen.');
    return match ($ime) {
        'nestpay' => new NestPayGateway(cfg('nestpay')),
        'monri'   => new MonriGateway(cfg('monri')),
        'test'    => new TestGateway(),
        default   => throw new RuntimeException('Nepoznat gateway u config.php'),
    };
}

function povratni_url(string $gw, string $vrsta): string
{
    return sajt_url() . '/api/placanje.php?gw=' . $gw . '&' . $vrsta . '=1';
}

/* ══════════ 1) NestPay / Payten (Asseco) – 3D Pay Hosting, hash ver3 (SHA-512) ══════════
   Dokumentacija: dobija se od banke uz test nalog („NestPay Merchant Integration Guide“, poglavlje 3D Pay Hosting,
   „Hash version 3“). Obrazac hash-a ispod je iz zvaničnih primera (GenericVer3RequestHashHandler / ResponseHandler):
   sva polja osim "hash" i "encoding", sortirana po imenu (case-insensitive), vrednosti escapovane (\ → \\, | → \|),
   spojena sa "|", na kraju "|" + StoreKey; SHA-512, binarno, base64.
   TODO (banka): potvrditi URL gateway-a, listu polja, lang kodove i očekivani odgovor na callbackUrl. */
final class NestPayGateway implements PaymentGateway
{
    public function __construct(private array $c) {}
    public function ime(): string { return 'nestpay'; }

    private static function esc(string $v): string { return str_replace(['\\', '|'], ['\\\\', '\\|'], $v); }

    public static function hashV3(array $polja, string $storeKey, array $izuzmi = ['hash', 'encoding']): string
    {
        $polja = array_filter($polja, fn($k) => !in_array(strtolower((string)$k), $izuzmi, true), ARRAY_FILTER_USE_KEY);
        uksort($polja, fn($a, $b) => strnatcasecmp((string)$a, (string)$b));
        $s = implode('|', array_map(fn($v) => self::esc((string)$v), array_values($polja))) . '|' . self::esc($storeKey);
        return base64_encode(hash('sha512', $s, true));
    }

    public function kreirajPlacanje(array $rez): array
    {
        if (!$this->c['client_id'] || !$this->c['store_key'] || !$this->c['gate_url']) throw new RuntimeException('NestPay nije podešen.');
        $f = [
            'clientid' => $this->c['client_id'],
            'storetype' => '3d_pay_hosting',
            'trantype' => 'Auth',
            'hashAlgorithm' => 'ver3',
            'amount' => number_format((float)$rez['avans'], 2, '.', ''),
            'currency' => $this->c['currency_code'][$rez['valuta']] ?? '941',
            'oid' => $rez['oid'],
            'okUrl' => povratni_url('nestpay', 'povratak'),
            'failUrl' => povratni_url('nestpay', 'povratak'),
            'callbackUrl' => povratni_url('nestpay', 'callback'),
            'lang' => $rez['jezik'] === 'en' ? 'en' : 'sr',   // TODO (banka): podržani kodovi jezika
            'rnd' => bin2hex(random_bytes(10)),
            'instalment' => '',
            'BillToName' => $rez['ime'] . ' ' . $rez['prezime'],
            'email' => $rez['email'],
            'tel' => $rez['telefon'],
            'encoding' => 'utf-8',
        ];
        $f['hash'] = self::hashV3($f, $this->c['store_key']);
        return ['action' => $this->c['gate_url'], 'fields' => $f];
    }

    public function proveriOdgovor(array $z): array
    {
        $primljen = (string)($z['HASH'] ?? $z['hash'] ?? '');
        $racunat = self::hashV3($z, $this->c['store_key'], ['hash', 'encoding', 'countdown']);
        if ($primljen === '' || !hash_equals($racunat, $primljen)) throw new RuntimeException('NestPay: neispravan hash odgovora.');
        $md = (string)($z['mdStatus'] ?? '');
        $uspeh = ($z['Response'] ?? '') === 'Approved' && ($z['ProcReturnCode'] ?? '') === '00' && in_array($md, ['1', '2', '3', '4'], true);
        return [
            'oid' => (string)($z['oid'] ?? $z['ReturnOid'] ?? ''), 'uspeh' => $uspeh,
            'auth_code' => $z['AuthCode'] ?? null, 'trans_id' => $z['TransId'] ?? null, 'proc_code' => $z['ProcReturnCode'] ?? null,
            'razlog' => $uspeh ? null : (string)($z['ErrMsg'] ?? $z['mdErrorMsg'] ?? 'Odbijeno'),
            'sirovo' => bezosetljivih($z),
        ];
    }
}

/* ══════════ 2) Monri WebPay Form (redirect) – digest SHA-512 ══════════
   Dokumentacija: https://ipg.monri.com/en/documentation/form  (polja forme, digest),
   https://ipg.monri.com/en/documentation/callback (callback). digest zahteva = SHA512(key + order_number + amount + currency);
   povratak na success URL nosi "digest" = SHA512(key + ceo URL bez &digest=…).
   TODO (Monri): ch_address / ch_city / ch_zip / ch_country su u dokumentaciji obavezni – potvrditi sa Monri-jem da li mogu prazni
   ili dodati ta polja u formu rezervacije. */
final class MonriGateway implements PaymentGateway
{
    public function __construct(private array $c) {}
    public function ime(): string { return 'monri'; }

    public function kreirajPlacanje(array $rez): array
    {
        if (!$this->c['authenticity_token'] || !$this->c['key']) throw new RuntimeException('Monri nije podešen.');
        $amount = (string)(int)round((float)$rez['avans'] * 100);   // u najmanjoj jedinici (pare / centi)
        $currency = $rez['valuta'];
        $f = [
            'utf8' => '✓',
            'authenticity_token' => $this->c['authenticity_token'],
            'ch_full_name' => $rez['ime'] . ' ' . $rez['prezime'],
            'ch_email' => $rez['email'],
            'ch_phone' => $rez['telefon'],
            'order_info' => 'Vila Salute ' . $rez['ref'],
            'order_number' => $rez['oid'],
            'amount' => $amount,
            'currency' => $currency,
            'language' => $rez['jezik'] === 'en' ? 'en' : 'sr',
            'transaction_type' => $this->c['transaction_type'] ?? 'purchase',
            'success_url_override' => povratni_url('monri', 'povratak'),
            'cancel_url_override' => povratni_url('monri', 'povratak') . '&otkazano=1&order_number=' . rawurlencode($rez['oid']),
            'callback_url_override' => povratni_url('monri', 'callback'),
        ];
        $f['digest'] = hash('sha512', $this->c['key'] . $rez['oid'] . $amount . $currency);
        return ['action' => $this->c['form_url'], 'fields' => $f];
    }

    public function proveriOdgovor(array $z): array
    {
        // a) callback (server → server, JSON telo + zaglavlje "Authorization: WP3-callback <digest>")
        if (!empty($z['_telo'])) {
            $auth = (string)($_SERVER['HTTP_AUTHORIZATION'] ?? '');
            $digest = trim(preg_replace('/^WP3-callback\s+/i', '', $auth));
            if (!hash_equals(hash('sha512', $this->c['key'] . $z['_telo']), $digest)) throw new RuntimeException('Monri: neispravan digest callback-a.');
            $j = json_decode($z['_telo'], true) ?: [];
            $ok = ($j['status'] ?? '') === 'approved' && ($j['response_code'] ?? '') === '0000';
            return ['oid' => (string)($j['order_number'] ?? ''), 'uspeh' => $ok, 'auth_code' => $j['approval_code'] ?? null,
                    'trans_id' => isset($j['id']) ? (string)$j['id'] : null, 'proc_code' => $j['response_code'] ?? null,
                    'razlog' => $ok ? null : (string)($j['response_message'] ?? 'Odbijeno'), 'sirovo' => bezosetljivih($j)];
        }
        // b) otkazano na Monri stranici (cancel URL nema digest – ne menja ništa osim prikaza)
        if (!empty($z['otkazano'])) {
            return ['oid' => (string)($z['order_number'] ?? ''), 'uspeh' => false, 'auth_code' => null, 'trans_id' => null,
                    'proc_code' => null, 'razlog' => 'Otkazano', 'sirovo' => [], 'nepotpisano' => true];
        }
        // c) povratak na success URL (GET)
        $url = sajt_url() . ($_SERVER['REQUEST_URI'] ?? '');
        $bez = preg_replace('/&digest=[^&]*/', '', $url);
        if (!hash_equals(hash('sha512', $this->c['key'] . $bez), (string)($z['digest'] ?? ''))) throw new RuntimeException('Monri: neispravan digest povratka.');
        $ok = ($z['response_code'] ?? '') === '0000';
        return ['oid' => (string)($z['order_number'] ?? ''), 'uspeh' => $ok, 'auth_code' => $z['approval_code'] ?? null,
                'trans_id' => null, 'proc_code' => $z['response_code'] ?? null, 'razlog' => $ok ? null : (string)($z['response_message'] ?? 'Odbijeno'),
                'sirovo' => bezosetljivih($z)];
    }
}

/* ══════════ 3) TEST – simulira banku (api/test-banka.php). Nikakav novac, nikakva kartica. ══════════ */
final class TestGateway implements PaymentGateway
{
    public function ime(): string { return 'test'; }

    public function kreirajPlacanje(array $rez): array
    {
        return ['action' => sajt_url() . '/api/test-banka.php', 'fields' => [
            'oid' => $rez['oid'], 'iznos' => number_format((float)$rez['avans'], 2, '.', ''), 'valuta' => $rez['valuta'],
            'jezik' => $rez['jezik'], 's' => potpis('test|' . $rez['oid']),
        ]];
    }

    public function proveriOdgovor(array $z): array
    {
        $oid = (string)($z['oid'] ?? '');
        $ishod = (string)($z['ishod'] ?? '');
        if (!hash_equals(potpis("test-odg|$oid|$ishod"), (string)($z['sig'] ?? ''))) throw new RuntimeException('Test: neispravan potpis.');
        $ok = $ishod === 'ok';
        return ['oid' => $oid, 'uspeh' => $ok, 'auth_code' => $ok ? 'TEST' . strtoupper(substr(bin2hex(random_bytes(3)), 0, 4)) : null,
                'trans_id' => 'T' . time(), 'proc_code' => $ok ? '00' : '05', 'razlog' => $ok ? null : 'Test: odbijeno / declined', 'sirovo' => ['test' => true, 'ishod' => $ishod]];
    }
}

/** Iz odgovora banke izbaci sve što liči na podatke kartice pre upisa u bazu. */
function bezosetljivih(array $z): array
{
    $out = [];
    foreach ($z as $k => $v) {
        if (preg_match('/pan|card|cvv|cvc|expir|ecom_payment_card|maskedcreditcard|hash|digest|store_?key|key/i', (string)$k)) continue;
        $out[$k] = is_scalar($v) ? mb_substr((string)$v, 0, 300) : '[…]';
    }
    return $out;
}
