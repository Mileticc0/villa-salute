# Product

Vila Salute – gradski pansion (Booking: „Guest House Vila Salute“, 3 zvezdice) u Nišu, Dimitrija Tucovića 153. Sajt radi agencija Avella. Izvor svih činjenica: PROMPT.md (proveren sa starog sajta i Booking-a). Napisano iz brifa bez dodatnog intervjua; pretpostavke su označene kao (PRETPOSTAVKA).

## Platform
Web, statički HTML/CSS/JS; mali PHP 8 backend (kalendar, plaćanje, admin). Mobile first.

## Stack
Bez frameworka i build koraka. SQLite. SR + EN (i18n JSON za kasnije DE, BG, MK, RO).

## Users
- Domaći gosti koji traže smeštaj u Nišu (par za vikend, porodica, službeni put).
- Tranzitni putnici na Koridoru 10 (BG, RO, MK, TR, DE) kojima trebaju parking, recepcija 24/7 i kasni dolazak.
- Putnici sa aerodroma Konstantin Veliki (3 km).
- Parovi koji traže lux sobu sa đakuzijem. (PRETPOSTAVKA: lux sobe su glavni izvor prihoda.)
Gledaju uglavnom sa telefona, često u pokretu ili veče pre puta.

## Product Purpose
Direktna rezervacija bez provizije Booking-a: gost vidi sobu, slobodne datume i cenu, plaća avans karticom ili šalje upit.

## Positioning
Butik gradski pansion: 11 jedinica, 5 tipova soba, od dvokrevetne do lux sobe sa đakuzijem. Ne hotel-lanac, ne hostel. Jake strane: lux sobe sa đakuzijem, besplatan parking, recepcija 24/7, blizina aerodroma i autoputa, ljubazno osoblje (osoblje 8,8 na Booking-u).

## Operating Context
Lokalni SEO u Nišu, poređenje sa Booking-om. Banka (NestPay/Monri) pregleda sajt pre puštanja plaćanja.

## Capabilities and Constraints
Kalendar zauzetosti iz iCal-a, online avans preko hosted stranice banke, nikad unos kartice na sajtu. Ništa izmišljeno: cene sa starog sajta (POTVRDITI), sve nepoznato [OD KLIJENTA].

## Brand Commitments
- Tople neutralne boje iz fotografija + jedan akcenat; elegantan serif + čist sans (max 2 fonta).
- Bez ljubičastih gradijenata, glow-a, emoji, mreže 6 ikonica, videa u hero-u, šablona.
- Hero = samo velika fotografija + naslov + jedna rečenica + dugme.
- Stari logo (zlatna silueta nebodera) ne odgovara objektu → predlog: tekstualni logotip.

## Evidence on Hand
73 izabrane fotografije (profesionalno snimanje soba, kupatila, fasada, dvorište), prave Booking recenzije (PROMPT.md), Booking podocene.

## Product Principles
Fotografija prodaje sobu. Cena i dostupnost na jedan dodir. Istina pre utiska.

## Accessibility & Inclusion
WCAG AA, tastatura, prefers-reduced-motion, fiksna donja traka na telefonu (safe-area) koja ne prekriva sadržaj. Dvojezično SR/EN.
