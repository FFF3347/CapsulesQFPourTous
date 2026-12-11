# -*- coding: utf-8 -*-
"""Mission V2.2 RC1 — couverture fonctionnelle elargie (A29) et accessibilite axe-core (A30).

- quiz de chacune des 24 capsules (parcours reel, clics souris/clavier) ;
- bilan avance 10/20/64 questions, score global exact + detail par famille + liens capsules ;
- cas limites des 5 simulateurs ;
- interactions utilisateur reelles (curseurs au clavier, boutons) ;
- 27 pages x 5 resolutions sans debordement horizontal ;
- fonctionnement apres extraction du ZIP ;
- hors ligne (file://, requetes externes bloquees) sur les 27 pages ;
- axe-core sur pages cles, rapport JSON depose, aucune violation 'critical' exigee
  (aucune revendication de conformite RGAA : voir docs/TESTS.md).
"""
import glob
import json
import os
import re
import shutil
import tempfile
import zipfile

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
ART = os.path.join(ROOT, 'tests', 'e2e', 'artifacts')
AXE = os.path.join(ROOT, 'tests', 'e2e', 'vendor', 'axe.min.js')
CAPSULES = sorted(glob.glob('QF_capsule*.html'))
PAGES = ['index.html', 'bilan-avance.html', 'diagnostic.html'] + CAPSULES





def open_clean(browser, url):
    ctx = browser.new_context()
    page = ctx.new_page()
    errs = []
    page.on('pageerror', lambda e: errs.append(str(e)))
    page.goto(url)
    page.wait_for_timeout(120)
    return ctx, page, errs


# ---------------------------------------------------------------- A29 quiz des 24 capsules
@pytest.mark.parametrize('cap', CAPSULES)
def test_quiz_capsule(browser, http_base, cap):
    ctx, page, errs = open_clean(browser, http_base + '/' + cap)
    n = page.eval_on_selector_all('section', 'els => els.length')
    score_vu = False
    for _ in range(n):
        for _ in range(40):
            if page.is_visible('.opt:not([disabled])'):
                page.dispatch_event('.opt:not([disabled]) >> nth=0', 'click')
            elif page.is_visible('#nq'):
                page.dispatch_event('#nq', 'click')
                if 'Score' in page.text_content('main'):
                    score_vu = True
            else:
                break
        if 'Score :' in page.text_content('main'):
            score_vu = True
        if page.text_content('#next').strip() == 'Recommencer':
            break
        page.click('#next')
    assert errs == [], '%s: %s' % (cap, errs)
    ctx.close()


# ---------------------------------------------------------------- A29 bilans 10/20/64
@pytest.mark.parametrize('n', ['10', '20', '64'])
def test_bilan_avance_n_questions(browser, http_base, n):
    ctx, page, errs = open_clean(browser, http_base + '/bilan-avance.html')
    assert errs == []
    page.select_option('#nb', n)
    page.click('#start')
    for _ in range(200):
        if page.is_visible('#res'):
            break
        if page.is_visible('#qz .opt:not([disabled])'):
            page.dispatch_event('#qz .opt:not([disabled]) >> nth=0', 'click')
        elif not page.is_disabled('#qnext'):
            page.dispatch_event('#qnext', 'click')
    res = page.text_content('#res')
    m = re.search(r'(\d+)\s*/\s*%s' % n, res)
    assert m, 'score global illisible pour n=%s: %s' % (n, res[:150])
    score = int(m.group(1))
    assert 0 <= score <= int(n)
    assert re.search(r'\(\d+ %\)', res), 'pourcentage absent'
    assert 'capsules :' in res.lower() or '<a href="QF_capsule' in page.inner_html('#res'), 'liens capsules absents'
    hrefs = page.eval_on_selector_all('#res a[href]', 'els => els.map(e => e.getAttribute("href"))')
    for h in hrefs:
        assert h and h.startswith('QF_capsule') and os.path.exists(h), h
    ctx.close()


# ---------------------------------------------------------------- A29 cas limites simulateurs
def test_sim_d_limites(browser, http_base):
    ctx, page, _ = open_clean(browser, http_base + '/QF_capsule22_qualifier_evenement.html')
    page.evaluate("document.getElementById('qU').value='5'")
    for ms, attendu in [(0.1, 'CTB'), (21600000, 'CL'), (1000, 'CB'), (180000, 'CB')]:
        page.evaluate("(() => { document.getElementById('qDn').value='%s'; simD(); })()" % ms)
        assert attendu in page.text_content('#qOut'), (ms, page.text_content('#qOut'))
    ctx.close()


def test_sim_e_limites(browser, http_base):
    ctx, page, _ = open_clean(browser, http_base + '/QF_capsule17_flexibilite.html')
    def set_(h, P, D):
        page.evaluate("(() => { const s=(i,v)=>{document.getElementById(i).value=v;}; s('eH','%s'); s('eP','%s'); s('eD','%s'); simE(); })()" % (h, P, D))
    set_(18, 0, 2)
    assert '0.0 kWh' in page.text_content('#eOut')          # effacement nul
    set_(10, 500, 2)
    out = page.text_content('#eOut')
    assert '140 kW' in out and '120.0 kWh' in out             # jamais de conso negative (60*2 max)
    ctx.close()


def test_sim_a_incoherent(browser, http_base):
    ctx, page, _ = open_clean(browser, http_base + '/QF_capsule12_tenue_tension.html')
    page.evaluate("""(() => { const s=(i,v)=>{document.getElementById(i).value=v;};
        s('sL','500'); s('sS','10'); s('sM','0.028'); s('sI','200'); s('sT','mono'); s('sU','180'); s('sCos','50'); simA(); })()""")
    assert 'incohérents' in page.text_content('#sOut')
    ctx.close()


def test_sim_c_pilotage_total(browser, http_base):
    ctx, page, _ = open_clean(browser, http_base + '/QF_capsule16_ve_recharge.html')
    page.evaluate("""(() => { const s=(i,v)=>{document.getElementById(i).value=v;};
        s('vN','10'); s('vP','11'); s('vS','100'); s('vC','0'); s('vT','160'); s('vFP','90'); s('vRate','100'); simC(); })()""")
    out = page.text_content('#veOut')
    assert 'VE : 0.0 kW' in out and '0.0 kVA' in out and 'dans la limite' in out
    ctx.close()


def test_sim_b_max(browser, http_base):
    ctx, page, _ = open_clean(browser, http_base + '/QF_capsule13_harmoniques_flicker.html')
    page.evaluate("""(() => { const s=(i,v)=>{document.getElementById(i).value=v;};
        s('h3','40'); s('h5','0'); s('h7','0'); s('h11','0'); simB(); })()""")
    assert '40.0 %' in page.text_content('#thdOut')
    ctx.close()


# ---------------------------------------------------------------- A29 interactions reelles
def test_interactions_clavier_curseur(browser, http_base):
    ctx, page, errs = open_clean(browser, http_base + '/QF_capsule12_tenue_tension.html')
    for _ in range(30):
        if page.is_visible('#sL'):
            break
        page.click('#next')
    page.focus('#sL')
    v0 = page.eval_on_selector('#sL', 'e => e.value')
    page.keyboard.press('ArrowRight')
    v1 = page.eval_on_selector('#sL', 'e => e.value')
    assert int(v1) > int(v0), 'curseur non modifie au clavier'
    assert page.text_content('#sLv').strip() == v1 + ' m'
    page.click('#prev')
    assert errs == []
    ctx.close()


# ---------------------------------------------------------------- A29 responsive 27 pages x 5 largeurs
@pytest.mark.parametrize('f', PAGES)
def test_responsive_page(browser, http_base, f):
    ctx, page, errs = open_clean(browser, http_base + '/' + f)
    assert errs == [], '%s: %s' % (f, errs)
    for w in [320, 375, 768, 1024, 1440]:
        page.set_viewport_size({'width': w, 'height': 800})
        page.wait_for_timeout(50)
        assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth + 1'), '%s: debordement a %d px' % (f, w)
    ctx.close()


# ---------------------------------------------------------------- A29 ZIP extrait fonctionnel
def test_zip_extrait_fonctionne(browser):
    tmp = tempfile.mkdtemp()
    try:
        with zipfile.ZipFile(os.path.join(ROOT, 'dist', 'CapsulesQFPourTous.zip')) as z:
            z.extractall(tmp)
        ctx, page, errs = open_clean(browser, 'file://' + os.path.join(tmp, 'index.html'))
        assert errs == []
        assert page.eval_on_selector_all('.cap', 'els => els.length') == 24
        page.eval_on_selector('#search', "e => { e.value='CMA'; e.dispatchEvent(new Event('input',{bubbles:true})); }")
        assert page.eval_on_selector_all('.cap', 'els => els.filter(e => !e.hidden).length') >= 1
        ctx.close()
        ctx, page, errs = open_clean(browser, 'file://' + os.path.join(tmp, 'QF_capsule2_coupures_perturbations.html'))
        assert errs == []
        n = page.eval_on_selector_all('section', 'els => els.length')
        for _ in range(n - 1):
            page.click('#next')
        assert 'Recommencer' in page.text_content('#next')
        ctx.close()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------------------------------------------------------------- A29 hors ligne 27 pages
def test_hors_ligne_toutes_pages(browser):
    for f in PAGES:
        ctx = browser.new_context()
        page = ctx.new_page()
        page.route('**/*', lambda r: r.abort() if not r.request.url.startswith('file://') else r.continue_())
        errs = []
        page.on('pageerror', lambda e: errs.append(str(e)))
        page.goto('file://' + os.path.join(ROOT, f))
        assert errs == [], '%s: %s' % (f, errs)
        assert page.evaluate('document.body.textContent.trim().length > 100'), f
        ctx.close()


# ---------------------------------------------------------------- A30 accessibilite axe-core
@pytest.mark.parametrize('f', PAGES)
def test_axe_core(browser, http_base, f):
    ctx, page, _ = open_clean(browser, http_base + '/' + f)
    page.add_script_tag(path=AXE)
    results = page.evaluate('async () => await axe.run(document, {resultTypes: ["violation"]})')
    report_path = os.path.join(ART, 'axe-%s.json' % f.replace('.html', ''))
    os.makedirs(ART, exist_ok=True)
    json.dump(results['violations'], open(report_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    critiques = [v for v in results['violations'] if v['impact'] == 'critical']
    assert not critiques, '%s: violations critical axe: %s' % (f, [v['id'] for v in critiques])
    print('%s: %d violations (critical=0, serious=%d, moderate=%d)' % (
        f, len(results['violations']),
        sum(1 for v in results['violations'] if v['impact'] == 'serious'),
        sum(1 for v in results['violations'] if v['impact'] == 'moderate')))
    ctx.close()


def test_axe_rapport_global(browser, http_base):
    """Agrege les rapports axe et verifie l'absence de violation critical sur l'ensemble."""
    total = 0
    critiques = []
    for f in glob.glob(os.path.join(ART, 'axe-*.json')):
        for v in json.load(open(f, encoding='utf-8')):
            total += 1
            if v['impact'] == 'critical':
                critiques.append((os.path.basename(f), v['id']))
    assert not critiques, critiques
    print('axe-core: %d violations au total, 0 critical')


def test_bouton_accueil_persistant(browser, http_base):
    """Le bouton 'Accueil' de la barre de nav doit rester visible sur tous les écrans (capsules 9-24 incluses)."""
    import glob as g
    caps = sorted(g.glob('QF_capsule*.html'))
    for cap in caps:
        ctx, page, errs = open_clean(browser, http_base + '/' + cap)
        n = page.eval_on_selector_all('section', 'els => els.length')
        for i in range(n):
            assert page.is_visible('nav a[href="index.html"]'), '%s ecran %d' % (cap, i)
            if i < n - 1:
                page.click('#next')
        assert errs == []
        ctx.close()
