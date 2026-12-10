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
    s = re.sub(r'(?s)<script>.*?</script>', '', s)  # les liens sont dans le HTML, pas le JS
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

# 5. ZIP : intégrité + contenu + empreintes SHA-256 membre par membre vs dépôt
import hashlib
zpath = 'dist/CapsulesQFPourTous.zip'
check("ZIP présent", os.path.exists(zpath))
if os.path.exists(zpath):
    with zipfile.ZipFile(zpath) as z:
        check("ZIP intègre", z.testzip() is None)
        names = z.namelist()
        check("ZIP contient 24 capsules + portail + outils + LISEZMOI",
              sum(1 for n in names if n.startswith('QF_capsule')) == 24 and 'index.html' in names
              and 'bilan-avance.html' in names and 'diagnostic.html' in names and 'LISEZMOI.txt' in names)
        for n in names:
            h = hashlib.sha256(z.read(n)).hexdigest()
            h_ref = hashlib.sha256(open(n, 'rb').read()).hexdigest()
            check("ZIP identique au dépôt (SHA-256) %s" % n, h == h_ref)

# 6. portail : recherche + modes + familles
idx = open('index.html', encoding='utf-8').read()
check("portail : champ de recherche présent", 'id="search"' in idx)
check("portail : 3 modes de navigation", idx.count('data-mode=') >= 4)
check("portail : 6 familles", idx.count('class="fam"') == 6)
check("portail : liens bilan avancé + diagnostic", 'bilan-avance.html' in idx and 'diagnostic.html' in idx)

# 7. bilan avancé : banque >= 64 questions
ba = open('bilan-avance.html', encoding='utf-8').read()
nq = len(re.findall(r'\{c:\d+,f:', ba))
check("bilan avancé : >= 64 questions (trouvé %d)" % nq, nq >= 64)

# 8. diagnostic QF présent avec consignes sécurité
dg = open('diagnostic.html', encoding='utf-8').read()
check("diagnostic QF : consignes sécurité danger", 'ne jamais toucher' in dg.lower() or 'Ne jamais toucher' in dg)

# 9. simulateurs présents
for f, marker in [('QF_capsule12_tenue_tension.html', 'simA'), ('QF_capsule13_harmoniques_flicker.html', 'simB'),
                  ('QF_capsule16_ve_recharge.html', 'simC'), ('QF_capsule22_qualifier_evenement.html', 'simD'),
                  ('QF_capsule17_flexibilite.html', 'simE')]:
    check("simulateur présent %s" % f, marker in open(f, encoding='utf-8').read())

# 10. versionnage : pied de version sur chaque capsule
for f in sorted(glob.glob('QF_capsule*.html')):
    check("version affichée %s" % f, bool(re.search(r'Version 2\.\d', open(f, encoding='utf-8').read())))

# 10b. référentiel injecté (var QF_REF) dans chaque page
for f in html_files:
    s = open(f, encoding='utf-8').read()
    check("QF_REF injecté %s" % f, '/*QF_REF_BEGIN*/var QF_REF=' in s and '/*QF_REF_END*/' in s)

# 11. référentiel centralisé
check("référentiel JSON présent et valide", os.path.exists('src/data/qf-referentiel.json'))
if os.path.exists('src/data/qf-referentiel.json'):
    import json
    ref = json.load(open('src/data/qf-referentiel.json', encoding='utf-8'))
    check("référentiel : >= 10 règles", len(ref.get('regles', [])) >= 10)

print()
if fails:
    print("ECHEC: %d test(s) en échec" % len(fails))
    sys.exit(1)
print("TOUS LES TESTS PASSENT")
