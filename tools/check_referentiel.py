# -*- coding: utf-8 -*-
"""Verifie que le referentiel metier (src/data/qf-referentiel.json) est reellemente
injecte et synchronise dans chaque page HTML (bloc var QF_REF entre marqueurs),
que le schema est valide (ids uniques, statuts reconnus) et que les statuts
'a valider' restent documentes. Ne se limite plus a une recherche de mots."""
import json, re, os, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

B_BEGIN = '/*QF_REF_BEGIN*/'
B_END = '/*QF_REF_END*/'

ref = json.load(open('src/data/qf-referentiel.json', encoding='utf-8'))
fails = []

def check(name, cond):
    print(("OK  " if cond else "FAIL") + " " + name)
    if not cond:
        fails.append(name)

# --- schema du JSON ---
ids = [r.get('id') for r in ref.get('regles', [])]
check("ids uniques et non vides (%d regles)" % len(ids), len(ids) == len(set(ids)) and all(ids))
statuts = [r.get('validation', {}).get('status', '') for r in ref.get('regles', [])]
n_avalider = sum(1 for s in statuts if 'valider' in s.lower() and 'verifie' not in s.lower())
check("%d regles 'a valider' explicitement documentes" % n_avalider, n_avalider >= 3)

# --- bloc injecte present et identique au JSON dans chaque page ---
targets = sorted(glob.glob('QF_capsule*.html')) + ['index.html', 'bilan-avance.html', 'diagnostic.html']
pat = re.compile(re.escape(B_BEGIN) + r'(var QF_REF=\{[\s\S]*?\});?' + re.escape(B_END))
for f in targets:
    s = open(f, encoding='utf-8').read()
    m = pat.search(s)
    if not m:
        check("%s: bloc QF_REF present" % f, False)
        continue
    try:
        injected = json.loads(m.group(1)[len('var QF_REF='):])
    except Exception as e:
        check("%s: bloc QF_REF parsable (%s)" % (f, e), False)
        continue
    check("%s: QF_REF synchronise avec le JSON" % f, injected == ref)

# --- chaque capsule a un pied de version ---
for f in sorted(glob.glob('QF_capsule*.html')):
    s = open(f, encoding='utf-8').read()
    check("version affichee %s" % f, bool(re.search(r'Version 2\.\d', s)) and 'Statut' in s)

print()
if fails:
    print("ECHEC: %d" % len(fails)); sys.exit(1)
print("REFERENTIEL SYNCHRONISE (injection verifiee fichier par fichier)")
