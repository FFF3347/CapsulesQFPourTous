# -*- coding: utf-8 -*-
"""Génère dist/CapsulesQFPourTous.zip : toutes les pages autonome + LISEZMOI + README.
Les fichiers sont placés à la racine de l'archive (liens relatifs fonctionnent)."""
import zipfile, glob, os, sys, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
# Le build (validation + injection du referentiel) precede systematiquement le ZIP.
subprocess.run([sys.executable, 'tools/build.py'], check=True)
files = ['index.html', 'bilan-avance.html', 'diagnostic.html', 'LISEZMOI.txt', 'README.md'] + sorted(glob.glob('QF_capsule*.html')) + (['dist/tout-en-un.html'] if os.path.exists('dist/tout-en-un.html') else [])
with zipfile.ZipFile('dist/CapsulesQFPourTous.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for f in files:
        z.write(f, arcname=f)
with zipfile.ZipFile('dist/CapsulesQFPourTous.zip') as z:
    assert z.testzip() is None
    print("ZIP OK:", len(z.namelist()), "fichiers ->", ", ".join(z.namelist()[:5]), "...")
