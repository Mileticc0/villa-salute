"""Imenuje i obrađuje slike Vile Salute.
slike_original/ ostaje netaknut; imenovane kopije idu u slike_original/imenovane/,
web verzije (webp + jpg, 800 px i puna širina do 1600 px) u assets/img/.
Pokretanje:  py tools/obradi_slike.py
"""
import os, json, shutil
from PIL import Image, ImageOps

B = 'slike_original/booking/vila-salute-%02d.jpg'
S = 'slike_original/sajt/soba-%d/%d.webp'

# (izvor, novo ime, kategorija, jedinica/napomena)
MAPA = [
  # Lux soba sa đakuzijem (jedinice 7, 8, 9, 10, 11)
  (S%(11,1), 'lux-soba-dzakuzi-01', 'lux', 'soba 11 – dnevni deo'),
  (S%(11,2), 'lux-soba-dzakuzi-02', 'lux', 'soba 11 – dnevni deo'),
  (S%(11,3), 'lux-soba-dzakuzi-03', 'lux', 'soba 11 – pogled ka kupatilu'),
  (B%1,      'lux-soba-dzakuzi-04', 'lux', 'soba 11 – spavaći deo'),
  (S%(11,4), 'lux-soba-dzakuzi-05', 'lux', 'soba 11 – krevet'),
  (S%(11,5), 'lux-soba-dzakuzi-06', 'lux', 'soba 11 – krevet'),
  (B%2,      'lux-soba-dzakuzi-07', 'lux', 'soba 11 – krevet i TV (Booking, = sajt 11/6)'),
  (B%7,      'lux-soba-dzakuzi-08', 'lux', 'soba 11 – đakuzi (Booking, = sajt 11/7)'),
  (S%(9,1),  'lux-soba-dzakuzi-09', 'lux', 'soba 9 – dnevni deo'),
  (S%(9,2),  'lux-soba-dzakuzi-10', 'lux', 'soba 9 – dnevni deo'),
  (B%3,      'lux-soba-dzakuzi-11', 'lux', 'soba 9 – krevet i TV (Booking, = sajt 9/3)'),
  (S%(9,4),  'lux-soba-dzakuzi-12', 'lux', 'soba 9 – krevet i dnevni deo'),
  (S%(9,5),  'lux-soba-dzakuzi-13', 'lux', 'soba 9 – krevet i đakuzi'),
  (S%(9,6),  'lux-soba-dzakuzi-14', 'lux', 'soba 9 – detalj kreveta'),
  (S%(9,7),  'lux-soba-dzakuzi-15', 'lux', 'soba 9 – krevet i đakuzi'),
  (S%(9,8),  'lux-soba-dzakuzi-16', 'lux', 'soba 9 – đakuzi'),
  (S%(8,1),  'lux-soba-dzakuzi-17', 'lux', 'soba 8 – dnevni deo'),
  (S%(8,2),  'lux-soba-dzakuzi-18', 'lux', 'soba 8 – dnevni deo'),
  (S%(8,3),  'lux-soba-dzakuzi-19', 'lux', 'soba 8 – krevet i đakuzi'),
  (S%(8,4),  'lux-soba-dzakuzi-20', 'lux', 'soba 8 – TV zid'),
  (S%(10,1), 'lux-soba-dzakuzi-21', 'lux', 'soba 10 – dnevni deo'),
  (S%(10,2), 'lux-soba-dzakuzi-22', 'lux', 'soba 10 – krevet'),
  (S%(10,3), 'lux-soba-dzakuzi-23', 'lux', 'soba 10 – krevet'),
  (S%(10,4), 'lux-soba-dzakuzi-24', 'lux', 'soba 10 – dnevni deo'),
  (S%(7,1),  'lux-soba-dzakuzi-25', 'lux', 'soba 7 – dnevni deo'),
  (S%(7,2),  'lux-soba-dzakuzi-26', 'lux', 'soba 7 – dnevni deo'),
  (B%5,      'lux-soba-dzakuzi-27', 'lux', 'soba 7 – krevet i đakuzi (Booking, = sajt 7/3)'),
  (S%(7,4),  'lux-soba-dzakuzi-28', 'lux', 'soba 7 – đakuzi'),
  (S%(11,8), 'lux-kupatilo-01', 'kupatilo', 'soba 11'),
  (S%(11,9), 'lux-kupatilo-02', 'kupatilo', 'soba 11'),
  (S%(9,11), 'lux-kupatilo-03', 'kupatilo', 'soba 9'),
  (S%(9,12), 'lux-kupatilo-04', 'kupatilo', 'soba 9'),
  (S%(9,13), 'lux-kupatilo-05', 'kupatilo', 'soba 9'),
  (S%(8,5),  'lux-kupatilo-06', 'kupatilo', 'soba 8'),
  (S%(8,6),  'lux-kupatilo-07', 'kupatilo', 'soba 8'),
  (S%(10,5), 'lux-kupatilo-08', 'kupatilo', 'soba 10'),
  (S%(10,6), 'lux-kupatilo-09', 'kupatilo', 'soba 10'),
  (S%(7,5),  'lux-kupatilo-10', 'kupatilo', 'soba 7'),
  # Romantična dvokrevetna (jedinica 6)
  (B%6,      'romanticna-soba-01', 'romanticna', 'soba 6 (Booking, = sajt 6/1)'),
  (S%(6,2),  'romanticna-soba-02', 'romanticna', 'soba 6'),
  # Porodična (jedinica 1)
  (B%15,     'porodicna-soba-01', 'porodicna', 'soba 1 (Booking, = sajt 1/1)'),
  (B%14,     'porodicna-soba-02', 'porodicna', 'soba 1 (Booking, = sajt 1/2)'),
  (B%12,     'porodicna-soba-03', 'porodicna', 'soba 1 (Booking, = sajt 1/3)'),
  (B%13,     'porodicna-kupatilo-01', 'kupatilo', 'soba 1 (Booking, = sajt 1/4)'),
  (S%(1,5),  'porodicna-kupatilo-02', 'kupatilo', 'soba 1'),
  # Trokrevetna (jedinice 4, 5)
  (B%9,      'trokrevetna-soba-01', 'trokrevetna', 'soba 4 (Booking, = sajt 4/1)'),
  (B%8,      'trokrevetna-soba-02', 'trokrevetna', 'soba 4 (Booking, = sajt 4/2)'),
  (S%(5,1),  'trokrevetna-soba-03', 'trokrevetna', 'soba 5'),
  (S%(5,2),  'trokrevetna-soba-04', 'trokrevetna', 'soba 5'),
  (B%11,     'trokrevetna-kupatilo-01', 'kupatilo', 'soba 4 (Booking, = sajt 4/3)'),
  (B%10,     'trokrevetna-kupatilo-02', 'kupatilo', 'soba 4 (Booking, = sajt 4/4)'),
  (S%(5,3),  'trokrevetna-kupatilo-03', 'kupatilo', 'soba 5'),
  (S%(5,4),  'trokrevetna-kupatilo-04', 'kupatilo', 'soba 5'),
  # Dvokrevetna twin (jedinice 2, 3)
  (S%(2,1),  'dvokrevetna-soba-01', 'dvokrevetna', 'soba 2'),
  (S%(2,2),  'dvokrevetna-soba-02', 'dvokrevetna', 'soba 2'),
  (S%(2,3),  'dvokrevetna-soba-03', 'dvokrevetna', 'soba 2 – radni sto i ulaz'),
  (S%(3,1),  'dvokrevetna-soba-04', 'dvokrevetna', 'soba 3'),
  (S%(3,2),  'dvokrevetna-soba-05', 'dvokrevetna', 'soba 3'),
  (S%(3,3),  'dvokrevetna-soba-06', 'dvokrevetna', 'soba 3'),
  (S%(2,4),  'dvokrevetna-kupatilo-01', 'kupatilo', 'soba 2'),
  (S%(2,5),  'dvokrevetna-kupatilo-02', 'kupatilo', 'soba 2'),
  (S%(3,4),  'dvokrevetna-kupatilo-03', 'kupatilo', 'soba 3'),
  (S%(3,5),  'dvokrevetna-kupatilo-04', 'kupatilo', 'soba 3'),
  (S%(3,6),  'dvokrevetna-kupatilo-05', 'kupatilo', 'soba 3'),
  # Objekat
  (B%16,     'zgrada-spolja-1', 'objekat', 'fasada noću, natpis Vila Salute'),
  (B%27,     'zgrada-spolja-2', 'objekat', 'ulaz uveče'),
  (B%20,     'zgrada-spolja-3', 'objekat', 'fasada danju, suncobran'),
  (B%28,     'dvoriste-1', 'objekat', 'popločano dvorište sa zelenilom'),
  (B%35,     'recepcija-1', 'objekat', 'prijemni prostor – frižider, aparat za kafu'),
  (S%(9,9),  'ulaz-hodnik-1', 'objekat', 'ulazni hol i stepenice'),
  (S%(9,10), 'stepeniste-1', 'objekat', 'stepenište'),
  (B%26,     'detalj-orhideja-1', 'objekat', 'detalj, pogled kroz prozor'),
  (B%30,     'detalj-vrata-1', 'objekat', 'detalj vrata sobe'),
]

IZBACENE = {
  4: 'stilizovana fotografija sa modelom, jako plavo LED svetlo',
  17: 'starija fotografija lux sobe, slabiji kvalitet od novog snimanja',
  18: 'starija fotografija, soba nije sigurno prepoznata',
  19: 'starije kupatilo, nije sigurno koje sobe',
  21: 'soba sa cvetnom tapetom – nije sigurno koja (možda romantična) → POTVRDITI',
  22: 'isto kao 21 → POTVRDITI',
  23: 'isto kao 21 (vidi se izlaz na balkon) → POTVRDITI',
  24: 'starije kupatilo, nije sigurno koje sobe',
  25: 'starija fotografija dvokrevetne sobe, slabiji kvalitet',
  29: 'stilizovana fotografija sa modelom',
  31: 'plavo LED svetlo, nerealne boje', 32: 'plavo LED svetlo', 38: 'plavo LED svetlo', 39: 'plavo LED svetlo',
  33: 'soba sa slikom broda – nije prepoznata → POTVRDITI', 34: 'isto kao 33',
  36: 'starija fotografija lux sobe', 37: 'starija fotografija lux sobe',
  40: 'stara fotografija đakuzija, nizak kvalitet', 41: 'stara fotografija, nizak kvalitet',
  42: 'stara fotografija, nizak kvalitet', 43: 'crno-bela, nizak kvalitet',
  44: 'hrana – doručak nije potvrđen kao usluga', 45: 'hrana – doručak nije potvrđen kao usluga',
}

def obradi_sve():
    os.makedirs('slike_original/imenovane', exist_ok=True)
    os.makedirs('assets/img', exist_ok=True)
    manifest = {}
    for src, ime, kat, nap in MAPA:
        ext = os.path.splitext(src)[1]
        shutil.copy2(src, f'slike_original/imenovane/{ime}{ext}')
        im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
        w, h = im.size
        widths = sorted({min(800, w), min(1600, w)})
        for tw in widths:
            th = round(h * tw / w)
            r = im if tw == w else im.resize((tw, th), Image.LANCZOS)
            r.save(f'assets/img/{ime}-{tw}.webp', 'WEBP', quality=78, method=6)
            r.save(f'assets/img/{ime}-{tw}.jpg', 'JPEG', quality=80, optimize=True, progressive=True)
        manifest[ime] = {'kat': kat, 'napomena': nap, 'izvor': src, 'w': w, 'h': h, 'sirine': widths}

    json.dump(manifest, open('assets/img/manifest.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open('slike_original/IZBOR-SLIKA.md', 'w', encoding='utf-8') as f:
        f.write('# Izbor i imenovanje slika\n\nOriginali su netaknuti. Imenovane kopije: `imenovane/`. Web verzije: `assets/img/`.\n\n')
        f.write('| Novo ime | Kategorija | Izvor | Napomena |\n|---|---|---|---|\n')
        for k, v in manifest.items():
            f.write(f"| {k} | {v['kat']} | {v['izvor'].replace('slike_original/','')} | {v['napomena']} |\n")
        f.write('\n## Izbačene Booking slike\n\nDuplikati sa starim sajtom (Booking 02, 03, 05–15) korišćeni su u Booking verziji jer je veća rezolucija (1280 px), a verzija sa sajta je preskočena.\n\n| Booking slika | Razlog |\n|---|---|\n')
        for n, r in IZBACENE.items():
            f.write(f'| vila-salute-{n:02d}.jpg | {r} |\n')
    print(len(manifest), 'slika gotovo')


# ── Hero: posebna obrada (veći kvalitet, blago izoštravanje) ──
# Pokretanje samo ovog dela:  py tools/obradi_slike.py hero
from PIL import ImageFilter
HERO = [('slike_original/booking/vila-salute-03.jpg', 'hero-lux-soba', 'lux', 'soba 9 – hero (Booking, = sajt 9/3), q90 + izoštravanje'),
        ('slike_original/sajt/soba-11/2.webp', 'hero-lux-dnevni', 'lux', 'soba 11 – dnevni deo, hero kandidat, q90 + izoštravanje')]
def obradi_hero():
    man = json.load(open('assets/img/manifest.json', encoding='utf-8'))
    for src, ime, kat, nap in HERO:
        im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
        w, h = im.size
        for tw in sorted({min(800, w), w}):
            r = im if tw == w else im.resize((tw, round(h * tw / w)), Image.LANCZOS)
            r = r.filter(ImageFilter.UnsharpMask(radius=1.1, percent=45, threshold=2))
            r.save(f'assets/img/{ime}-{tw}.webp', 'WEBP', quality=90, method=6)
            r.save(f'assets/img/{ime}-{tw}.jpg', 'JPEG', quality=88, optimize=True, progressive=True)
        man[ime] = {'kat': kat, 'napomena': nap, 'izvor': src, 'w': w, 'h': h, 'sirine': sorted({min(800, w), w})}
    json.dump(man, open('assets/img/manifest.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


# ── Fotografije veće rezolucije (1535 px) koje je Mihajlo poslao 5. 12. 2026. ──
# Pokretanje samo ovog dela:  py tools/obradi_slike.py hd
HD = 'slike_original/sajt-hd/%s.webp'
HD_MAPA = [(HD % 'lux-dnevni', 'hero-lux-dnevni', 'lux', 'lux soba – dnevni deo, hero (veća rezolucija od klijenta)'),
           (HD % 'lux-krevet-dzakuzi', 'lux-soba-dzakuzi-hd', 'lux', 'lux soba – krevet i đakuzi (veća rezolucija od klijenta)'),
           (HD % 'romanticna', 'romanticna-soba-hd', 'romanticna', 'romantična soba, cvetna tapeta (veća rezolucija od klijenta)'),
           (HD % 'porodicna', 'porodicna-soba-hd', 'porodicna', 'porodična soba (veća rezolucija od klijenta)'),
           (HD % 'trokrevetna', 'trokrevetna-soba-hd', 'trokrevetna', 'trokrevetna soba (veća rezolucija od klijenta)'),
           (HD % 'dvokrevetna', 'dvokrevetna-soba-hd', 'dvokrevetna', 'dvokrevetna soba (veća rezolucija od klijenta)')]
def obradi_hd():
    man = json.load(open('assets/img/manifest.json', encoding='utf-8'))
    for src, ime, kat, nap in HD_MAPA:
        im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
        w, h = im.size
        widths = sorted({min(800, w), min(1024, w), w})
        for f in os.listdir('assets/img'):          # stare veličine istog imena
            if f.startswith(ime + '-') and f.split('-')[-1].split('.')[0].isdigit():
                os.remove(os.path.join('assets/img', f))
        for tw in widths:
            r = im if tw == w else im.resize((tw, round(h * tw / w)), Image.LANCZOS)
            r.save(f'assets/img/{ime}-{tw}.webp', 'WEBP', quality=84, method=6)
            r.save(f'assets/img/{ime}-{tw}.jpg', 'JPEG', quality=84, optimize=True, progressive=True)
        man[ime] = {'kat': kat, 'napomena': nap, 'izvor': src, 'w': w, 'h': h, 'sirine': widths}
    json.dump(man, open('assets/img/manifest.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(HD_MAPA), 'HD slika gotovo')


if __name__ == '__main__':
    import sys
    arg = sys.argv[1] if len(sys.argv) > 1 else ''
    if arg == 'hd':
        obradi_hd()
    else:
        if arg != 'hero':
            obradi_sve()
        obradi_hero()
        obradi_hd()
