# Online plaćanje – uputstvo za Mihajla

Stripe ne radi u Srbiji. Zato sajt naplaćuje preko e-commerce servisa **banke klijenta** (NestPay / Payten) ili preko **Monri-ja**.
Gost **nikad ne unosi karticu na našem sajtu**: posle forme prelazi na zaštićenu stranicu banke (3-D Secure), pa se vraća na sajt.

Sada je uključen **TEST** adapter. On simulira banku, nema kartice i nema novca.
Prava naplata se uključuje tek kada stignu podaci od banke **i kada Mihajlo odobri**.

---

## 1. Šta klijent traži od banke

1. **Ugovor o e-commerce prihvatanju kartica** (internet prodaja) za vilasalute.com.
   U Srbiji ga nude Banca Intesa, Raiffeisen, UniCredit, OTP, AIK i druge; većina koristi NestPay / Payten.
   Alternativa je Monri, nezavisan servis koji radi sa više banaka.
2. **Test nalog** (test okruženje) pre produkcije.
3. Pitanja za banku:
   - Naplata u **RSD ili EUR**?
   - Koji je model: **3D Pay Hosting**?
   - Koji su URL-ovi za test i produkciju?
   - Koji odgovor očekuju na callback?

## 2. Koje podatke banka šalje i gde se upisuju

Sve se upisuje **samo** u `api/config.php`. Još bolje je u `vilasalute-config.php`, jedan folder iznad javnog foldera sajta. Nikad u git, mejl ili poruku.

| Od banke | U config.php |
|---|---|
| Client ID / Merchant ID | `nestpay.client_id` |
| Store Key (tajni ključ) | `nestpay.store_key` |
| URL gateway-a (test, pa produkcija) | `nestpay.gate_url` |
| Valuta | `naplata_valuta` (`RSD`/`EUR`), uz `kurs_eur_rsd` ako su cene u evrima a naplata u dinarima |
| Monri: Authenticity token, Merchant key | `monri.authenticity_token`, `monri.key` |

Zatim `'gateway' => 'nestpay'` (ili `'monri'`).

Banci se prijavljuju ovi URL-ovi (zamenite `nestpay` sa `monri` ako je Monri):

- Uspeh i neuspeh (okUrl / failUrl): `https://vilasalute.com/api/placanje.php?gw=nestpay&povratak=1`
- Callback (server-server): `https://vilasalute.com/api/placanje.php?gw=nestpay&callback=1`

Sajt sam šalje ove URL-ove uz svaku naplatu. Ponekad ih banka traži i u svom panelu.

## 3. Kako sajt radi

1. Gost bira sobu i datume, unosi podatke i bira „Plati avans karticom“ ili „Pošalji upit“.
2. **Server** računa cenu iz `config.php` (cena × noći) i avans (`avans_procenat`, sada 30%, POTVRDITI). Ništa se ne čita iz pregledača.
3. Termin se **zaključava na 15 minuta**, pa server potpisuje zahtev (NestPay hash ver3 SHA-512 / Monri digest SHA-512) i šalje gosta na stranicu banke.
4. Banka vraća gosta na sajt. Server proverava potpis i tek tada upisuje status, a zatim:
   - šalje mejl gostu i vlasniku (samo jednom);
   - prikazuje `placanje-uspesno.html` sa brojem rezervacije, brojem narudžbine, statusom transakcije, autorizacionim kodom, datumom, iznosom i datumima boravka;
   - ili prikazuje `placanje-neuspesno.html` sa razlogom i dugmetom „Pokušaj ponovo“.
5. Ako gost ne plati u 15 minuta, termin se sam oslobađa.

Zaštita:

- CSRF token
- ograničenje broja pokušaja po IP adresi
- provera svih polja na serveru
- skriveno polje protiv botova (honeypot)
- potpisani linkovi za stranicu statusa
- u bazu se ne upisuje ništa što liči na podatke kartice

## 4. Testiranje

**TEST adapter (sada):**

1. Napravite rezervaciju na sajtu i izaberite „Plati avans karticom“.
2. Otvoriće se DEMO stranica banke u 3 koraka, da se vidi kako plaćanje izgleda:
   - **Kartica**: primer kartice, polja se ne mogu menjati i ne šalju se nigde;
   - **3-D Secure**: primer koda iz SMS poruke; ovde je i link „Simuliraj odbijeno plaćanje“;
   - **Obrada**, pa povratak na sajt.
3. Proverite stranicu uspeha ili neuspeha, mejl i status u `/admin/`.

**Lokalno na računaru (bez hostinga):**

1. Pokrenite server: `C:\Users\milet\tools\php-8.3\php.exe -S 127.0.0.1:8000`, iz foldera sajta.
2. Ceo tok testirate automatski komandom `py tools/test_rezervacija.py sr` (ili `en`). Test prolazi:
   - upit bez plaćanja;
   - uspešno i odbijeno plaćanje;
   - zaključavanje termina dok gost plaća;
   - lažni potpis povratka;
   - zahtev bez CSRF tokena.
3. Lokalni `api/config.php` je samo za test. Lozinka za `/admin/` piše u komentaru na vrhu tog fajla.
4. Lokalno se mejlovi ne šalju, jer na računaru nema mejl servera. Neposlati mejlovi se beleže u `api/data/dnevnik.log`.
5. Lokalni `php -S` ne čita `.htaccess`. Zato su `config.php` i baza lokalno dostupni, a na Apache hostingu su zabranjeni (proveriti po spisku ispod).

**Test nalog banke:**

1. Upišite test podatke i `'gateway' => 'nestpay'`.
2. Platite **test karticom koju daje banka**. Brojevi test kartica su u dokumentaciji banke; ne izmišljamo ih.
3. Probajte uspeh, odbijanje i pogrešan 3-D Secure kod.
4. Proverite da sajt ispravno prepoznaje hash odgovora. Ako ne prepoznaje, u `api/data/dnevnik.log` piše „neispravan hash“; tada uporedite polja sa dokumentacijom banke.
   Mesta označena `TODO (banka)` u `api/lib/placanje.php` potvrđuju se iz te dokumentacije.

## 5. Šta banka proverava na sajtu pre puštanja

Sajt već ima stranice, a podatke označene sa [OD KLIJENTA] treba popuniti:

- [ ] **HTTPS** na celom sajtu (SSL sertifikat na hostingu).
- [ ] Pun naziv firme, adresa, PIB, matični broj, šifra delatnosti, kontakt telefon i email: stranica *Uslovi kupovine*.
- [ ] Opis usluge i **cene** sa valutom: *Sobe*, *Cene*.
- [ ] **Uslovi kupovine**, **Otkazivanje i povraćaj** (rokovi, povraćaj samo na karticu), **Politika privatnosti**.
- [ ] Izjava o **konverziji valute** i **zaštiti podataka o kartici** (PCI DSS, 3-D Secure): već stoji u Uslovima kupovine.
- [ ] **Logotipi kartica** (Visa, Mastercard, Maestro, DinaCard) i **3-D Secure** logotipi u podnožju, sa linkovima koje banka propiše.
  Sada su privremene tekstualne oznake; prave fajlove i linkove daje banka.
- [ ] Logo banke sa linkom na sajt banke, ako ga banka traži.
- [ ] Stranica posle plaćanja sa: statusom, autorizacionim kodom, datumom, brojem narudžbine i iznosom.

## 6. Spisak za puštanje u rad

- [ ] Mihajlo odobrio puštanje pravih plaćanja.
- [ ] `config.php` popunjen. Postavljeni su `tajna` (64 znaka), `admin_lozinka_hash`, `ics_kljuc`, `email_od` na domenu i SMTP.
- [ ] `config.php` nije u javnom folderu, ili je zaštićen. Provera: `https://vilasalute.com/api/config.php` mora da vrati **403**.
- [ ] `https://vilasalute.com/api/data/rezervacije.sqlite` mora da vrati **403**.
  Na **nginx** serveru `.htaccess` ne važi; dodajte:
  `location ~ ^/api/(data|lib)/ { deny all; } location = /api/config.php { deny all; }`
- [ ] PHP 8.0+ sa ekstenzijama `pdo_sqlite`, `openssl`, `mbstring`. Folder `api/data/` mora biti upisiv za PHP.
- [ ] Probne naplate prošle u test okruženju banke; banka dala produkcione podatke.
- [ ] `gate_url` prebačen na produkciju i urađena jedna prava naplata malim iznosom, pa storno u panelu banke.
- [ ] Mejlovi stižu (proveriti i spam): potvrda gostu, obaveštenje vlasniku i poruke sa kontakt forme (`api/kontakt.php`, vide se i u `/admin/`).
- [ ] Na hosting se **ne** šalju: `predlozi/`, `tools/`, `screenshots/`, `slike_original/`, `*.md`, `i18n/` (služe samo za izradu). `.htaccess` ih svakako blokira.
- [ ] U `cene.html` i `uslovi-kupovine.html` nema više [OD KLIJENTA].
