# -*- coding: utf-8 -*-
"""Inventaire automatique du patrimoine de données + rapport de cohérence.

- Détecte les fichiers de données (JSON, CSV, YAML, HTML embarquant des données, JSON embarqué)
  et signale ceux ABSENTS de docs/data-map/data-map.json (à qualifier ⚪).
- Vérifie que chaque source déclarée dans data-map.json existe encore (détecte les suppressions).
- Met à jour UNIQUEMENT meta (commit, date) dans une copie de rapport — ne touche jamais
  aux annotations métier de data-map.json (préservées telles quelles).
- Sortie : rapport texte + exit 1 si incohérence bloquante (source supprimée).
"""
import json, glob, os, re, subprocess, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
MAP = 'docs/data-map/data-map.json'

DATA_EXT = ('.json', '.csv', '.yml', '.yaml')
IGNORE_DIRS = ('.git', 'node_modules', 'dist', 'tests/e2e/artifacts', '__pycache__', '.pytest_cache')

def detect_files():
    out = []
    for f in sorted(glob.glob('**/*', recursive=True)):
        if not os.path.isfile(f):
            continue
        if any(f.startswith(d) or ('/' + d + '/') in ('/' + f) for d in IGNORE_DIRS):
            continue
        if f.endswith(DATA_EXT) or f.endswith('.html'):
            out.append(f)
    return out

def main():
    d = json.load(open(MAP, encoding='utf-8'))
    declared = set()
    for n in d['nodes']:
        src = n.get('source') or ''
        m = re.match(r'([A-Za-z0-9_.\-/]+\.(?:json|csv|yml|yaml|html|md|zip))', src)
        if m:
            declared.add(m.group(1))
    sha = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    print('=== Inventaire patrimoine de données — %s (commit %s) ===' % (datetime.date.today().isoformat(), sha))
    files = detect_files()
    print('Fichiers de données potentiels détectés: %d' % len(files))
    missing = []
    for f in files:
        base = f.split('/')[-1]
        if f not in declared and base not in declared and not any(f.startswith(x) for x in declared):
            # heuristique : fichier data non déclaré
            if f.endswith(DATA_EXT) and 'data-map' not in f:
                missing.append(f)
    print('\n-- Fichiers de données NON cartographiés (à qualifier ⚪) --')
    for f in sorted(set(missing)):
        print('  ⚪', f)
    print('\n-- Sources déclarées dans data-map.json --')
    gone = []
    for s in sorted(declared):
        if not os.path.exists(s):
            gone.append(s)
            print('  🔴 SUPPRIMÉE DU DÉPÔT:', s)
    if not gone:
        print('  ✅ toutes les sources déclarées existent encore (%d)' % len(declared))
    # stats JSON embarqués
    n_qfref = len(glob.glob('*.html'))
    print('\n-- Blocs de données embarqués --')
    print('  QF_REF injecté dans %d pages HTML' % sum(1 for f in glob.glob('*.html') if 'QF_REF_BEGIN' in open(f, encoding='utf-8').read()))
    ref = json.load(open('src/data/qf-referentiel.json', encoding='utf-8'))
    print('  référentiel: %d règles, %d params, %d sources' % (len(ref['regles']), len(ref['params']), len(ref.get('sources_officielles', []))))
    print('\nRapport: %d nœuds cartographiés, %d fichiers data détectés, %d non cartographiés, %d sources supprimées'
          % (len(d['nodes']), len(files), len(set(missing)), len(gone)))
    print('NOTE: data-map.json non modifié (annotations métier préservées). meta.commit de référence: %s' % d['meta']['commit'])
    if gone:
        print('ECHEC: sources supprimées détectées')
        sys.exit(1)

if __name__ == '__main__':
    main()
