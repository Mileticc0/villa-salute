# SEO plan – Vila Salute, Niš

Šta je urađeno na sajtu i šta Mihajlo i klijent rade van sajta.
Ništa ovde nije garancija pozicije; to su koraci koji najviše utiču na lokalnu pretragu.

## 1. Urađeno na sajtu

- Sajt postoji na 6 jezika: srpski i engleski (sve stranice), nemački, bugarski, makedonski i rumunski (18 glavnih stranica svaki: početna, sobe, 5 soba, rezervacija, cene, sadržaji, galerija, lokacija, vodič, aerodrom, o nama, kontakt, česta pitanja). Pravne stranice i stranice posle plaćanja na novim jezicima vode na englesku verziju (link nosi oznaku „(EN)“).
  - Prevode DE/BG/MK/RO je radio Claude; pre objave ih treba da pregleda izvorni govornik.
  - Fontovi Instrument Serif i Geist nemaju ćirilicu, pa BG i MK koriste Georgia i sistemski font. Ako želimo isti izgled i na ćirilici, treba skinuti ćirilični font (npr. sa Google Fonts) – tražiti dozvolu.
- Svaka stranica ima:
  - jedinstven title (do ~60 znakova) i description (do ~155);
  - jedan h1;
  - canonical;
  - hreflang za svaki jezik na kome stranica postoji + `x-default` (srpski);
  - Open Graph i Twitter karticu sa pravom fotografijom.
- JSON-LD (strukturirani podaci za Google):
  - `WebSite` + `Organization` + `LodgingBusiness` na početnoj (adresa, telefon, email, slike, `priceRange`, `checkoutTime`, sadržaji, jezici, kartice);
  - `HotelRoom` za svaku sobu (broj osoba, kreveti, oprema) i `Offer` sa cenom po noći u evrima (`UnitPriceSpecification`, cene sa starog sajta – POTVRDITI);
  - `FAQPage` (samo pitanja sa potvrđenim odgovorom);
  - `BreadcrumbList` na svim stranicama;
  - `TouristAttraction` lista u vodiču.
  - **Bez** ocena (`aggregateRating`), jer Google to ne dozvoljava za sopstvene recenzije.
  - `geo` koordinate iz OpenStreetMap-a (Dimitrija Tucovića 153) – klijent treba da potvrdi da je oznaka na kući.
  - **Nedostaje** `checkinTime`. Dodaje se kad klijent javi vreme prijave.
- `sitemap.xml` sa hreflang parovima za svih 6 jezika i mapom slika (`image:image`, najveća verzija svake fotografije sa stranice), i `robots.txt` (admin/ i api/ zabranjeni).
- Lokalne stranice (SR + EN): **Sobe sa đakuzijem u Nišu** i **Smeštaj za porodice u Nišu**, samo sa proverenim podacima; linkovane iz futera.
- `.htaccess`:
  - `/index.html` → `/`;
  - stare putanje slika `/rooms/…` → `/sobe.html`;
  - engleska 404.
  - Stari sajt je imao samo jednu stranicu sa sidrima (#rooms, #about…). Sidra ne stižu do servera, pa za njih ne treba preusmerenje.
  - Stare jezičke putanje (/de, /en…) su vraćale 404 i nisu indeksirane.
- Interno linkovanje: vodič i stranica za aerodrom vode na sobe, a sobe na rezervaciju, sa opisnim tekstom linkova.
- Brzina:
  - fontovi su lokalni (preload + swap);
  - slike su WebP + JPG sa `srcset`, širinom i visinom (bez pomeranja sadržaja), lazy loading;
  - nema biblioteka.
  - Lighthouse proveriti na hostingu sa HTTPS-om.

## 2. Google Business Profile (najvažnije za lokalnu pretragu)

1. Proveriti postoji li već profil (pretraga „Vila Salute Niš“ na Google mapama). Ako postoji, klijent preuzima vlasništvo („Claim this business“).
2. **Kategorija:** glavna „Pansion“ (*Guest house*), dodatna „Hotel“ samo ako odgovara.
3. **Popuniti:**
   - naziv tačno „Vila Salute“ (bez dodatnih reči);
   - adresa Dimitrija Tucovića 153; tačna pozicija čiode na mapi;
   - telefon +381 18 262 490 i sajt `https://vilasalute.com`;
   - link za rezervaciju `https://vilasalute.com/rezervacija.html`;
   - radno vreme recepcije 24 h;
   - vreme prijave i odjave;
   - sadržaji: parking, WiFi, klima, đakuzi.
4. **Fotografije:** bar 20 (spolja danju i noću, ulaz, svaka soba, kupatila, dvorište). Iste fotografije kao na sajtu; nove dodavati jednom mesečno.
5. **Pitanja i odgovori:** klijent sam postavi i odgovori na 5–6 čestih pitanja (parking, recepcija noću, aerodrom, đakuzi, kartice). Tekstovi su u `i18n/sr.json` → `faq`.
6. **Recenzije na Google-u:**
   - Na recepciji staviti mali štampani QR kod. Link se dobija u profilu: „Zatraži recenzije“ / *Ask for reviews*.
   - Gostu pri odjavi kratko reći „bilo bi nam drago da napišete utisak“.
   - **Ne nuditi popust ili poklon za recenziju** (krši pravila Google-a).
   - Na svaku recenziju odgovoriti, i na lošu, mirno i konkretno.
7. Objave (*Posts*) jednom mesečno, na primer: Nišville i Filmski susreti, kad su potvrđeni datumi.

## 3. Search Console i Bing

1. **Google Search Console:** dodati property `https://vilasalute.com` (DNS potvrda kod registra domena).
   Zatim *Sitemaps* → `sitemap.xml`. Posle 2–3 nedelje proveriti *Pages* (indeksirane stranice) i *Performance* (upiti).
2. **Bing Webmaster Tools:** opcija „Import from Google Search Console“, pa sitemap.
3. **Apple Business Connect** (businessconnect.apple.com): isti podaci kao Google profil. Pojavljuje se u Apple Mapama na iPhone-u.

## 4. Direktorijumi i profili

Isti naziv, adresa i telefon (NAP) svuda, tačno kao na sajtu. Pre upisa proveriti da je servis i dalje aktivan.

- **Strani:**
  - Booking.com (postoji)
  - Google Business Profile
  - Apple Business Connect
  - Bing Places
  - TripAdvisor
  - Airbnb (ako žele)
  - Expedia / Hotels.com
  - Trip.com
  - Agoda
  - Facebook stranica i Instagram profil (link ka sajtu u opisu)
- **Domaći:**
  - Turistička organizacija Niša (visitnis.com): zatražiti upis u listu smeštaja
  - Turistička organizacija Srbije (serbia.travel)
  - lokalni poslovni imenici i portali za smeštaj u Srbiji (izabrati 3–4 najposećenija; proveriti pre upisa)

## 5. Ideje za nove stranice (samo ako je istina)

| Stranica | Uslov |
|---|---|
| Niš za vikend – plan za 2 dana | – (sadržaj iz vodiča) |
| Smeštaj za radnike i firme u Nišu | ako primaju ekipe, izdaju račun firmi, imaju mesta za kombi |
| Smeštaj za Nišville / Filmske susrete | svake godine sa tačnim datumima festivala |
| Smeštaj blizu Kliničkog centra Niš | samo ako je udaljenost proverena i realna |
| Sobe sa đakuzijem / Smeštaj za porodice na DE, BG, MK, RO | kad izvorni govornici pregledaju prevode |

## 6. Title / Description / ključna reč po stranici

Broj u zagradi je broj znakova. Generiše se komandom `py tools/seo_tabela.py`.

| Stranica | Title | Description | Ključna reč |
|---|---|---|---|
| `/` | Smeštaj u Nišu sa parkingom – Vila Salute | Sobe i đakuzi (57) | Pansion Vila Salute u Nišu: 11 soba, lux sobe sa đakuzijem, besplatan parking, recepcija 24/7 i aerodrom na 3 km. Rezervišite direktno. (135) | smeštaj Niš |
| `/en/` | Guest House in Niš, Serbia with Parking – Vila Salute (53) | Vila Salute guest house in Niš: 11 rooms, lux rooms with jacuzzi, free parking, 24/7 reception, 3 km from Niš Airport. Book direct. (131) | guest house Nis |
| `/sobe.html` | Sobe u Nišu – đakuzi, porodična, dvokrevetna | Vila Salute (58) | Pet tipova soba u Vili Salute u Nišu: lux soba sa đakuzijem, romantična, porodična za 5, trokrevetna i dvokrevetna. Cene od 28 € po noćenju. (140) | sobe Niš |
| `/en/rooms.html` | Rooms in Niš – Jacuzzi, Family, Twin | Vila Salute (50) | Five room types at Vila Salute in Niš: lux room with jacuzzi, romantic, family room for 5, triple and twin. Prices from €28 per night. (134) | rooms Nis |
| `/sobe/lux-soba-dzakuzi.html` | Lux soba sa đakuzijem u Nišu – Vila Salute (42) | Đakuzi u sobi, king-size krevet i dnevni deo sa sofom. Pet ovakvih soba, svaka uređena malo drugačije. (102) | soba sa đakuzijem Niš |
| `/en/rooms/lux-jacuzzi-room.html` | Lux room with jacuzzi in Niš – Vila Salute (42) | A jacuzzi in the room, a king-size bed and a living area with a sofa. Five rooms like this, each furnished a little differently. (128) | jacuzzi room Nis |
| `/sobe/romanticna-soba.html` | Romantična dvokrevetna soba u Nišu – Vila Salute (48) | Soba za dvoje sa queen krevetom, tapetom sa cvetnim motivom i izlazom na balkon. (80) | soba za dvoje Niš |
| `/en/rooms/romantic-room.html` | Romantic double room in Niš – Vila Salute (41) | A room for two with a queen bed, floral wallpaper and a balcony. (64) | double room Nis |
| `/sobe/porodicna-soba.html` | Porodična soba u Nišu – Vila Salute (35) | Pet kreveta u jednoj sobi i sopstveno kupatilo. Za porodicu, prijatelje ili radnu ekipu na putu. (96) | porodična soba Niš |
| `/en/rooms/family-room.html` | Family room in Niš – Vila Salute (32) | Five beds in one room and a private bathroom. For a family, friends or a work crew on the road. (95) | family room Nis |
| `/sobe/trokrevetna-soba.html` | Trokrevetna soba u Nišu – Vila Salute (37) | Bračni i singl krevet, sopstveno kupatilo i klima. Za troje, ili za dvoje kojima treba više mesta. (98) | trokrevetna soba Niš |
| `/en/rooms/triple-room.html` | Triple room in Niš – Vila Salute (32) | A double and a single bed, a private bathroom and air conditioning. For three, or for two who want more space. (110) | triple room Nis |
| `/sobe/dvokrevetna-soba.html` | Dvokrevetna soba u Nišu – Vila Salute (37) | Dva odvojena kreveta, radni sto i sopstveno kupatilo. Najpovoljnija soba u Vili Salute. (87) | jeftin smeštaj Niš |
| `/en/rooms/twin-room.html` | Twin room in Niš – Vila Salute (30) | Two single beds, a desk and a private bathroom. The most affordable room at Vila Salute. (88) | twin room Nis |
| `/rezervacija.html` | Rezervacija sobe u Nišu – direktno | Vila Salute (48) | Izaberite sobu i datume u kalendaru, vidite ukupnu cenu i rezervišite Vilu Salute u Nišu direktno: avans karticom ili upit bez plaćanja. (136) | rezervacija smeštaja Niš |
| `/en/booking.html` | Book a Room in Niš – Vila Salute | Direct Booking (49) | Choose a room and dates in the calendar, see the total price and book Vila Salute in Niš directly: card deposit or an enquiry without payment. (142) | book a room Nis |
| `/cene.html` | Cene smeštaja u Nišu i uslovi boravka | Vila Salute (51) | Cenovnik soba Vile Salute u Nišu po noćenju, prijava i odjava, deca, ljubimci, avans, otkazivanje i načini plaćanja. (116) | cene smeštaja Niš |
| `/en/prices.html` | Room Prices in Niš and House Policies | Vila Salute (51) | Vila Salute room prices per night, check-in and check-out, children, pets, deposit, cancellation and payment methods. (117) | room prices Nis |
| `/sadrzaji.html` | Sadržaji – parking, recepcija 24/7, WiFi | Vila Salute Niš (58) | Besplatan privatni parking, recepcija 24/7, brzi WiFi, bar, dvorište sa suncobranima, čuvanje prtljaga i izleti u Vili Salute u Nišu. (133) | smeštaj Niš sa parkingom |
| `/en/amenities.html` | Amenities – Parking, 24/7 Reception, WiFi | Vila Salute Niš (59) | Free private parking, 24/7 reception, fast WiFi, a bar, a courtyard with parasols, luggage storage and day trips at Vila Salute in Niš. (135) | Nis transit stop parking |
| `/galerija.html` | Galerija – sobe, kupatila i dvorište | Vila Salute Niš (54) | Fotografije Vile Salute u Nišu: lux sobe sa đakuzijem, porodična, trokrevetna i dvokrevetna soba, kupatila, dvorište i objekat. (127) | pansion Niš |
| `/en/gallery.html` | Gallery – Rooms, Bathrooms and Courtyard | Vila Salute Niš (58) | Photos of Vila Salute in Niš: lux rooms with jacuzzi, family, triple and twin rooms, bathrooms, the courtyard and the house. (124) | guest house Nis photos |
| `/lokacija.html` | Kako do nas – Dimitrija Tucovića 153, Niš | Vila Salute (55) | Vila Salute je u Nišu, Dimitrija Tucovića 153, 3 km od aerodroma Konstantin Veliki, blizu autoputa. Mapa i uputstva za dolazak. (127) | prenoćište Niš |
| `/en/location.html` | Getting Here – Dimitrija Tucovića 153, Niš | Vila Salute (56) | Vila Salute is at Dimitrija Tucovića 153, Niš, 3 km from Constantine the Great Airport and close to the motorway. Map and directions. (133) | accommodation Nis Serbia |
| `/nis-vodic.html` | Šta videti u Nišu – vodič za goste | Vila Salute (48) | Niška tvrđava, Ćele kula, Medijana, Kazandžijsko sokače, Bubanj, Logor Crveni krst, Niška Banja, Sićevačka klisura, Nišville i Filmski susreti. (143) | šta videti u Nišu |
| `/en/nis-guide.html` | Things to See in Niš, Serbia – Guest Guide | Vila Salute (56) | Niš Fortress, Skull Tower, Mediana, Kazandžijsko sokače, Bubanj, Red Cross camp, Niška Banja, Sićevo Gorge, Nišville and the Film Festival. (139) | things to see in Nis |
| `/smestaj-blizu-aerodroma-nis.html` | Smeštaj blizu aerodroma Niš – 3 km, parking, recepcija 24/7 (59) | Vila Salute je 3 km od aerodroma Konstantin Veliki u Nišu: recepcija 24/7 za kasne dolaske, besplatan parking, sobe za tranzit na Koridoru 10. (142) | smeštaj blizu aerodroma Niš |
| `/en/accommodation-near-nis-airport.html` | Hotel near Niš Airport – 3 km, Parking, 24/7 Reception (54) | Vila Salute is 3 km from Niš Constantine the Great Airport: 24/7 reception for late arrivals, free parking, rooms for a transit stop on Corridor 10. (148) | hotel near Nis airport |
| `/o-nama.html` | O nama – Vila Salute, pansion u Nišu (36) | Vila Salute je porodični pansion u Nišu sa 11 soba i recepcijom 24/7. Upoznajte kuću i domaćine. (96) | pansion Niš |
| `/en/about.html` | About Us – Vila Salute Guest House in Niš (41) | Vila Salute is a guest house in Niš, Serbia, with 11 rooms and a 24/7 reception. Meet the house and your hosts. (111) | guest house Nis |
| `/kontakt.html` | Kontakt – telefon, Viber, WhatsApp | Vila Salute Niš (52) | Pozovite Vilu Salute u Nišu na +381 18 262 490 ili +381 65 940 0200 (Viber, WhatsApp), pišite na vilasalutelux@gmail.com ili pošaljite upit. (140) | sobe za izdavanje Niš |
| `/en/contact.html` | Contact – Phone, Viber, WhatsApp | Vila Salute Niš (50) | Call Vila Salute in Niš on +381 18 262 490 or +381 65 940 0200 (Viber, WhatsApp), email vilasalutelux@gmail.com or send an enquiry. (131) | accommodation Nis contact |
| `/cesta-pitanja.html` | Česta pitanja – parking, prijava, đakuzi | Vila Salute Niš (58) | Odgovori na najčešća pitanja o Vili Salute u Nišu: parking, recepcija, odjava, đakuzi, WiFi, plaćanje karticom, jezici i udaljenost od aerodroma. (145) | smeštaj Niš parking |
| `/en/faq.html` | FAQ – Parking, Check-in, Jacuzzi | Vila Salute Niš (50) | Answers to common questions about Vila Salute in Niš: parking, reception, check-out, jacuzzi, WiFi, card payments, languages and distance to the airport. (153) | Nis guest house parking |
| `/sobe-sa-dzakuzijem-nis.html` | Sobe sa đakuzijem u Nišu – lux sobe | Vila Salute (49) | Pet lux soba sa đakuzijem u sobi, king-size krevetom i dnevnim delom u Vili Salute u Nišu. Besplatan parking, recepcija 24/7. Od 50 € po noći. (142) | sobe sa đakuzijem Niš |
| `/en/rooms-with-jacuzzi-nis.html` | Rooms with a Jacuzzi in Niš, Serbia – Lux Rooms | Vila Salute (61) | Five lux rooms with a Jacuzzi in the room, a king-size bed and a living area at Vila Salute in Niš. Free parking, 24/7 reception. From €50 a night. (147) | jacuzzi room Nis |
| `/smestaj-za-porodice-nis.html` | Smeštaj za porodice u Nišu – soba za 5, parking | Vila Salute (61) | Porodična soba za pet osoba i trokrevetne sobe u Vili Salute u Nišu: sopstveno kupatilo, besplatan parking, recepcija 24/7. Od 33 € po noći. (140) | smeštaj za porodice Niš |
| `/en/family-accommodation-nis.html` | Family Accommodation in Niš – Room for 5, Parking | Vila Salute (63) | A family room for five and triple rooms at Vila Salute in Niš: private bathroom, free parking, 24/7 reception. From €33 a night. (128) | family accommodation Nis |
| `/uslovi-kupovine.html` | Uslovi kupovine – Vila Salute, Niš (34) | Uslovi online rezervacije i plaćanja u Vili Salute u Nišu: podaci o trgovcu, cene, plaćanje karticom, konverzija valuta i zaštita podataka o kartici. (149) | – |
| `/en/terms-of-purchase.html` | Terms of Purchase – Vila Salute, Niš (36) | Terms of online booking and payment at Vila Salute in Niš: merchant details, prices, card payment, currency conversion and card data protection. (144) | – |
| `/otkazivanje-i-povracaj.html` | Otkazivanje i povraćaj novca – Vila Salute, Niš (47) | Kako se otkazuje rezervacija u Vili Salute u Nišu, rokovi, povraćaj avansa na platnu karticu i šta važi kod nedolaska. (118) | – |
| `/en/cancellation-and-refund.html` | Cancellation and Refunds – Vila Salute, Niš (43) | How to cancel a booking at Vila Salute in Niš, deadlines, refunds of the card deposit and what applies in case of no-show. (122) | – |
| `/privatnost.html` | Politika privatnosti – Vila Salute, Niš (39) | Koje lične podatke Vila Salute prikuplja pri rezervaciji i upitu, zašto, koliko dugo ih čuva i koja su vaša prava po Zakonu o zaštiti podataka o ličnosti. (154) | – |
| `/en/privacy.html` | Privacy Policy – Vila Salute, Niš (33) | What personal data Vila Salute collects for bookings and enquiries, why, how long it is kept and your rights under the Serbian Personal Data Protection Act. (156) | – |
| `/kolacici.html` | Kolačići – Vila Salute, Niš (27) | Sajt Vile Salute koristi samo neophodne kolačiće za rezervaciju. Bez analitike i reklamnih kolačića. (100) | – |
| `/en/cookies.html` | Cookies – Vila Salute, Niš (26) | The Vila Salute website uses only cookies necessary for booking. No analytics and no advertising cookies. (105) | – |
