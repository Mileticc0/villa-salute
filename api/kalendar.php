<?php
/* GET /api/kalendar.php?soba=lux&od=YYYY-MM-DD&do=YYYY-MM-DD
     → { "soba":"lux", "units":5, "free":{"2026-12-10":0,…}, "demo":false }
   GET /api/kalendar.php  (bez sobe) → { "lux":{datum:slobodno}, …, "demo":bool }  – sve sobe */
declare(strict_types=1);
require __DIR__ . '/lib/dostupnost.php';

$danas = danas();
$od = datum($_GET['od'] ?? null) ?? $danas;
$do = datum($_GET['do'] ?? null) ?? $danas->modify('+365 days');
if ($od < $danas) $od = $danas;
if ($do > $danas->modify('+400 days')) $do = $danas->modify('+400 days');
if ($do <= $od) greska('Neispravan period.');
$demo = demo_rezim();
header('Cache-Control: no-cache');   // zaključani termini se menjaju iz minuta u minut; iCal se kešira na serveru

$soba = $_GET['soba'] ?? null;
if ($soba !== null) {
    if (!is_string($soba) || !soba($soba)) greska('Nepoznata soba.', 404);
    $free = array_filter(slobodno_sve($soba, $od, $do), fn($n) => $n < (int)soba($soba)['jedinice']);
    json_out(['soba' => $soba, 'units' => (int)soba($soba)['jedinice'], 'free' => (object)$free, 'demo' => $demo]);
}
$out = [];
foreach (array_keys(cfg('sobe')) as $s) $out[$s] = slobodno_sve($s, $od, $do);
$out['demo'] = $demo;
json_out($out);
