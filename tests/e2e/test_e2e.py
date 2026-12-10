# -*- coding: utf-8 -*-
"""Tests fonctionnels reels (Playwright / Chromium) — Mission V2.1 (P4).

Couvre : ouverture des 27 fichiers HTML sans erreur JS (file:// ET http://),
navigation complete des 24 capsules, quiz, bilan avance, recherche, 5 simulateurs
(verifications numeriques), diagnostic QF (11 situations), consignes de securite,
fonctionnement hors ligne, liens internes, responsive, clavier, ZIP (SHA-256 par
membre + test apres extraction).

Usage local :  pip install -r tests/e2e/requirements.txt && python3 -m playwright install chromium
               python3 -m pytest tests/e2e/test_e2e.py -v
Les captures d'ecran sont deposees dans tests/e2e/artifacts/.
"""
import glob
import hashlib
import http.server
import os
import re
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
import zipfile

import pytest
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
ART = os.path.join(ROOT, 'tests', 'e2e', 'artifacts')
os.makedirs(ART, exist_ok=True)

CAPSULES = sorted(glob.glob('QF_capsule*.html'))
PAGES = ['index.html', 'bilan-avance.html', 'diagnostic.html'] + CAPSULES


@pytest.fixture(scope='session')
def http_base():
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    with socketserver.TCPServer(('127.0.0.1', 0), H) as srv:
        port = srv.server_address[1]
        t = threading.Thread(target=srv.serve_forever, daemon=True)
        t.start()
        yield 'http://127.0.0.1:%d' % port
        srv.shutdown()


@pytest.fixture(scope='session')
def browser():
    # PLAYWRIGHT_EXECUTABLE + PLAYWRIGHT_LD_LIBRARY_PATH permettent de fournir un
    # binaire Chromium alternatif (environnement sans libs systeme, ex. sandbox CI).
    exe = os.environ.get('PLAYWRIGHT_EXECUTABLE')
    env = dict(os.environ)
    if os.environ.get('PLAYWRIGHT_LD_LIBRARY_PATH'):
        env['LD_LIBRARY_PATH'] = os.environ['PLAYWRIGHT_LD_LIBRARY_PATH']
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=exe, env=env if exe else None)
        yield b
        b.close()


def open_clean(browser, url):
    """Ouvre une page et retourne (page, erreurs JS)."""
    ctx = browser.new_context()
    page = ctx.new_page()
    errs = []
    page.on('pageerror', lambda e: errs.append(str(e)))
    page.goto(url)
    page.wait_for_timeout(150)
    return ctx, page, errs


# ---------------------------------------------------------------- ouverture
def test_tous_fichiers_sans_erreur_js_file(browser):
    for f in PAGES:
        ctx, page, errs = open_clean(browser, 'file://' + os.path.join(ROOT, f))
        assert errs == [], '%s: %s' % (f, errs)
        ctx.close()


def test_tous_fichiers_sans_erreur_js_http(browser, http_base):
    for f in PAGES:
        ctx, page, errs = open_clean(browser, http_base + '/' + f)
        assert errs == [], '%s: %s' % (f, errs)
        ctx.close()


# ---------------------------------------------------------------- navigation
@pytest.mark.parametrize('cap', CAPSULES)
def test_navigation_complete_capsule(browser, http_base, cap):
    ctx, page, errs = open_clean(browser, http_base + '/' + cap)
    assert errs == []
    n = page.eval_on_selector_all('section', 'els => els.length')
    for _ in range(n - 1):
        page.click('#next')
    assert 'Recommencer' in page.text_content('#next')
    page.click('#next')  # recommencer
    assert page.eval_on_selector_all('section', 'els => els.filter(e => !e.hidden).length') == 1
    ctx.close()


# ---------------------------------------------------------------- quiz
def test_quiz_capsule1_parcours_complet(browser, http_base):
    ctx, page, _ = open_clean(browser, http_base + '/QF_capsule1_electricite_produit.html')
    page.evaluate('go(1)')  # se placer sur l'ecran du quiz si besoin
    # trouver l'ecran contenant le quiz et y repondre
    for _ in range(20):
        if page.query_selector('#q1 .opt'):
            break
        page.click('#next')
    while page.query_selector('#q1 .opt'):
        page.click('#q1 .opt >> nth=0')
        if page.query_selector('#nq'):
            page.click('#nq')
        else:
            break
    ctx.close()


# ---------------------------------------------------------------- bilan avance
def test_bilan_avance_parcours_10_questions(browser, http_base):
    ctx, page, errs = open_clean(browser, http_base + '/bilan-avance.html')
    assert errs == []
    page.select_option('#nb', '10')
    page.click('#start')
    for _ in range(30):
        if page.is_visible('#res'):
            break
        assert not page.is_disabled('#qnext') or page.query_selector('#qz .opt'), 'etat bloque'
        if page.query_selector('#qz .opt') and page.is_disabled('#qnext'):
            page.click('#qz .opt >> nth=0')
        elif not page.is_disabled('#qnext'):
            page.click('#qnext')
    res = page.text_content('#res')
    assert re.search(r'\d+\s*/\s*10', res), 'score illisible: %s' % res[:200]
    assert 'capsule' in res.lower(), 'liens vers capsules absents du resultat'
    ctx.close()


# ---------------------------------------------------------------- recherche
def set_search(page, kw):
    page.eval_on_selector('#search', "e => { e.value=%r; e.dispatchEvent(new Event('input',{bubbles:true})); }" % kw)

def test_recherche_mots_cles(browser, http_base):
    ctx, page, _ = open_clean(browser, http_base + '/index.html')
    for kw in ['CMA', 'CTB', 'MALTEN', 'TURPE', 'Linky', 'IRVE', 'élagage', 'indemnisation', 'harmoniques', 'force majeure']:
        set_search(page, kw)
        n = page.eval_on_selector_all('.cap', 'els => els.filter(e => !e.hidden).length')
        assert n >= 1, 'recherche %r: %d resultat(s)' % (kw, n)
    set_search(page, '')
    assert page.eval_on_selector_all('.cap', 'els => els.filter(e => !e.hidden).length') == 24
    set_search(page, 'zzzzqqqq')
    assert page.eval_on_selector('#noRes', 'e => !e.hidden'), 'message aucun resultat absent'
    ctx.close()


# ---------------------------------------------------------------- simulateurs
def test_simA_chute_de_tension(browser, http_base):
    ctx, page, _ = open_clean(browser, http_base + '/QF_capsule12_tenue_tension.html')
    page.evaluate("""(() => { const set=(i,v)=>{document.getElementById(i).value=v;};
      set('sL','100'); set('sS','16'); set('sM','0.0225'); set('sI','20');
      set('sT','mono'); set('sU','230'); set('sCos','100'); simA(); })()""")
    out = page.text_content('#sOut')
    assert '5.625 V' in out, out
    ctx.close()


def test_simB_thd(browser, http_base):
    ctx, page, _ = open_clean(browser, http_base + '/QF_capsule13_harmoniques_flicker.html')
    def seth(**kw):
        page.evaluate("(() => { const set=(i,v)=>{document.getElementById(i).value=v;}; %s simB(); })()"
                      % ' '.join("set('%s','%s');" % kv for kv in kw.items()))
    seth(h3='0', h5='0', h7='0', h11='0')
    assert '0.0 %' in page.text_content('#thdOut')
    seth(h3='10', h5='0', h7='0', h11='0')
    assert '10.0 %' in page.text_content('#thdOut')
    seth(h3='3', h5='4', h7='0', h11='0')
    assert '5.0 %' in page.text_content('#thdOut')
    ctx.close()


def test_simC_kva_depassement(browser, http_base):
    ctx, page, _ = open_clean(browser, http_base + '/QF_capsule16_ve_recharge.html')
    page.evaluate("""(() => { const set=(i,v)=>{document.getElementById(i).value=v;};
      set('vN','15'); set('vP','11'); set('vS','100'); set('vC','0');
      set('vT','160'); set('vFP','90'); set('vRate','0'); simC(); })()""")
    out = page.text_content('#veOut')
    # 15 VE x 11 kW = 165 kW ; S = P / cos phi = 165 / 0,90 = 183,3 kVA > 160 kVA
    assert '165.0 kW' in out and '183.3 kVA' in out and '160 kVA' in out and 'DÉPASSEMENT' in out, out
    ctx.close()


def test_simD_qualification(browser, http_base):
    ctx, page, _ = open_clean(browser, http_base + '/QF_capsule22_qualifier_evenement.html')
    page.evaluate("document.getElementById('qU').value='5'")
    for ms, attendu in [(100, 'CTB'), (400, 'CTB'), (1000, 'CB'), (180000, 'CB'), (18000000, 'CL')]:
        page.evaluate("(() => { document.getElementById('qDn').value='%d'; simD(); })()" % ms)
        out = page.text_content('#qOut')
        assert attendu in out, 't=%d ms -> %s (attendu %s)' % (ms, out, attendu)
    ctx.close()


def test_simE_effacement_pic(browser, http_base):
    ctx, page, _ = open_clean(browser, http_base + '/QF_capsule17_flexibilite.html')
    page.evaluate("""(() => { const set=(i,v)=>{document.getElementById(i).value=v;};
      set('eH','17'); set('eP','40'); set('eD','3'); simE(); })()""")
    out = page.text_content('#eOut')
    assert '100 kW' in out and '120.0 kWh' in out, out
    page.evaluate("""(() => { document.getElementById('eH').value='10'; simE(); })()""")
    assert '140 kW' in page.text_content('#eOut')  # hors pic : pic inchange
    ctx.close()


# ---------------------------------------------------------------- diagnostic
def test_diagnostic_11_situations(browser, http_base):
    ctx, page, _ = open_clean(browser, http_base + '/diagnostic.html')
    n = page.eval_on_selector('#sit', 'el => el.options.length - 1')
    assert n == 11, 'attendu 11 situations, trouve %d' % n
    for i in range(1, n + 1):
        page.evaluate("(i) => { const s=document.getElementById('sit'); s.selectedIndex=i; s.dispatchEvent(new Event('change',{bubbles:true})); }", i)
        assert page.text_content('#out').strip() != ''
    ctx.close()


def test_diagnostic_securite_prioritaire(browser, http_base):
    ctx, page, _ = open_clean(browser, http_base + '/diagnostic.html')
    page.evaluate("() => { const s=document.getElementById('sit'); s.value='danger'; s.dispatchEvent(new Event('change',{bubbles:true})); }")
    out = page.text_content('#out')
    assert 'ne jamais toucher' in out.lower()
    ctx.close()


# ---------------------------------------------------------------- portail / divers
def test_hors_ligne(browser):
    ctx = browser.new_context()
    page = ctx.new_page()
    page.route('**/*', lambda route: route.abort() if not route.request.url.startswith('file://') else route.continue_())
    errs = []
    page.on('pageerror', lambda e: errs.append(str(e)))
    page.goto('file://' + os.path.join(ROOT, 'index.html'))
    assert errs == []
    assert page.eval_on_selector_all('.cap', 'els => els.length') == 24
    ctx.close()


def test_liens_internes(browser, http_base):
    ctx, page, _ = open_clean(browser, http_base + '/index.html')
    hrefs = page.eval_on_selector_all('a[href]', 'els => els.map(e => e.getAttribute("href"))')
    for h in hrefs:
        if h and h.endswith('.html'):
            r = page.request.get(http_base + '/' + h)
            assert r.ok, 'lien casse: %s (%d)' % (h, r.status)
    ctx.close()


def test_responsive(browser, http_base):
    ctx, page, _ = open_clean(browser, http_base + '/index.html')
    for w in [320, 375, 768, 1024, 1440]:
        page.set_viewport_size({'width': w, 'height': 800})
        page.wait_for_timeout(80)
        assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth + 1'), 'debordement horizontal a %d px' % w
    page.screenshot(path=os.path.join(ART, 'index_1440.png'), full_page=False)
    ctx.close()


def test_clavier(browser, http_base):
    ctx, page, _ = open_clean(browser, http_base + '/QF_capsule1_electricite_produit.html')
    page.focus('#next')
    page.keyboard.press('Enter')
    assert page.eval_on_selector_all('section', 'els => els.filter(e => !e.hidden)[0].textContent.length > 0')
    ctx.close()


def test_captures(browser, http_base):
    for f, name in [('index.html', 'portail'), ('QF_capsule6_indemnisation.html', 'capsule6'), ('QF_capsule17_flexibilite.html', 'simE')]:
        ctx, page, _ = open_clean(browser, http_base + '/' + f)
        page.screenshot(path=os.path.join(ART, name + '.png'))
        ctx.close()


# ---------------------------------------------------------------- ZIP
def test_zip_sha256_et_extraction():
    zpath = os.path.join(ROOT, 'dist', 'CapsulesQFPourTous.zip')
    assert os.path.exists(zpath), 'ZIP absent : lancer tools/build_zip.py avant les tests e2e'
    with zipfile.ZipFile(zpath) as z:
        assert z.testzip() is None
        for n in z.namelist():
            h = hashlib.sha256(z.read(n)).hexdigest()
            h_ref = hashlib.sha256(open(os.path.join(ROOT, n), 'rb').read()).hexdigest()
            assert h == h_ref, 'divergence ZIP vs depot: %s' % n
    tmp = tempfile.mkdtemp()
    try:
        with zipfile.ZipFile(zpath) as z:
            z.extractall(tmp)
        assert os.path.exists(os.path.join(tmp, 'index.html'))
        assert len(glob.glob(os.path.join(tmp, 'QF_capsule*.html'))) == 24
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_logo_accueil_affiche(browser, http_base):
    ctx, page, errs = open_clean(browser, http_base + '/index.html')
    assert errs == []
    w = page.eval_on_selector('.logos img', 'e => e.naturalWidth')
    assert w > 0, 'logo non affiche (naturalWidth=%d)' % w
    ctx.close()


def test_quiz_bouton_voir_resultat(browser, http_base):
    # quiz multi-questions avec done=null : le dernier bouton doit afficher le score sans erreur JS
    ctx, page, errs = open_clean(browser, http_base + '/QF_capsule9_coupures_programmees.html')
    for _ in range(30):
        if page.is_visible('#q1 .opt:not([disabled])'):
            break
        page.click('#next')
    assert page.is_visible('#q1 .opt:not([disabled])')
    for _ in range(30):
        if page.is_visible('#q1 .opt:not([disabled])'):
            page.click('#q1 .opt:not([disabled]) >> nth=0')
        elif page.is_visible('#nq'):
            page.click('#nq')
        else:
            break
    assert errs == [], errs
    assert 'Score :' in page.text_content('#q1')
    ctx.close()

def test_ordre_capsules(browser, http_base):
    ctx, page, errs = open_clean(browser, http_base + '/index.html')
    assert errs == []
    def visual():
        return page.evaluate("""() => [...document.querySelectorAll('#list .cap:not([hidden])')]
            .sort((a,b)=> (+getComputedStyle(a).order) - (+getComputedStyle(b).order))
            .map(e=>e.querySelector('.num').textContent)""")
    page.click('button[data-mode="dec"]')
    assert visual() == [str(i) for i in range(1, 9)], visual()
    page.click('button[data-mode="app"]')
    assert visual() == [str(i) for i in range(9, 25)], visual()
    page.click('button[data-mode="num"]')
    assert visual() == [str(i) for i in range(1, 25)], visual()
    page.click('button[data-mode="all"]')
    before = page.eval_on_selector_all('#list .cap', 'els => els.map(e => e.href)')
    page.eval_on_selector('#search', "e => { e.value='coupure'; e.dispatchEvent(new Event('input',{bubbles:true})); }")
    page.eval_on_selector('#search', "e => { e.value=''; e.dispatchEvent(new Event('input',{bubbles:true})); }")
    after = page.eval_on_selector_all('#list .cap', 'els => els.map(e => e.href)')
    assert before == after, 'la recherche ne doit pas modifier l ordre du DOM'
    ctx.close()
