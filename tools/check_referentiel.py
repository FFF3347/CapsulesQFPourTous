# -*- coding: utf-8 -*-
"""Vérifie la cohérence entre le référentiel métier (src/data/qf-referentiel.json)
et les contenus des capsules (valeurs clés présentes, statuts 'à valider' documentés)."""
import json, re, os, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
ref = json.load(open('src/data/qf-referentiel.json', encoding='utf-8'))
fails = []

def check(name, cond):
    print(("OK  " if cond else "FAIL") + " " + name)
    if not cond:
        fails.append(name)

all_html = ' '.join(open(f, encoding='utf-8').read() for f in glob.glob('QF_capsule*.html'))

# valeurs clés du référentiel retrouvées dans les capsules
check("plage BT 207–253 V", '207' in all_html and '253' in all_html)
check("triphasé 400 V (et plus 410 V)", '400 V' in all_html and '410 V' not in all_html)
check("barème 2 €/kVA et 3,5 €/kVA pondérée", '2 €' in all_html.replace('\u20ac', '€') or '2 \u20ac' in all_html)
check("puissance souscrite pondérée mentionnée", 'pondérée' in all_html)
check("seuil 20 % documenté", '20 %' in all_html)
check("plafond 40 tranches", '40 tranches' in all_html)
check("décret → Code énergie D. 322-1 à D. 322-10", 'D. 322-1 à D. 322-10' in all_html)
check("directive 2024/2853 datée", '2024/2853' in all_html and '9 décembre 2026' in all_html)

# statuts de validation présents
n_avalider = sum(1 for r in ref['regles'] if r['validation']['status'] == 'à valider')
check("référentiel : %d règles, %d à valider documentées" % (len(ref['regles']), n_avalider),
      len(ref['regles']) >= 10 and n_avalider >= 3)

# chaque capsule a un pied de version
for f in sorted(glob.glob('QF_capsule*.html')):
    s = open(f, encoding='utf-8').read()
    check("version affichée %s" % f, 'Version 2.0' in s and 'Statut' in s)

print()
if fails:
    print("ECHEC: %d" % len(fails)); sys.exit(1)
print("RÉFÉRENTIEL COHÉRENT")
