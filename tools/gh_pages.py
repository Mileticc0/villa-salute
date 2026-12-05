"""Pravi kopiju sajta za GitHub Pages (https://<nalog>.github.io/villa-salute/) u zadatom folderu.
Putanje koje počinju sa „/“ dobijaju prefiks /villa-salute/. Stranice dobijaju noindex,
da Google ne indeksira probnu kopiju umesto pravog domena. PHP deo (api/, admin/) se ne kopira.
Upotreba: py tools/gh_pages.py <izlazni_folder>"""
import os, re, sys, shutil, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.abspath(sys.argv[1])
PREFIX = '/villa-salute/'
SKIP_DIRS = ('api/', 'admin/', 'tools/', 'i18n/', 'predlozi/', '.claude/', '.impeccable/')
SKIP_EXT = ('.md', '.py', '.php')

files = subprocess.run(['git', 'ls-files'], cwd=ROOT, capture_output=True, text=True, encoding='utf-8').stdout.split('\n')
files = [f for f in files if f and not f.startswith(SKIP_DIRS) and not f.endswith(SKIP_EXT) and os.path.basename(f) not in ('.htaccess', '.gitignore', 'robots.txt', 'sitemap.xml')]

# samo stvarne putanje sajta: /assets/, /api/, jezički folderi, /sobe/, /<ime>.html i href="/"
RX = re.compile(r'''(?<=["'(=,])/(?=(?:assets|api|en|de|bg|mk|ro|sobe)/|[a-z0-9\-]+\.html|[a-z]{2}/?["'?#]|\?)|(?<=href=")/(?=")''')
RX_SRCSET = re.compile(r'(?<=, )/(?=assets/)')

if os.path.isdir(OUT):
    for x in os.listdir(OUT):
        if x != '.git':
            p = os.path.join(OUT, x)
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
os.makedirs(OUT, exist_ok=True)

for f in files:
    src, dst = os.path.join(ROOT, f), os.path.join(OUT, f)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if f.endswith(('.html', '.css', '.js')):
        s = open(src, encoding='utf-8').read()
        s = RX_SRCSET.sub(PREFIX, RX.sub(PREFIX, s))
        if f.endswith('.html'):
            s = s.replace('<head>', '<head>\n<meta name="robots" content="noindex, nofollow">', 1)
        open(dst, 'w', encoding='utf-8', newline='\n').write(s)
    else:
        shutil.copy2(src, dst)

open(os.path.join(OUT, '.nojekyll'), 'w').close()
print(f'ok: {len(files)} fajlova → {OUT}')
