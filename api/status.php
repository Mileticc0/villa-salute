<?php
/* GET /api/status.php?oid=…&t=… – podaci za stranice uspeh/neuspeh. Potpisan link, bez ličnih podataka gosta. */
declare(strict_types=1);
require __DIR__ . '/lib/boot.php';
require __DIR__ . '/lib/mejl.php';

$oid = (string)($_GET['oid'] ?? '');
if (!hash_equals(potpis('status|' . $oid), (string)($_GET['t'] ?? ''))) greska('Zabranjeno.', 403);
$q = db()->prepare('SELECT * FROM rezervacije WHERE oid = ?');
$q->execute([$oid]);
$r = $q->fetch();
if (!$r) greska('Nema podataka.', 404);
$en = $r['jezik'] === 'en';
$ok = $r['status'] === 'placeno';
$statusTxt = $ok ? ($en ? 'Approved' : 'Odobrena') : ($r['status'] === 'ceka_placanje' ? ($en ? 'Pending' : 'U obradi') : ($en ? 'Declined' : 'Odbijena'));
json_out([
    'ref' => $r['ref'], 'oid' => $r['oid'],
    'status' => $statusTxt . ($r['proc_code'] ? " ({$r['proc_code']})" : ''),
    'auth' => $r['auth_code'] ?: '—',
    'date' => date('d.m.Y. H:i', strtotime(($r['placeno_u'] ?: $r['kreirano']) . ' UTC')),
    'room' => ime_sobe($r['soba'], $r['jezik']),
    'dates' => dmy($r['od']) . ' – ' . dmy($r['do']),
    'amount' => novac((float)$r['avans'], $r['valuta']),
    'reason' => $r['razlog'] && !$ok ? $r['razlog'] : '—',
]);
