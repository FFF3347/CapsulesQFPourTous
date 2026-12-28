# -*- coding: utf-8 -*-
"""Build : valide le referentiel metier (src/data/qf-referentiel.json) et l'injecte
dans chaque page HTML (var QF_REF), de facon idempotente et reproductible.
Aucun chargement JSON a l'execution : chaque HTML reste autonome (file://)."""
import json, re, os, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

REF_PATH = 'src/data/qf-referentiel.json'
B_BEGIN = '/*QF_REF_BEGIN*/'
B_END = '/*QF_REF_END*/'
STATUS_OK = ('verifie sur source officielle', 'a valider', 'en attente de validation metier', 'convention metier')

errors = []

def err(msg):
    errors.append(msg)
    print('FAIL ' + msg)

def load_and_validate():
    try:
        ref = json.load(open(REF_PATH, encoding='utf-8'))
    except Exception as e:
        err('JSON illisible: %s' % e)
        return None
    if not isinstance(ref.get('regles'), list) or not ref['regles']:
        err('champ "regles" manquant ou vide')
    ids = []
    for r in ref.get('regles', []):
        rid = r.get('id')
        if not rid or not re.match(r'^[a-z0-9_]+$', rid):
            err('id invalide: %r' % rid)
        if rid in ids:
            err('id doublon: %s' % rid)
        ids.append(rid)
        for f in ('label', 'value', 'scope'):
            if not r.get(f):
                err('%s: champ "%s" manquant' % (rid, f))
        src = r.get('source') or {}
        if not src.get('title'):
            err('%s: source.title manquant' % rid)
        val = r.get('validation') or {}
        import unicodedata
        st = val.get('status', '').lower()
        st = ''.join(c for c in unicodedata.normalize('NFD', st) if unicodedata.category(c) != 'Mn')
        if not any(s in st for s in STATUS_OK):
            err('%s: validation.status non reconnu: %r' % (rid, val.get('status')))
    print('Schema: %d regles, %d erreur(s)' % (len(ref.get('regles', [])), len(errors)))
    return ref

def inject(ref):
    block = B_BEGIN + 'var QF_REF=' + json.dumps(ref, ensure_ascii=False) + ';' + B_END
    pat = re.compile(re.escape(B_BEGIN) + r'[\s\S]*?' + re.escape(B_END) + r'\n?')
    targets = sorted(glob.glob('QF_capsule*.html')) + ['index.html', 'bilan-avance.html', 'diagnostic.html']
    for f in targets:
        if not os.path.exists(f):
            continue
        s = open(f, encoding='utf-8').read()
        s = pat.sub('', s)
        anchor = None
        for marker in ('init();go(0);', 'run();'):
            i = s.rfind(marker)
            if i != -1:
                anchor = (i, marker)
                break
        if anchor is None:
            i = s.rfind('</script>')
            if i == -1:
                err('%s: point d\'injection introuvable' % f)
                continue
            s = s[:i] + block + '\n' + s[i:]
        else:
            i, marker = anchor
            s = s[:i] + block + '\n' + s[i:]
        open(f, 'w', encoding='utf-8').write(s)
        print('injecte: %s' % f)

def main():
    ref = load_and_validate()
    if errors:
        print('ECHEC schema: %d erreur(s)' % len(errors))
        sys.exit(1)
    inject(ref)
    print('BUILD OK')

if __name__ == '__main__':
    main()
