# -*- coding: utf-8 -*-
"""Fixtures communes (session) : navigateur Chromium et serveur HTTP local (loopback).
PLAYWRIGHT_EXECUTABLE / PLAYWRIGHT_LD_LIBRARY_PATH permettent un binaire alternatif."""
import http.server
import os
import socketserver
import threading

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


@pytest.fixture(scope='session')
def http_base():
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
        def __init__(self, *a, **k):
            super().__init__(*a, directory=ROOT, **k)
    with socketserver.TCPServer(('127.0.0.1', 0), H) as srv:
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        yield 'http://127.0.0.1:%d' % srv.server_address[1]
        srv.shutdown()


@pytest.fixture(scope='session')
def browser():
    from playwright.sync_api import sync_playwright
    exe = os.environ.get('PLAYWRIGHT_EXECUTABLE')
    env = dict(os.environ)
    if os.environ.get('PLAYWRIGHT_LD_LIBRARY_PATH'):
        env['LD_LIBRARY_PATH'] = os.environ['PLAYWRIGHT_LD_LIBRARY_PATH']
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=exe, env=env if exe else None)
        yield b
        b.close()
