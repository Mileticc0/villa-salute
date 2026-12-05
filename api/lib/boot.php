<?php
/* Vila Salute – zajednička osnova za api/ i admin/: config, SQLite, sesija, CSRF, limit, pomoćne funkcije. */
declare(strict_types=1);

const VS_ROOT = __DIR__ . '/../..';
const VS_DATA = __DIR__ . '/../data';
date_default_timezone_set('Europe/Belgrade');

function cfg(?string $k = null)
{
    static $c = null;
    if ($c === null) {
        $izvan = dirname(VS_ROOT) . '/vilasalute-config.php';   // preporuka: van webroot-a
        $unutra = __DIR__ . '/../config.php';
        $c = is_file($izvan) ? require $izvan : (is_file($unutra) ? require $unutra : require __DIR__ . '/../config.example.php');
        $c['_demo_config'] = !is_file($izvan) && !is_file($unutra);
    }
    return $k === null ? $c : ($c[$k] ?? null);
}

function db(): PDO
{
    static $pdo = null;
    if ($pdo) return $pdo;
    if (!is_dir(VS_DATA)) mkdir(VS_DATA, 0750, true);
    $pdo = new PDO('sqlite:' . VS_DATA . '/rezervacije.sqlite', null, null, [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    ]);
    $pdo->exec('PRAGMA journal_mode=WAL; PRAGMA busy_timeout=5000; PRAGMA foreign_keys=ON;');
    $pdo->exec("CREATE TABLE IF NOT EXISTS rezervacije (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ref TEXT UNIQUE NOT NULL,          -- broj rezervacije za gosta (VS-…)
        oid TEXT UNIQUE NOT NULL,          -- broj narudžbine za banku
        soba TEXT NOT NULL, od TEXT NOT NULL, do TEXT NOT NULL, nocenja INTEGER NOT NULL, gosti INTEGER NOT NULL,
        ime TEXT NOT NULL, prezime TEXT NOT NULL, email TEXT NOT NULL, telefon TEXT NOT NULL, napomena TEXT,
        nacin TEXT NOT NULL,               -- placanje | upit
        ukupno REAL NOT NULL, avans REAL NOT NULL, valuta TEXT NOT NULL,
        status TEXT NOT NULL,              -- upit | ceka_placanje | placeno | neuspesno | potvrdjena | otkazana
        gateway TEXT, auth_code TEXT, trans_id TEXT, proc_code TEXT, odgovor TEXT, razlog TEXT,
        jezik TEXT NOT NULL DEFAULT 'sr',
        zakljucano_do INTEGER, placeno_u TEXT, mejl_poslat INTEGER NOT NULL DEFAULT 0,
        kreirano TEXT NOT NULL DEFAULT (datetime('now'))
    );
    CREATE INDEX IF NOT EXISTS ix_rez_soba ON rezervacije(soba, od, do);
    CREATE TABLE IF NOT EXISTS blokade (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        soba TEXT NOT NULL, od TEXT NOT NULL, do TEXT NOT NULL, jedinica INTEGER NOT NULL DEFAULT 1, napomena TEXT,
        kreirano TEXT NOT NULL DEFAULT (datetime('now'))
    );
    CREATE TABLE IF NOT EXISTS poruke (
        id INTEGER PRIMARY KEY AUTOINCREMENT, ime TEXT NOT NULL, email TEXT NOT NULL, telefon TEXT, poruka TEXT NOT NULL,
        jezik TEXT NOT NULL, mejl_poslat INTEGER NOT NULL DEFAULT 0, kreirano TEXT NOT NULL DEFAULT (datetime('now'))
    );
    CREATE TABLE IF NOT EXISTS pokusaji (k TEXT NOT NULL, t INTEGER NOT NULL);
    CREATE INDEX IF NOT EXISTS ix_pok ON pokusaji(k, t);");
    return $pdo;
}

/* ── odgovori ── */
function json_out($data, int $code = 200): void
{
    http_response_code($code);
    header('Content-Type: application/json; charset=utf-8');
    header('Cache-Control: no-store');
    header('X-Robots-Tag: noindex');
    echo json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}
function greska(string $poruka, int $code = 400): void { json_out(['error' => $poruka], $code); }

/* ── sesija + CSRF ── */
function sesija(): void
{
    if (session_status() === PHP_SESSION_ACTIVE) return;
    $https = (!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off');
    session_name('vs_s');
    session_set_cookie_params(['lifetime' => 0, 'path' => '/', 'secure' => $https, 'httponly' => true, 'samesite' => 'Lax']);
    session_start();
}
function csrf_token(): string
{
    sesija();
    if (empty($_SESSION['csrf'])) $_SESSION['csrf'] = bin2hex(random_bytes(32));
    return $_SESSION['csrf'];
}
function csrf_ok(?string $t): bool
{
    sesija();
    return is_string($t) && !empty($_SESSION['csrf']) && hash_equals($_SESSION['csrf'], $t);
}

/* ── ograničenje broja pokušaja (po IP adresi, čuva se samo hash) ── */
function ip_kljuc(string $akcija): string
{
    return $akcija . ':' . hash_hmac('sha256', $_SERVER['REMOTE_ADDR'] ?? '-', tajna());
}
function limit(string $akcija, int $max, int $sekundi): bool
{
    $k = ip_kljuc($akcija);
    $t = time();
    $db = db();
    $db->prepare('DELETE FROM pokusaji WHERE t < ?')->execute([$t - 86400]);
    $s = $db->prepare('SELECT COUNT(*) FROM pokusaji WHERE k = ? AND t > ?');
    $s->execute([$k, $t - $sekundi]);
    if ((int)$s->fetchColumn() >= $max) return false;
    $db->prepare('INSERT INTO pokusaji (k, t) VALUES (?, ?)')->execute([$k, $t]);
    return true;
}
function limit_ponisti(string $akcija): void
{
    db()->prepare('DELETE FROM pokusaji WHERE k = ?')->execute([ip_kljuc($akcija)]);
}

function tajna(): string
{
    $t = (string)cfg('tajna');
    if (strlen($t) < 32) {
        // bez podešene tajne: privremena, čuva se u data/ (samo za lokalni test)
        $f = VS_DATA . '/.tajna';
        if (!is_file($f)) { if (!is_dir(VS_DATA)) mkdir(VS_DATA, 0750, true); file_put_contents($f, bin2hex(random_bytes(32))); }
        $t = trim((string)file_get_contents($f));
    }
    return $t;
}
function potpis(string $s): string { return substr(hash_hmac('sha256', $s, tajna()), 0, 32); }

/* ── datumi ── */
function datum(?string $s): ?DateTimeImmutable
{
    if (!is_string($s) || !preg_match('/^\d{4}-\d{2}-\d{2}$/', $s)) return null;
    $d = DateTimeImmutable::createFromFormat('!Y-m-d', $s, new DateTimeZone('Europe/Belgrade'));
    return ($d && $d->format('Y-m-d') === $s) ? $d : null;
}
function danas(): DateTimeImmutable { return new DateTimeImmutable('today', new DateTimeZone('Europe/Belgrade')); }

/* ── sobe i cena (računa se SAMO ovde, nikad iz pregledača) ── */
function soba(string $id): ?array { $s = cfg('sobe'); return $s[$id] ?? null; }

function obracun(string $soba, DateTimeImmutable $od, DateTimeImmutable $do): array
{
    $s = soba($soba);
    $noci = (int)$od->diff($do)->days;
    $cena = (float)$s['cena'];
    $valuta = cfg('naplata_valuta');
    if (cfg('cene_valuta') === 'EUR' && $valuta === 'RSD') {
        $kurs = (float)cfg('kurs_eur_rsd');
        if ($kurs <= 0) throw new RuntimeException('Nije podešen kurs_eur_rsd u config.php');
        $cena = round($cena * $kurs, 2);
    }
    $ukupno = round($cena * $noci, 2);
    $avans = round($ukupno * (float)cfg('avans_procenat') / 100, 2);
    return ['nocenja' => $noci, 'cena' => $cena, 'ukupno' => $ukupno, 'avans' => $avans, 'valuta' => $valuta];
}

function novac(float $n, string $valuta): string
{
    return number_format($n, 2, ',', '.') . ' ' . ($valuta === 'EUR' ? '€' : 'RSD');
}

/* ── jezik i URL-ovi stranica ── */
function stranica(string $id, string $jezik): string
{
    $p = [
        'uspeh'   => ['sr' => '/placanje-uspesno.html', 'en' => '/en/payment-success.html'],
        'neuspeh' => ['sr' => '/placanje-neuspesno.html', 'en' => '/en/payment-failed.html'],
        'rezervacija' => ['sr' => '/rezervacija.html', 'en' => '/en/booking.html'],
    ];
    return rtrim((string)cfg('sajt_url'), '/') . $p[$id][$jezik === 'en' ? 'en' : 'sr'];
}
function sajt_url(): string
{
    $u = rtrim((string)cfg('sajt_url'), '/');
    if (cfg('_demo_config') || $u === '') {   // lokalni test: adresa sa koje je stigao zahtev
        $https = (!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off');
        $u = ($https ? 'https://' : 'http://') . ($_SERVER['HTTP_HOST'] ?? 'localhost');
    }
    return $u;
}
function status_link(array $r, bool $ok): string
{
    $path = parse_url(stranica($ok ? 'uspeh' : 'neuspeh', $r['jezik']), PHP_URL_PATH);
    return sajt_url() . $path . '?oid=' . rawurlencode($r['oid']) . '&t=' . potpis('status|' . $r['oid']);
}

function e(?string $s): string { return htmlspecialchars((string)$s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8'); }

function zabelezi(string $poruka): void
{
    @file_put_contents(VS_DATA . '/dnevnik.log', date('c') . ' ' . $poruka . "\n", FILE_APPEND | LOCK_EX);
}
