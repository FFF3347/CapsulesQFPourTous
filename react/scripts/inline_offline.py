# -*- coding: utf-8 -*-
"""Post-traitement du build Vite : rend dist-react/ 100 % autonome en file://.

Les <script type="module"> sont bloques par CORS sur file:// : on inline le bundle JS
(script classique) et le CSS dans un index.html unique et autonome (ZIP, Pages, disque)."""
import os, re, sys

DIST = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '..', 'dist-react')
DIST = os.path.normpath(DIST)

def main():
    p = os.path.join(DIST, 'index.html')
    s = open(p, encoding='utf-8').read()
    # inline JS
    m = re.search(r'<script type="module"[^>]*src="([^"]+)"[^>]*></script>', s)
    if m:
        js = open(os.path.join(DIST, m.group(1).lstrip('./')), encoding='utf-8').read()
        # retire le tag du <head> et le replace en fin de <body> (apres #root)
        s = s.replace(m.group(0), '')
        s = s.replace('</body>', '<script>\n' + js + '\n</script>\n</body>')
    # inline CSS
    for m in re.finditer(r'<link rel="stylesheet"[^>]*href="([^"]+)"[^>]*/?>', s):
        css = open(os.path.join(DIST, m.group(1).lstrip('./')), encoding='utf-8').read()
        s = s.replace(m.group(0), '<style>\n' + css + '\n</style>')
    assert 'type="module"' not in s, 'module script restant'
    open(p, 'w', encoding='utf-8').write(s)
    # nettoyage des assets devenus inutiles (optionnel : on les garde pour debug)
    print('index.html autonome OK (%d octets)' % len(s))

if __name__ == '__main__':
    main()
