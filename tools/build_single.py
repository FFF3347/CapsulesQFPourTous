# -*- coding: utf-8 -*-
"""Génère dist/tout-en-un.html : bundle autonome (file://) de tout le produit.

Principe : le portail (index.html) sert de page d'accueil ; chaque autre page
(24 capsules + bilan + diagnostic) est embarquée dans un <template> avec son
script dans un bloc <script type="text/js-page">. Un routeur par hash
(#/QF_capsule5_engagements.html) affiche une vue à la fois et réexécute le
script de la page (QF_REF + init();go(0); sont réinjectés à la volée).

Hors ligne, aucune dépendance runtime externe. Ne PAS éditer le fichier généré :
il est régénéré par ce script (voir tools/test_single.py pour les contrôles).
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
OUT = 'dist/tout-en-un.html'

HOME = 'index.html'
PAGES = sorted(glob.glob('QF_capsule*.html')) + ['bilan-avance.html', 'diagnostic.html']


def body_inner(s):
    m = re.search(r'<body[^>]*>([\s\S]*?)</body>', s)
    if m:
        return m.group(1)
    m = re.search(r'</head>([\s\S]*?)(?:</html>)?\s*$', s)
    return m.group(1) if m else s


def scripts_of(s):
    return re.findall(r'<script>([\s\S]*?)</script>', s)


def styles_of(s):
    return re.findall(r'<style[^>]*>([\s\S]*?)</style>', s)


def rewrite_html_links(html):
    # href="X.html" -> href="#/X.html" (liens internes entre pages du bundle)
    return re.sub(r'href="([A-Za-z0-9_.\-]+\.html)(#[^"]*)?"',
                  lambda m: 'href="#/%s%s"' % (m.group(1), m.group(2) or ''), html)


def main():
    home_s = open(HOME, encoding='utf-8').read()
    home_body = rewrite_html_links(body_inner(home_s))
    home_scripts = scripts_of(home_s)
    styles = styles_of(home_s)

    templates, jsblocks = [], []
    for f in PAGES:
        s = open(f, encoding='utf-8').read()
        styles += styles_of(s)
        body = rewrite_html_links(body_inner(s))
        templates.append('<template id="tpl-%s">%s</template>' % (f, body))
        for js in scripts_of(s):
            assert '</script' not in js, 'script de %s contient </script>' % f
            jsblocks.append('<script type="text/js-page" data-page="%s">%s</script>' % (f, js))

    head = re.search(r'<head[^>]*>([\s\S]*?)</head>', home_s).group(1)
    # on garde le <head> du portail mais on remplace les styles par le merge
    head = re.sub(r'<style[^>]*>[\s\S]*?</style>', '', head)

    router = r"""
(function(){
var root=document.getElementById('app');
var home=document.getElementById('home');
function cur(){return (location.hash||'').replace(/^#\/?/,'');}
function show(name){
  if(!name||name==='index.html'){
    if(home.parentNode!==root){root.replaceChildren(home);}
    window.scrollTo(0,0);return;
  }
  var tpl=document.getElementById('tpl-'+name);
  if(!tpl){show('');return;}
  var view=document.createElement('div');view.id='view';
  view.appendChild(tpl.content.cloneNode(true));
  root.replaceChildren(view);
  var jb=document.querySelector('script[type="text/js-page"][data-page="'+name+'"]');
  if(jb){var s=document.createElement('script');s.textContent=jb.textContent;document.body.appendChild(s);}
  window.scrollTo(0,0);
}
window.addEventListener('hashchange',function(){show(cur());});
var si=document.getElementById('search');
if(si){si.addEventListener('input',function(){var q=si.value.trim().toLowerCase();var out=document.getElementById('xsearch');if(!out){out=document.createElement('div');out.id='xsearch';out.style.cssText='margin:8px 0';si.parentNode.appendChild(out);}
if(q.length<2){out.innerHTML='';return;}
var res=[];document.querySelectorAll('template').forEach(function(t){if(t.content.textContent.toLowerCase().indexOf(q)>=0)res.push(t.id.replace('tpl-',''));});
out.innerHTML=res.length?'<p>Pages contenant « '+q+' » : '+res.map(function(n){return '<a href="#/'+n+'">'+n.replace('QF_capsule','Capsule ').replace(/_/g,' ').replace('.html','')+'</a>'}).join(' · ')+'</p>':'<p>Aucune page ne contient « '+q+' ».</p>';});}
show(cur());
})();
"""

    html = ['<!DOCTYPE html>', '<html lang="fr">',
            '<head>', head,
            '<meta charset="utf-8">',
            '<style>', '\n'.join(styles), '</style>',
            '<style>/* routeur tout-en-un */#app{min-height:60vh}</style>',
            '</head>', '<body>',
            '<div id="app"><div id="home">', home_body, '</div></div>',
            '\n'.join(templates), '\n'.join(jsblocks),
            '<script>', '\n'.join(home_scripts), '</script>',
            '<script>', router, '</script>',
            '</body></html>']
    os.makedirs('dist', exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write('\n'.join(html))
    print('GENERE %s (%.1f Mo, %d pages embarquées)' % (OUT, os.path.getsize(OUT) / 1e6, len(PAGES)))


if __name__ == '__main__':
    main()
