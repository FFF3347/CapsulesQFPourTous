# -*- coding: utf-8 -*-
"""Tests de non-régression du projet « La QF pour tous ».

Vérifie : syntaxe JS (node --check), présence des 24 capsules, liens internes,
absence de dépendances externes requises à l'exécution (hors liens Sources),
absence de tracking, intégrité du ZIP, cohérence ZIP/dépôt.
Usage : python3 tests/run_tests.py  (depuis la racine du dépôt ; nécessite node)
"""
import re, glob, os, subprocess, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
fails = []

def check(name, cond, detail=""):
    print(("OK  " if cond else "FAIL") + " " + name + ((" — " + detail) if detail and not cond else ""))
    if not cond:
        fails.append(name)

html_files = sorted(glob.glob('*.html'))
check("24 capsules + portail présents", len([f for f in html_files if f.startswith('QF_capsule')]) == 24 and 'index.html' in html_files,
      str(len(html_files)))

# 1. syntaxe JS
for f in html_files:
    s = open(f, encoding='utf-8').read()
    for i, sc in enumerate(re.findall(r'(?s)<script>(.*?)</script>', s)):
        p = '/tmp/qf_test_%s_%d.js' % (f, i)
        open(p, 'w', encoding='utf-8').write(sc)
        r = subprocess.run(['node', '--check', p], capture_output=True, text=True)
        check("JS syntaxe %s" % f, r.returncode == 0, r.stderr[:200])

# 2. liens internes
for f in html_files:
    s = open(f, encoding='utf-8').read()
    for href in re.findall(r'href="([^"#]+\.html)"', s):
        if href.startswith(('http://', 'https://')):
            continue  # lien externe (écran Sources) : non requis hors ligne
        check("lien %s -> %s" % (f, href), os.path.exists(href))

# 3. pas de dépendance externe requise (script src, fetch, import) hors liens Sources
for f in html_files:
    s = open(f, encoding='utf-8').read()
    body = re.sub(r'(?s)<ul class="links">.*?</ul>', '', s)  # liens sources autorisés
    check("pas de script externe %s" % f, '<script src' not in body and 'fetch(' not in body and 'import(' not in body)
    check("pas de tracking %s" % f, 'gtag' not in body and 'analytics' not in body.lower())

# 4. pas d'échappements \uXXXX littéraux hors <script> (bug d'affichage des accents)
for f in html_files:
    s = open(f, encoding='utf-8').read()
    hors = re.sub(r'(?s)<script>.*?</script>', '', s)
    check("accents affichés %s" % f, not re.search(r'\\u[0-9a-fA-F]{4}', hors))

# 5. ZIP : intégrité + contenu
zpath = 'dist/CapsulesQFPourTous.zip'
check("ZIP présent", os.path.exists(zpath))
if os.path.exists(zpath):
    with zipfile.ZipFile(zpath) as z:
        check("ZIP intègre", z.testzip() is None)
        names = z.namelist()
        check("ZIP contient 24 capsules + portail + LISEZMOI",
              sum(1 for n in names if n.startswith('QF_capsule')) == 24 and 'index.html' in names and 'LISEZMOI.txt' in names)
        check("ZIP à jour (taille index identique)", any(n == 'index.html' for n in names) and
              z.getinfo('index.html').file_size == os.path.getsize('index.html'))

print()
if fails:
    print("ECHEC: %d test(s) en échec" % len(fails))
    sys.exit(1)
print("TOUS LES TESTS PASSENT")
