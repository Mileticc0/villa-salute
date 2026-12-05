# Projekat: redizajn sajta Vila Salute, Niš (Avella)

Odgovaraj na srpskom, latinicom. Ceo zadatak je u PROMPT.md – pročitaj ga celog pre početka.
Radi ISKLJUČIVO u ovom folderu. Ne diraj druge projekte (mojambijent, kum zlatibor, sokobanja, zlatibor apartmani...).

## Pravila agencije
- NIŠTA ne izmišljaj: cene, kvadrature, udaljenosti, telefone, recenzije, ocene, broj gostiju. Šta ne znamo → [OD KLIJENTA] + <!-- OD KLIJENTA -->. Šta je sumnjivo → <!-- POTVRDITI SA KLIJENTOM -->.
- Recenzije samo prave (iz PROMPT.md), sa imenom, zemljom i oznakom da su sa Booking.com.
- Fotografije samo ovog objekta (slike_original/). Nikakve stock slike.
- Bez znakova „AI sajta“: ljubičasti gradijenti, glow, emoji umesto ikonica, mreže kartica sa 6 ikonica, izmišljene brojke.
- Mobile first. Na telefonu ništa ne sme da prekrije tekst ili glavno dugme.
- Front je statički (HTML/CSS/JS). Backend za kalendar i plaćanje je mali PHP (radi na običnom hostingu, PHP 8+), bez frameworka i bez build koraka.
- Nikad ne stavljaj tajne ključeve (merchant key, store key, lozinke) u front ili u git – samo u api/config.php koji je van webroot-a ili zaštićen, i config.example.php sa praznim vrednostima.
- Ne objavljuj nigde i ne puštaj prava plaćanja dok Mihajlo ne kaže.

## Skillovi (globalni u C:\Users\milet\.claude\skills ili u .claude/skills ovog foldera)
- Pre: taste-skill (design-taste-frontend), impeccable, find-animation-opportunities.
- Tokom: emil-design-eng, better-typography, better-layout, better-colors, better-ui, better-accessibility, animate, choreograph, mobile-native, gestures.
- Posle: review-animations, animation-performance, break-ui, impeccable audit. Na kraju tabela | Pre | Posle | Zašto.

## Provera (radi je sam)
- Lokalno (php -S localhost:8000 da radi i api/) + Playwright.
- Screenshotovi 1440 / 390 / 320 u screenshots/.
- Bez horizontalnog skrola, bez grešaka u konzoli, nijedan pokvaren link ili slika.
