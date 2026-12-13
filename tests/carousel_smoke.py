"""Test timed rotation, touch swipes, reduced motion and no-JS fallback."""
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from threading import Thread
import shutil
from playwright.sync_api import sync_playwright

server = ThreadingHTTPServer(('127.0.0.1', 0), partial(SimpleHTTPRequestHandler, directory=str(Path('_site').resolve())))
Thread(target=server.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{server.server_port}'
try:
    with sync_playwright() as p:
        chrome = shutil.which('google-chrome') or shutil.which('chromium')
        browser = p.chromium.launch(executable_path=chrome) if chrome else p.chromium.launch()
        ctx = browser.new_context(viewport={'width':390,'height':844}, has_touch=True, is_mobile=True)
        page = ctx.new_page()
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.clock.install()
        page.goto(base, wait_until='load')
        assert not errors, errors
        assert page.locator('[data-carousel-controls]').is_visible()
        box = page.locator('[data-studio-carousel]')
        counter = box.locator('[data-carousel-count]:visible')
        assert counter.inner_text() == '01 / 04'
        assert box.locator('[data-carousel-rotation]').inner_text() == 'Pause'
        page.clock.fast_forward(6100)
        assert counter.inner_text() == '02 / 04'
        box.locator('[data-carousel-rotation]').click()
        assert box.locator('[data-carousel-rotation]').inner_text() == 'Play'
        page.clock.fast_forward(12000)
        assert counter.inner_text() == '02 / 04'
        art = box.locator('[data-carousel-art]:visible')
        art.scroll_into_view_if_needed()
        bounds = art.bounding_box()
        x, y = bounds['x'] + bounds['width'] * .75, bounds['y'] + bounds['height'] * .5
        cdp = ctx.new_cdp_session(page)
        cdp.send('Input.dispatchTouchEvent', {'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
        cdp.send('Input.dispatchTouchEvent', {'type':'touchMove','touchPoints':[{'x':x-80,'y':y}]})
        cdp.send('Input.dispatchTouchEvent', {'type':'touchEnd','touchPoints':[]})
        assert counter.inner_text() == '03 / 04'
        page.clock.fast_forward(12000)
        assert counter.inner_text() == '03 / 04'
        box.locator('[data-carousel-rotation]').click()
        page.mouse.move(0, 0)
        page.clock.fast_forward(6100)
        assert counter.inner_text() == '04 / 04'
        assert not errors, errors
        ctx.close()

        ctx = browser.new_context(reduced_motion='reduce')
        page = ctx.new_page()
        page.clock.install()
        page.goto(base, wait_until='load')
        page.clock.fast_forward(20000)
        assert page.locator('[data-carousel-count]:visible').inner_text() == '01 / 04'
        assert page.locator('[data-carousel-rotation]').inner_text() == 'Play'
        ctx.close()

        ctx = browser.new_context(java_script_enabled=False)
        page = ctx.new_page()
        page.goto(base)
        assert page.locator('[data-carousel-slide]:visible').count() == 1
        assert page.locator('[data-carousel-slide]:visible a').get_attribute('href') == '/apps/'
        assert page.locator('[data-carousel-controls]').is_hidden()
        assert page.locator('[data-carousel-count]:visible').count() == 0
        ctx.close()
        browser.close()
finally:
    server.shutdown()
print('PASS carousel timer, pause, restart, touch, reduced motion, no-script fallback')
