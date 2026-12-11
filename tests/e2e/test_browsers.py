# -*- coding: utf-8 -*-
"""Smoke multi-navigateurs (LOT 4 V2.2 RC2) : ouvre le portail et une capsule,
verifie l'absence d'erreur JS et la navigation, sur chaque navigateur disponible.

Navigateurs testes selon la variable BROWSERS (defaut: chromium).
Ex. local : BROWSERS="chromium firefox webkit" python3 -m pytest tests/e2e/test_browsers.py
En CI (ubuntu-latest, deps systeme presentes) : les trois sont installes.
"""
import os

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
BROWSERS = os.environ.get('BROWSERS', 'chromium').split()


@pytest.mark.parametrize('bname', BROWSERS)
def test_smoke_navigateur(bname, http_base):
    from playwright.sync_api import sync_playwright
    env = dict(os.environ)
    if os.environ.get('PLAYWRIGHT_LD_LIBRARY_PATH'):
        env['LD_LIBRARY_PATH'] = os.environ['PLAYWRIGHT_LD_LIBRARY_PATH']
    with sync_playwright() as p:
        browser = getattr(p, bname).launch(executable_path=os.environ.get('PLAYWRIGHT_EXECUTABLE') or None, env=env)
        ctx = browser.new_context()
        page = ctx.new_page()
        errs = []
        page.on('pageerror', lambda e: errs.append(str(e)))
        page.goto(http_base + '/index.html')
        assert page.eval_on_selector_all('.cap', 'els => els.length') == 24
        page.goto(http_base + '/QF_capsule2_coupures_perturbations.html')
        n = page.eval_on_selector_all('section', 'els => els.length')
        for _ in range(n - 1):
            page.click('#next')
        assert 'Recommencer' in page.text_content('#next')
        assert errs == [], '%s: %s' % (bname, errs)
        browser.close()
