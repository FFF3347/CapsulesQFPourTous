# -*- coding: utf-8 -*-
"""POC variante React (react/ -> dist-react/) : le build statique autonome doit
fonctionner en file:// (hors ligne), sans erreur JS ni requête externe."""
import os

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
DIST = os.path.join(ROOT, 'dist-react', 'index.html')
pytestmark = pytest.mark.skipif(not os.path.exists(DIST), reason='dist-react non buildé (npm run build dans react/)')


def test_poc_react_hors_ligne(browser):
    ctx = browser.new_context()
    page = ctx.new_page()
    errs = []
    reqs = []
    page.on('pageerror', lambda e: errs.append(str(e)))
    page.route('**/*', lambda r: (reqs.append(r.request.url), r.abort()) if not r.request.url.startswith('file://') else r.continue_())
    page.goto('file://' + DIST)
    page.wait_for_timeout(300)
    assert errs == [], errs
    assert page.eval_on_selector_all('.cap', 'e => e.length') == 8  # défaut : Découverte
    page.click('.modes button >> nth=0')
    assert page.eval_on_selector_all('.cap', 'e => e.length') == 24
    assert page.eval_on_selector_all('.fam', 'e => e.length') == 6
    page.fill('#search', 'CMA')
    assert page.eval_on_selector_all('.cap', 'e => e.length') >= 1
    page.fill('#search', 'zzzzqqqq')
    assert page.is_visible('#noRes')
    assert reqs == [], 'requetes externes detectees: %s' % reqs[:3]
    ctx.close()
