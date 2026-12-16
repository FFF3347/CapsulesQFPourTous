# -*- coding: utf-8 -*-
"""Tests de validité de la cartographie docs/data-map/ :
- data-map.json valide, ids uniques, relations cohérentes
- toutes les sources déclarées existent dans le dépôt
- index.html autonome (aucune ressource externe), script JS syntaxiquement valide (node --check)
"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
fails = []

def check(name, cond):
    print(('OK  ' if cond else 'FAIL') + ' ' + name)
    if not cond:
        fails.append(name)

MAP = 'docs/data-map/data-map.json'
IDX = 'docs/data-map/index.html'
check('data-map.json présent', os.path.exists(MAP))
d = json.load(open(MAP, encoding='utf-8'))
nodes = d['nodes']
ids = [n['id'] for n in nodes]
check('ids uniques (%d nœuds)' % len(ids), len(ids) == len(set(ids)))
EXPL = set(d['meta']['codeCouleur'].keys())
check('niveaux d\'exploitation valides', all(n['exploitation'] in EXPL for n in nodes))
check('champs requis présents', all(all(k in n for k in ('famille', 'label', 'source', 'criticite', 'strategique', 'sensibilite')) for n in nodes))
bad_src = []
for n in nodes:
    m = re.match(r'([A-Za-z0-9_.\-/]+\.(?:json|csv|yml|yaml|html|md|zip))', n.get('source') or '')
    if m and not os.path.exists(m.group(1)):
        bad_src.append((n['id'], n['source']))
check('toutes les sources déclarées existent (%d) — manquantes: %s' % (len([n for n in nodes if n.get('source')]), bad_src or 'aucune'), not bad_src)
bad_rel = [r for r in d['relations'] if r['from'] not in ids or r['to'] not in ids]
check('relations valides (%d)' % len(d['relations']), not bad_rel)
for f in ('index.html', 'data-dictionary.md', 'data-dictionary.csv', 'data-flows.md', 'data-audit.md', 'data-roadmap.md', 'README.md'):
    check('docs/data-map/%s présent' % f, os.path.exists('docs/data-map/' + f))
s = open(IDX, encoding='utf-8').read()
check('index.html sans script/ressource externe', '<script src' not in s and not re.search(r'(?:src|href)="https?://', s))
m = re.search(r'<script>([\s\S]*?)</script>', s)
open('/tmp/_datamap.js', 'w', encoding='utf-8').write(m.group(1))
r = subprocess.run(['node', '--check', '/tmp/_datamap.js'], capture_output=True, text=True)
check('syntaxe JS de index.html (node --check)', r.returncode == 0)
check('index.html charge data-map.json en local', "fetch('data-map.json')" in s)

print()
if fails:
    print('ECHEC: %d contrôle(s)' % len(fails)); sys.exit(1)
print('CARTOGRAPHIE OK — %d nœuds, %d relations' % (len(nodes), len(d['relations'])))
