<?php
/* Vila Salute – podešavanja. Kopiraj u api/config.php (ili, bolje, VAN javnog foldera:
   jedan nivo iznad sajta kao vilasalute-config.php) i popuni. config.php NIKAD u git.
   Sve vrednosti označene [OD KLIJENTA] dolaze od klijenta / banke. */
return [
    'sajt_url'   => 'https://vilasalute.com',   // bez kose crte na kraju
    'tajna'      => '',   // dugačak nasumičan niz (64+ znakova) – potpisuje linkove; generiši: php -r "echo bin2hex(random_bytes(32));"

    /* ── sobe: broj jedinica i cena po noćenju (POTVRDITI cene sa klijentom) ── */
    'sobe' => [
        'lux'         => ['jedinice' => 5, 'max_osoba' => 2, 'cena' => 50],  // sobe 9 i 11 su 60 € – [OD KLIJENTA] kako da se naplaćuju
        'romanticna'  => ['jedinice' => 1, 'max_osoba' => 2, 'cena' => 38],
        'porodicna'   => ['jedinice' => 1, 'max_osoba' => 5, 'cena' => 50],
        'trokrevetna' => ['jedinice' => 2, 'max_osoba' => 3, 'cena' => 33],
        'dvokrevetna' => ['jedinice' => 2, 'max_osoba' => 2, 'cena' => 28],
    ],
    'cene_valuta'   => 'EUR',  // u kojoj valuti su cene gore
    'naplata_valuta'=> 'EUR',  // [OD KLIJENTA / BANKA] 'RSD' ili 'EUR'
    'kurs_eur_rsd'  => null,   // ako se cene u EUR naplaćuju u RSD: srednji kurs NBS (npr. 117.2), ažurirati ručno
    'avans_procenat'=> 30,     // [OD KLIJENTA]
    'max_nocenja'   => 30,

    /* ── kalendar: iCal linkovi za izvoz sa Booking-a / Airbnb-a (vidi README-KALENDAR.md)
       Svaki link = jedna jedinica. Lux ima 5 jedinica → do 5 linkova. Prazno = DEMO režim. ── */
    'ical' => [
        'lux' => [], 'romanticna' => [], 'porodicna' => [], 'trokrevetna' => [], 'dvokrevetna' => [],
    ],
    'ical_kes_minuta' => 15,
    'ics_kljuc' => '',   // tajni ključ u linku za izvoz našeg kalendara ka Booking-u (generiši kao 'tajna')

    /* ── plaćanje ── */
    'gateway' => 'test',   // 'test' | 'nestpay' | 'monri'  (prava plaćanja tek kad Mihajlo odobri)
    'zakljucavanje_minuta' => 15,
    'nestpay' => [
        'client_id' => '',   // [BANKA] Merchant / Client ID
        'store_key' => '',   // [BANKA] Store Key – TAJNA
        'gate_url'  => '',   // [BANKA] npr. test: https://testsecurepay.eu/fim/est3Dgate – tačan URL daje banka
        'currency_code' => ['RSD' => '941', 'EUR' => '978'],
    ],
    'monri' => [
        'authenticity_token' => '',  // [MONRI] iz Monri kontrolnog panela
        'key'       => '',           // [MONRI] Merchant key – TAJNA
        'form_url'  => 'https://ipgtest.monri.com/v2/form',   // produkcija: https://ipg.monri.com/v2/form
        'transaction_type' => 'purchase',
    ],

    /* ── email ── */
    'email_vlasnik' => 'vilasalutelux@gmail.com',
    'email_od'      => 'rezervacije@vilasalute.com',  // [OD KLIJENTA] adresa na domenu sajta
    'smtp' => [   // prazan host = PHP mail()
        'host' => '', 'port' => 587, 'secure' => 'tls',  // 'tls' (STARTTLS) ili 'ssl'
        'user' => '', 'pass' => '',
    ],

    /* ── admin ── */
    'admin_korisnik' => 'admin',
    'admin_lozinka_hash' => '',   // php -r "echo password_hash('NOVA-LOZINKA', PASSWORD_DEFAULT);"
];
