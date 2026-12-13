"""Automated accessibility and Lighthouse lab audit. No production requests or uploads."""
import json
import os
import shutil
import subprocess
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
from playwright.sync_api import sync_playwright

server = ThreadingHTTPServer(('127.0.0.1', 0), partial(SimpleHTTPRequestHandler, directory=str(Path('_site').resolve())))
Thread(target=server.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{server.server_port}'
chrome = shutil.which('google-chrome') or shutil.which('chromium')
routes = ['/', '/products/', '/apps/', '/games/', '/engineering/', '/labs/', '/about/',
          '/journal/', '/contact/', '/privacy/', '/apps/mousecrumbs/',
          '/apps/mousecrumbs/privacy/', '/apps/selftape/', '/web/ifs/', '/web/artemisingest/']
errors = []
try:
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=chrome) if chrome else p.chromium.launch()
        for width in (320, 1440):
            for theme in ('light', 'dark'):
                ctx = browser.new_context(viewport={'width': width, 'height': 900}, color_scheme=theme, reduced_motion='reduce')
                page = ctx.new_page()
                for route in routes:
                    page.goto(base + route, wait_until='load')
                    page.add_script_tag(path=os.environ['AXE_PATH'])
                    result = page.evaluate("""async () => {
                        const r = await axe.run(document, {runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});
                        return {violations:r.violations.map(v=>({id:v.id, nodes:v.nodes.map(n=>({target:n.target,summary:n.failureSummary}))})), incomplete:r.incomplete.map(v=>v.id)};
                    }""")
                    if result['violations']:
                        errors.append(f'{width} {theme} {route}: {json.dumps(result["violations"], ensure_ascii=False)}')
                    print(f'AXE {width} {theme} {route}: {len(result["violations"])} violations; manual checks {result["incomplete"]}', flush=True)
                ctx.close()
        ctx = browser.new_context(java_script_enabled=False)
        page = ctx.new_page()
        page.goto(base + '/contact/')
        assert page.locator('[data-mail-submit]').is_disabled()
        assert page.locator('noscript a[href="mailto:developer@iakimlabs.com"]').count() == 1
        ctx.close()
        browser.close()
    with TemporaryDirectory() as temp:
        for mode in ('mobile', 'desktop'):
            output = Path(temp) / f'{mode}.json'
            args = [os.environ['LIGHTHOUSE_PATH'], base + '/', '--only-categories=performance',
                    '--output=json', f'--output-path={output}', '--quiet', '--chrome-flags=--headless --no-sandbox']
            if mode == 'desktop': args.append('--preset=desktop')
            subprocess.run(args, check=True, timeout=180, env={**os.environ, **({'CHROME_PATH': chrome} if chrome else {})})
            report = json.loads(output.read_text())
            if report.get('runtimeError'): raise AssertionError(report['runtimeError'])
            a = report['audits']
            lcp = a['largest-contentful-paint']['numericValue']
            cls = a['cumulative-layout-shift']['numericValue']
            print(f'LIGHTHOUSE {mode}: score={report["categories"]["performance"]["score"]}; LCP={lcp:.0f}ms; CLS={cls:.3f}; TBT={a["total-blocking-time"]["numericValue"]:.0f}ms', flush=True)
            print('LIGHTHOUSE diagnostics:', json.dumps({k: a[k].get('details', a[k].get('displayValue')) for k in ('lcp-breakdown-insight','render-blocking-insight','font-display-insight','network-dependency-tree-insight') if k in a})[:12000], flush=True)
            if lcp > 2500 or cls > .1: errors.append(f'{mode} Lighthouse target missed: LCP={lcp:.0f}ms CLS={cls:.3f}')
    if errors: raise AssertionError('\n'.join(errors))
    print('PASS automated accessibility and performance targets', flush=True)
finally:
    server.shutdown()
