# Kalendar zauzetosti – uputstvo

Kalendar na sajtu (stranice soba i Rezervacija) pokazuje koje su noći slobodne. Podaci dolaze iz tri izvora:

1. **Booking.com (i Airbnb ako ga koriste)**: preko iCal linkova. Sajt ih preuzima najviše jednom u 15 minuta.
2. **Ručne blokade** iz admina (`/admin/`): renoviranje, lični gosti i slično.
3. **Rezervacije sa sajta**: plaćene, potvrđene i one čije je plaćanje u toku. Termin se drži 15 minuta dok gost plaća.

Noć se računa po datumu dolaska. Dan odlaska je slobodan za sledećeg gosta.
Za tip sobe sa više jedinica (lux ima 5) datum je zauzet tek kada su zauzete sve jedinice.

Dok iCal linkovi nisu uneti, kalendar radi u **DEMO režimu**. Prikazuje primer podataka sa oznakom „DEMO“ na sajtu i u konzoli, a admin to piše na vrhu.

---

## 1. Uzimanje iCal linka sa Booking-a (izvoz)

1. Prijavite se u **Booking extranet** (admin.booking.com) nalogom Vile Salute.
2. U meniju idite na **Cene i dostupnost → Sinhronizacija kalendara** (na engleskom: *Rates & Availability → Sync calendars*).
3. Izaberite sobu, pa **Izvezi kalendar** (*Export calendar*). Kopirajte link koji se završava sa `.ics`.
4. Ponovite za svaku sobu.

> **POTVRDITI na extranetu:** da li Booking daje jedan link po tipu sobe ili po svakoj sobi.
> Sajt računa da **svaki link = jedna jedinica**. Zato lux, ako Booking daje link po sobi, ima do 5 linkova.
> Ako Booking za tip sa više jedinica daje samo jedan link, javite mi, pa ćemo prilagoditi način računanja.

## 2. Upisivanje linkova u sajt

U `api/config.php`, deo `'ical'`:

```php
'ical' => [
    'lux' => ['https://ical.booking.com/v1/export?t=…', 'https://…'],   // po jedan za svaku lux sobu
    'romanticna' => ['https://…'],
    'porodicna' => ['https://…'],
    'trokrevetna' => ['https://…', 'https://…'],
    'dvokrevetna' => ['https://…', 'https://…'],
],
```

Čim je bar jedan link upisan, DEMO režim se isključuje.
Proverite rezultat na `https://vilasalute.com/api/kalendar.php?soba=lux`: u odgovoru treba da piše `"demo":false`.

**Airbnb:** *Kalendar → Dostupnost → Poveži kalendare → Izvezi kalendar*. Link dodajte u istu listu kao dodatnu jedinicu samo ako je to druga, posebna soba.
Ako je to **ista** soba kao na Booking-u, ne dodajte ga; povežite Airbnb i Booking međusobno.

## 3. Vraćanje našeg kalendara u Booking (uvoz) – da ne bude duplog izdavanja

Rezervacija napravljena na sajtu mora da zatvori termin i na Booking-u. Za to sajt pravi svoj `.ics` link za svaku sobu.

1. U `api/config.php` upišite `'ics_kljuc'`, nasumičan niz od najmanje 16 znakova. Napravite ga komandom:
   `php -r "echo bin2hex(random_bytes(16));"`
2. U adminu (`/admin/`, deo „Izvoz kalendara“) kopirajte link za sobu, na primer:
   `https://vilasalute.com/api/ics.php?soba=lux&k=…`
3. Na Booking extranetu: **Cene i dostupnost → Sinhronizacija kalendara → Uvezi kalendar** (*Import calendar*). Nalepite link i dajte mu ime „Vila Salute sajt“.
4. Ponovite za svaku sobu.

U naš `.ics` idu samo rezervacije sa sajta i ručne blokade. Ono što je stiglo sa Booking-a ne vraća se nazad, da se zauzeća ne bi vrtela u krug.

> Booking povlači uvezene kalendare na svakih nekoliko sati, ne odmah.
> Zato vlasnik dobija mejl za svaku plaćenu rezervaciju sa podsetnikom da proveri Booking.
> Ako je termin hitan, zatvorite ga na Booking-u ručno.

## 4. Ručno blokiranje

Admin → **Ručno blokiranje datuma**: izaberite sobu, prvu noć, dan odlaska i broj jedinica.
Blokada odmah važi na sajtu, a na Booking stiže preko `.ics` linka iz koraka 3.

## 5. Kako radi (za programera)

- `api/kalendar.php?soba=lux` vraća `{"soba":"lux","units":5,"free":{"2026-12-10":0},"demo":false}`. Datum kojeg nema u `free` ima sve jedinice slobodne.
- `api/kalendar.php` bez sobe vraća `{"lux":{datum:slobodno,…},…,"demo":bool}`.
- Keš iCal-a: `api/data/ical-*.json`, 15 minuta (`ical_kes_minuta`). Ako Booking ne odgovori, koristi se poslednji keš, a greška se upisuje u `api/data/dnevnik.log`.
- Front: `assets/js/kalendar.js`, bez biblioteka. Prikazuje 2 meseca na desktopu i 1 na telefonu, radi sa tastature (strelice) i na dodir.
