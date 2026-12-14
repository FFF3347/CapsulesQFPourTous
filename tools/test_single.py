# -*- coding: utf-8 -*-
"""Contrôles du bundle tout-en-un (dist/tout-en-un.html) généré par build_single.py :
- toutes les pages embarquées en <template>, scripts embarqués en text/js-page
- routage par hash présent, aucun script/ressource externe (hors ligne file://)
- les href internes réécrits en #/... pointent vers une page embarquée
- taille raisonnable, syntaxe JS du routeur vérifiée (node --check si dispo)
"""
import glob, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
OUT = 'dist/tout-en-un.html'
fails = []


def check(name, cond):
    print(('OK  ' if cond else 'FAIL') + ' ' + name)
    if not cond:
        fails.append(name)


if not os.path.exists(OUT):
    subprocess.run([sys.executable, 'tools/build_single.py'], check=True)
s = open(OUT, encoding='utf-8').read()

pages = sorted(glob.glob('QF_capsule*.html')) + ['bilan-avance.html', 'diagnostic.html']
check('27 pages sources', len(pages) == 26)
for f in pages:
    check('template embarqué: %s' % f, ('<template id="tpl-%s">' % f) in s)
    check('script embarqué: %s' % f, ('data-page="%s"' % f) in s)
check('page home présente', 'id="home"' in s)
check('routeur hash présent', "addEventListener('hashchange'" in s)
check('aucun script externe', '<script src' not in s)
check('aucune ressource externe (img/link)', not re.search(r'(?:src|href)="https?://[^"]*\.(?:js|css|png|jpg|woff)', s))
# href internes réécrits et cibles valides
links = re.findall(r'href="#/([A-Za-z0-9_.\-]+\.html)', s)
bad = [h for h in links if ('<template id="tpl-%s">' % h) not in s and h != 'index.html']
check('tous les href #/ pointent vers une page embarquée (%d liens)' % len(links), not bad)
if bad:
    print('  cibles manquantes:', bad[:5])
check('taille < 8 Mo (%.2f Mo)' % (os.path.getsize(OUT) / 1e6), os.path.getsize(OUT) < 8e6)

# syntaxe JS du routeur + des scripts du portail
m = re.search(r'<script>\(function\(\)\{var root=document\.getElementById\(\'app\'\);([\s\S]*?)</script>', s)
if m:
    open('/tmp/_single_router.js', 'w', encoding='utf-8').write('(function(){var root=null;var home=null;' + m.group(1))
    r = subprocess.run(['node', '--check', '/tmp/_single_router.js'], capture_output=True, text=True)
    check('syntaxe JS routeur (node --check)', r.returncode == 0)

print()
if fails:
    print('ECHEC: %d contrôle(s)' % len(fails))
    sys.exit(1)
print('BUNDLE TOUT-EN-UN OK (%d pages, hors ligne, file://)' % len(pages))
