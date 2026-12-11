# -*- coding: utf-8 -*-
"""Audit de rapidité : temps de chargement (HTTP local + file://), tailles, erreurs JS
sur les 27 pages. Sortie JSON sur stdout."""
import glob, json, os, threading, http.server, socketserver, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)


def main():
    from playwright.sync_api import sync_playwright
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
        def __init__(self, *a, **k): super().__init__(*a, directory=ROOT, **k)
    srv = socketserver.TCPServer(('127.0.0.1', 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = 'http://127.0.0.1:%d' % srv.server_address[1]
    env = dict(os.environ)
    if os.environ.get('PLAYWRIGHT_LD_LIBRARY_PATH'):
        env['LD_LIBRARY_PATH'] = os.environ['PLAYWRIGHT_LD_LIBRARY_PATH']
    pages = ['index.html', 'bilan-avance.html', 'diagnostic.html'] + \
        sorted(os.path.basename(p) for p in glob.glob('QF_capsule*.html'))
    res = {}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get('PLAYWRIGHT_EXECUTABLE') or None, env=env)
        for mode, proto in [('http', base + '/'), ('file', 'file://' + ROOT + '/')]:
            tot, errs = 0, 0
            per = {}
            for pg in pages:
                ctx = b.new_context()
                page = ctx.new_page()
                e = []
                page.on('pageerror', lambda x: e.append(str(x)))
                t0 = time.time()
                page.goto(proto + pg)
                page.wait_for_load_state('domcontentloaded')
                dt = (time.time() - t0) * 1000
                per[pg] = {'ms': round(dt), 'octets': os.path.getsize(pg), 'errs': len(e)}
                tot += dt
                errs += len(e)
                ctx.close()
            res[mode] = {'pages': per, 'total_ms': round(tot), 'nb': len(pages), 'errs': errs}
        b.close()
    srv.shutdown()
    ms_h = [v['ms'] for v in res['http']['pages'].values()]
    ms_f = [v['ms'] for v in res['file']['pages'].values()]
    sz = [v['octets'] for v in res['http']['pages'].values()]
    out = {
        'http': {'moy_ms': sum(ms_h) // len(ms_h), 'min_ms': min(ms_h), 'max_ms': max(ms_h),
                 'errs': res['http']['errs'], 'taille_totale_kO': sum(sz) // 1024},
        'file': {'moy_ms': sum(ms_f) // len(ms_f), 'min_ms': min(ms_f), 'max_ms': max(ms_f),
                 'errs': res['file']['errs']},
        'zip_kO': os.path.getsize('dist/CapsulesQFPourTous.zip') // 1024,
        'zip_fichiers': len(zipfile.ZipFile('dist/CapsulesQFPourTous.zip').namelist()),
    }
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    import zipfile
    main()
