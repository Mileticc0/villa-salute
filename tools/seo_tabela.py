"""Ispisuje tabelu | Stranica | Title | Description | Ključna reč | (broj znakova u zagradi)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build import PATHS, url, L, ROOMS, strip
KW = {'index': ('smeštaj Niš', 'guest house Nis'), 'sobe': ('sobe Niš', 'rooms Nis'), 'lux': ('soba sa đakuzijem Niš', 'jacuzzi room Nis'),
      'romanticna': ('soba za dvoje Niš', 'double room Nis'), 'porodicna': ('porodična soba Niš', 'family room Nis'),
      'trokrevetna': ('trokrevetna soba Niš', 'triple room Nis'), 'dvokrevetna': ('jeftin smeštaj Niš', 'twin room Nis'),
      'rezervacija': ('rezervacija smeštaja Niš', 'book a room Nis'), 'cene': ('cene smeštaja Niš', 'room prices Nis'),
      'sadrzaji': ('smeštaj Niš sa parkingom', 'Nis transit stop parking'), 'galerija': ('pansion Niš', 'guest house Nis photos'),
      'lokacija': ('prenoćište Niš', 'accommodation Nis Serbia'), 'vodic': ('šta videti u Nišu', 'things to see in Nis'),
      'aerodrom': ('smeštaj blizu aerodroma Niš', 'hotel near Nis airport'), 'o-nama': ('pansion Niš', 'guest house Nis'),
      'kontakt': ('sobe za izdavanje Niš', 'accommodation Nis contact'), 'faq': ('smeštaj Niš parking', 'Nis guest house parking'),
      'dzakuzi': ('sobe sa đakuzijem Niš', 'jacuzzi room Nis'), 'porodice': ('smeštaj za porodice Niš', 'family accommodation Nis'),
      'uslovi': ('–', '–'), 'otkazivanje': ('–', '–'), 'privatnost': ('–', '–'), 'kolacici': ('–', '–')}
print('| Stranica | Title | Description | Ključna reč |\n|---|---|---|---|')
for pid in PATHS:
    if pid not in KW:
        continue
    for i, l in enumerate(('sr', 'en')):
        if pid in ROOMS:
            r = L[l]['rooms'][pid]
            t = f'{r["name"]} u Nišu – Vila Salute' if l == 'sr' else f'{r["name"]} in Niš – Vila Salute'
            d = strip(r['lead'])
        else:
            p = L[l]['pages'][pid]
            t, d = p['title'], p['description']
        print(f'| `{url(pid, l)}` | {t} ({len(t)}) | {d} ({len(d)}) | {KW[pid][i]} |')
