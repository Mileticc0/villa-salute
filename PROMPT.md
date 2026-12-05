Novi projekat: KOMPLETAN REDIZAJN sajta https://vilasalute.com (agencija Avella). Pravila su u CLAUDE.md.
Klijent hoće: da izgleda mnogo profesionalnije, 10+ stranica, KALENDAR SA ZAUZETIM DATUMIMA, ONLINE PLAĆANJE i najjači mogući SEO da ga Google prikazuje kad neko traži smeštaj u Nišu.

=== PODACI O OBJEKTU (proverjeno sa sajta i Booking-a) ===
- Ime: Vila Salute (na Booking-u „Guest House Vila Salute“), pansion / gradski smeštaj sa 3 zvezdice (Booking)
- Adresa: Dimitrija Tucovića 153, 18000 Niš
- Telefon: +381 18 262 490 · Mobilni / WhatsApp / Viber: +381 65 940 0200
- Email: vilasalutelux@gmail.com
- Google mapa: https://g.co/kgs/uCFGCev
- Booking: https://www.booking.com/hotel/rs/guest-house-vila-salute.html — ocena 7,8 iz 143 recenzije; osoblje 8,8, WiFi 8,8, odnos cene i kvaliteta 8,4, čistoća 8,2
  (NE prikazuj ukupnu ocenu 7,8 kao istaknut broj. Stari sajt piše „4.8 ocena“ i „150+ zadovoljnih gostiju“ – to NE koristi, nije potvrđeno → SPISAK-ZA-KLIJENTA.md)
- Aerodrom Konstantin Veliki: 3 km (Booking). Gost piše da je blizu autoputa i da je gradska autobuska stanica ispred kuće.
- Sadržaji (sajt + Booking): recepcija 24/7, besplatan privatni parking, besplatan brzi WiFi, klima, sopstveno kupatilo u svakoj sobi (tuš, besplatan pribor), flat-screen TV, aparat za kafu/čaj u svim jedinicama, sef, sto, posteljina i peškiri, bar, vrt, terasa i popločano dvorište sa suncobranima, zajednički prostor, hidromasažne kade (đakuzi) u lux sobama, neke sobe sa balkonom ili pogledom na grad, sobe za nepušače, čuvanje prtljaga, organizacija izleta, plaćanje karticom na licu mesta, osoblje govori srpski, engleski, hrvatski, makedonski.
- Odjava do 14:00 (iz recenzije, POTVRDITI). Prijava [OD KLIJENTA].

SOBE (11 jedinica, cene sa starog sajta po noćenju – period nije naveden → <!-- POTVRDITI CENE -->):
| # | Tip | Osobe | Kreveti | Posebno | Cena |
| 1 | Porodična soba | 5 | 5 kreveta | sopstveno kupatilo | 50 € |
| 2, 3 | Dvokrevetna (twin) | 2 | 2 odvojena kreveta | sopstveno kupatilo | 28 € |
| 4, 5 | Trokrevetna | 3 | bračni + singl | sopstveno kupatilo | 33 € |
| 6 | Romantična dvokrevetna | 2 | queen krevet | balkon | 38 € |
| 7, 8, 10 | Lux soba sa đakuzijem | 2 | king-size + dnevni deo | đakuzi | 50 € |
| 9, 11 | Lux soba sa đakuzijem | 2 | king-size + dnevni deo | đakuzi | 60 € (razlika u odnosu na 7/8/10 → [OD KLIJENTA]) |
Kvadrature → [OD KLIJENTA].

PRAVE RECENZIJE (Booking, prikaži doslovno, sa imenom, zemljom i „recenzija sa Booking.com“):
- Jovanović (Srbija): „Boravak je bio apsolutno savršen! Hotel je izuzetno čist, sobe su prostrane, moderno uređene i veoma udobne. Osoblje je neverovatno ljubazno, profesionalno i uvek spremno da pomogne sa osmehom. Lokacija je odlična i dobro povezana sa centrom.“
- Djulejic (Italija): „Ljubazno osoblje, udoban smeštaj, lepa popločana bašta sa suncobranima, dobar enterijer, pristup objektu, parking-mesto.“
- Oliver (Srbija): „Domaćin vrh, svaka čast. Sve pohvale, uredno, čisto.“
- Milan (Srbija): „Profesionalan odnos osoblja, potpuno transparentno i super komunikacija.“
- Milos (Srbija): „Sve mi se dopalo, sve preporuke za hotel i za vlasnika.“
- Vieira (Portugal): „Perfect! People are very nice and kind, the room is very clean and comfortable. Thank you so much!“
- Brigitta (Rumunija): „Clean, 24h front desk, private parking. Good for transit stay.“
- Sa starog sajta (5 zvezdica): Goran (Srbija) – ljubazno osoblje, čistoća i toplina; Andrzej (Poljska) – usluga, lak pristup, čiste sobe; Tatiana (Bugarska) – recepcija 24h, parking, prostrane moderne sobe, dobar WiFi. Ove tri prikaži kao kratke parafraze bez navodnika, sa oznakom „sa starog sajta“ → POTVRDITI da su prave.

=== 1. FOTOGRAFIJE ===
- vila_salute_slike/ – 45 slika sa Booking-a (već su tu). Premesti ih u slike_original/booking/ pre obrade.
- Skini i slike sa starog sajta (to je klijentov sajt): https://vilasalute.com/logo.png i https://vilasalute.com/rooms/N/M.webp za N = 1..11 i M = 1..15 (probaj redom, stani kod prve 404 za svaku sobu) u slike_original/sajt/soba-N/. Napiši mi koliko si skinuo.
- Pregledaj svaku sliku i nazovi po sadržaju (lux-soba-dzakuzi-1, porodicna-soba-1, kupatilo-1, dvoriste-1, recepcija-1, zgrada-spolja-1...). Upari slike sa tipom sobe. Izbaci duplikate, mutne i slike sa Booking oznakama.
- Obradi u assets/img: webp + jpg, 800 i 1600px (ne preko originala), srcset/sizes, lazy (osim hero), width/height. Opisni alt na srpskom (i engleskom na /en/) sa ključnim rečima prirodno („Lux soba sa đakuzijem u Vili Salute u Nišu“).
- Logo: ako je stari logo loš, napravi čist tekstualni logotip (SVG) i stari ostavi u predlozi/ da Mihajlo odluči.

=== 2. STRUKTURA (16+ stranica, SR + EN) ===
Zajednički header i futer, aktivna stavka označena, meni sa 3 crte na telefonu, dugme „Rezerviši“ uvek vidljivo.
1. index.html – Početna. Hero = SAMO velika fotografija + naslov + jedna kratka rečenica + dugme (BEZ datuma, formi, bedževa, videa). Ispod: tipovi soba (5 tipova, ne 11 kartica), zašto mi (parking, 24/7, aerodrom 3 km, đakuzi), recenzije, lokacija, poziv na rezervaciju.
2. sobe.html – Sve sobe: 5 tipova sa slikom, kapacitetom, krevetima, cenom „od“, linkom.
3–7. sobe/lux-soba-dzakuzi.html, sobe/romanticna-soba.html, sobe/porodicna-soba.html, sobe/trokrevetna-soba.html, sobe/dvokrevetna-soba.html – svaka: galerija sa lightboxom, opis, oprema, kapacitet, cena, KALENDAR ZAUZETOSTI tog tipa, dugme „Rezerviši ovu sobu“ (vodi na rezervaciju sa izabranom sobom).
8. rezervacija.html – Rezervacija sa kalendarom i online plaćanjem (vidi tačku 3).
9. cene.html – Cenovnik i uslovi (prijava/odjava, deca, ljubimci, otkazivanje, avans, načini plaćanja) – sve nepoznato [OD KLIJENTA].
10. sadrzaji.html – Sadržaji i usluge (parking, recepcija 24/7, WiFi, bar, dvorište, čuvanje prtljaga, izleti, aerodromski transfer [OD KLIJENTA]).
11. galerija.html – Galerija po kategorijama (sobe, kupatila, dvorište, objekat).
12. lokacija.html – Kako do nas: mapa (link, bez iframe-a ako usporava – može statična slika mape ili lazy iframe na klik), dolazak sa autoputa, sa aerodroma, iz centra, gradski prevoz – bez izmišljenih minuta/km osim „aerodrom 3 km“.
13. nis-vodic.html – Šta posetiti u Nišu (SEO): Niška tvrđava, Ćele kula, Medijana, Kazandžijsko sokače, Spomen park Bubanj, Logor Crveni krst, Niška Banja, Sićevačka klisura, Nišville i Filmski susreti (festivali) – opšti istinit tekst, bez izmišljenih cena i radnog vremena ([PROVERITI]). Linkovi na sobe.
14. smestaj-blizu-aerodroma-nis.html – SEO landing: smeštaj blizu aerodroma Konstantin Veliki i za tranzit (Koridor 10, gosti iz BG/RO/MK/TR/DE na putu) – parking, recepcija 24/7, kasni dolazak.
15. o-nama.html – Priča o vili i domaćinu [OD KLIJENTA – ostavi strukturu i kratak neutralan tekst].
16. kontakt.html – telefon, mobilni, Viber, WhatsApp, email (kao tekst + dugme za kopiranje), forma za upit preko Web3Forms (access_key: [WEB3FORMS KLJUČ]).
17. cesta-pitanja.html – FAQ (FAQPage schema) – samo odgovori koje znamo, ostalo [OD KLIJENTA].
18. uslovi-kupovine.html, otkazivanje-i-povracaj.html, privatnost.html, kolacici.html – OBAVEZNE za banku/gateway (podaci firme: naziv, PIB, matični broj, adresa → [OD KLIJENTA]; izjava o konverziji valuta; izjava o zaštiti podataka o kartici; logotipi kartica Visa, Mastercard, DinaCard, Maestro i 3D Secure (Visa Secure, Mastercard ID Check) u futeru sa linkovima).
19. placanje-uspesno.html, placanje-neuspesno.html, 404.html.
- Engleska verzija svega u /en/ sa prekidačem SR | EN (ista stranica na drugom jeziku), hreflang. Stari sajt ima i DE, BG, MK, RO – napravi strukturu da se lako dodaju (i18n JSON fajlovi), ali sad radi samo SR + EN.

=== 3. KALENDAR + REZERVACIJA + ONLINE PLAĆANJE ===
Stripe NE radi u Srbiji. Plaćanje ide preko e-commerce gateway-a banke klijenta (koju banku → [OD KLIJENTA]) ili Monri-ja. Zato napravi to tako da se gateway samo „uključi“ kad stignu podaci od banke.

A) KALENDAR ZAUZETOSTI
- api/kalendar.php: čita iCal (.ics) linkove sa Booking-a (i Airbnb-a ako ima) za svaki tip sobe iz api/config.php, kešira 15 min (fajl keš), vraća JSON {tip_sobe: {datum: broj_slobodnih}}. Uzmi u obzir broj jedinica po tipu (npr. lux = 5 jedinica: datum je zauzet tek kad su sve zauzete).
- Plus ručne blokade i potvrđene rezervacije sa sajta (iz baze, vidi C).
- Front: lep kalendar (bez teške biblioteke, ili mala i proverena), 2 meseca na desktopu, 1 na telefonu, zauzeti dani precrtani, biranje dolaska i odlaska, prikaz broja noći i ukupne cene. Radi tastaturom i na dodir.
- Dok iCal linkovi nisu uneti → demo podaci sa jasnom oznakom DEMO u konzoli i u config-u.
- U README-KALENDAR.md napiši Mihajlu korak po korak gde se na Booking extranetu uzima iCal link (Cene i dostupnost → Sinhronizacija kalendara → Izvoz) i gde se Vila Salute kalendar uvozi nazad u Booking (da se ne desi duplo izdavanje).

B) PLAĆANJE
- Gost bira sobu i datume → unosi ime, prezime, email, telefon, broj osoba, napomenu → bira „Plati avans karticom“ (procenat avansa iz config-a, podrazumevano 30% → [OD KLIJENTA]) ili „Pošalji upit bez plaćanja“.
- api/placanje.php sa adapterom: interfejs PaymentGateway { kreirajPlacanje(), proveriOdgovor() } i implementacije: (1) NestPay/Payten 3D Pay Hosting (koriste ga mnoge banke u Srbiji – hash v3 SHA-512, okUrl/failUrl/callbackUrl), (2) Monri WebPay Redirect (digest SHA-512), (3) „test“ adapter koji simulira uspeh i neuspeh. Koji se koristi bira se u config.php. Ne implementiraj ništa što ne možeš da potkrepiš dokumentacijom – gde nisi siguran oko polja, ostavi TODO sa linkom na dokumentaciju banke.
- Kartice se NIKAD ne unose na našem sajtu – uvek redirect na stranicu banke/Monri (hosted payment page).
- Cena se računa NA SERVERU iz config-a (nikad ne verovati ceni iz browsera). Valuta RSD ili EUR → [OD KLIJENTA], uz napomenu o konverziji.
- Posle povratka: provera potpisa/hash-a, upis statusa, email potvrda gostu i vlasniku (PHP mail ili SMTP iz config-a), stranica placanje-uspesno sa brojem rezervacije, iznosom, datumima i tekstom koji banke traže (status transakcije, autorizacioni kod, datum, broj narudžbine).
- Zaštita: CSRF token, rate limit, validacija svih polja, honeypot protiv spama, zaključavanje termina 15 min dok traje plaćanje.

C) BAZA I MALI ADMIN
- SQLite (api/data/rezervacije.sqlite, zaštićen .htaccess-om + nginx napomenom u README) – tabele rezervacije i blokade.
- admin/ sa prijavom (lozinka kao hash u config-u, sesija, zaštita od pogađanja): lista rezervacija, status plaćanja, ručno blokiranje datuma, izvoz .ics fajla za svaku sobu (da Booking i Airbnb povlače zauzeće sa našeg sajta).

D) Napiši PLACANJE-README.md za Mihajla na srpskom, jednostavno: šta klijent traži od banke (e-commerce ugovor, test nalog), koje podatke banka treba da pošalje (Client ID / Merchant ID, Store Key, URL-ovi), gde se to upisuje, kako se testira test karticom, šta banka proverava na sajtu pre puštanja (pravne stranice, logotipi, kontakt, cene, HTTPS) i spisak za puštanje u rad.

=== 4. NAJJAČI LOKALNI SEO ===
- Ključne reči (prirodno, bez nabijanja): smeštaj Niš, sobe Niš, prenoćište Niš, sobe za izdavanje Niš, pansion Niš, smeštaj Niš sa parkingom, soba sa đakuzijem Niš, smeštaj blizu aerodroma Niš, jeftin smeštaj Niš, porodična soba Niš; EN: accommodation Nis Serbia, guest house Nis, rooms Nis, hotel near Nis airport, Nis transit stop parking, jacuzzi room Nis.
- Svaka stranica: jedinstven title (do ~60 znakova) i meta description (do ~155), jedan h1, logični h2/h3, canonical, Open Graph i Twitter kartica sa pravom slikom, hreflang sr/en/x-default.
- JSON-LD: Organization + WebSite na početnoj; LodgingBusiness (ili Hotel) sa adresom, telefonom, email-om, geo [OD KLIJENTA ako nemaš tačne koordinate – NE izmišljaj], checkinTime/checkoutTime, amenityFeature, priceRange, slike, knowsLanguage, paymentAccepted; HotelRoom za svaki tip sobe sa occupancy i bed; FAQPage; BreadcrumbList svuda. Bez aggregateRating.
- Interno linkovanje opisnim tekstom: vodič i aerodrom-stranica → sobe → rezervacija.
- sitemap.xml (sa hreflang parovima), robots.txt (admin/ i api/ zabranjeni), 404.html.
- 301 preusmerenja sa starih URL-ova (stari sajt je jedna stranica sa #sidrima – proveri da li postoje druge putanje i jezičke verzije pa ih preusmeri) u .htaccess.
- Brzina: Lighthouse mobilni 95+ za sve 4 kategorije, LCP < 2 s, CLS 0, fontovi preload + swap, bez nepotrebnih biblioteka, slike optimizovane.
- Napravi SEO-PLAN.md za Mihajla: Google Business Profile (kategorija „Pansion“ ili „Hotel“, šta da klijent popuni, fotografije, pitanja i odgovori, kako tražiti Google recenzije – QR kod na recepciji), Search Console + sitemap, Bing Webmaster, lista domaćih i stranih direktorijuma, ideje za još SEO stranica (Niš za vikend, smeštaj za radnike/firme u Nišu, Nišville smeštaj, smeštaj blizu Kliničkog centra – samo ako je istina).

=== 5. DIZAJN ===
- Pre rada obavezno skillovi: taste-skill (design-taste-frontend), impeccable, emil-design-eng, better-typography, better-layout, better-colors. Ukratko napiši koji pravac si izabrao.
- Cilj: izgleda kao ozbiljan butik gradski hotel, ne kao šablon. Velike fotografije, puno prostora, elegantan serif + čist sans (max 2 fonta), paleta iz fotografija objekta, tople neutralne boje + jedan akcenat.
- BEZ: mreža kartica sa 6 ikonica, gradijenata, glow-a, emoji, sve centrirano, videa u hero-u, šablonskog izgleda.
- Mobile first; na telefonu fiksna donja traka „Pozovi · Viber · Rezerviši“ (safe-area, ne prekriva tekst). Galerija sa lightboxom (swipe na telefonu, strelice/tastatura na desktopu).
- Suptilne animacije (do 300 ms), prefers-reduced-motion. Pristupačnost WCAG AA (kontrast, fokus, alt, forme sa labelama).

=== 6. NAČIN RADA ===
- PRVO napravi samo početnu stranicu (hero + tipovi soba + recenzije) u 3 dizajn pravca: predlozi/smer-a.html, smer-b.html, smer-c.html, screenshotovi 1440 i 390 px u screenshots/predlozi/. Stani i pokaži mi. Ja biram.
- Posle izbora: sve stranice SR + EN, pa kalendar, pa plaćanje sa test adapterom, pa admin.
- Na kraju: screenshotovi svih stranica 1440/390/320, provera linkova i slika, test celog toka rezervacije u test modu (uspeh i neuspeh), review-animations, break-ui, impeccable audit, Lighthouse mobilni za sve stranice, tabela | Stranica | Title | Description | Ključna reč |, SPISAK-ZA-KLIJENTA.md (sve [OD KLIJENTA] stavke na jednom mestu).
- Ništa ne objavljuj i ne povezuj pravu banku dok ti ne kažem.
