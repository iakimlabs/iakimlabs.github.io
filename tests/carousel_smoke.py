"""Test cross-fade, timer, desktop click, real touch swipes, reduced motion and no-JS."""
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from threading import Thread
import shutil
from playwright.sync_api import sync_playwright

server = ThreadingHTTPServer(('127.0.0.1', 0), partial(SimpleHTTPRequestHandler, directory=str(Path('_site').resolve())))
Thread(target=server.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{server.server_port}'

def open_page(ctx):
    page = ctx.new_page()
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.clock.install()
    page.goto(base, wait_until='load')
    assert not errors, errors
    box = page.locator('[data-studio-carousel]')
    assert box.locator('[data-carousel-controls], [data-carousel-to], [data-carousel-prev], [data-carousel-next]').count() == 0
    return page, box, errors

def count(box):
    return box.locator('[data-carousel-slide].is-active [data-carousel-count]').inner_text()

def swipe(ctx, page, art, delta):
    art.scroll_into_view_if_needed()
    bounds = art.bounding_box()
    x, y = bounds['x'] + bounds['width'] * (.7 if delta < 0 else .3), bounds['y'] + bounds['height'] * .5
    cdp = ctx.new_cdp_session(page)
    cdp.send('Input.dispatchTouchEvent', {'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
    cdp.send('Input.dispatchTouchEvent', {'type':'touchMove','touchPoints':[{'x':x+delta,'y':y}]})
    cdp.send('Input.dispatchTouchEvent', {'type':'touchEnd','touchPoints':[]})
    cdp.detach()

try:
    with sync_playwright() as p:
        chrome = shutil.which('google-chrome') or shutil.which('chromium')
        browser = p.chromium.launch(executable_path=chrome) if chrome else p.chromium.launch()
        ctx = browser.new_context(viewport={'width':1440,'height':900})
        page, box, errors = open_page(ctx)
        advance = box.locator('[data-carousel-advance]')
        active = box.locator('[data-carousel-slide].is-active')
        assert count(box) == '01 / 04'
        assert active.evaluate("(el) => getComputedStyle(el).transitionProperty") == 'opacity, visibility'
        assert active.evaluate("(el) => getComputedStyle(el).transitionDuration") == '0.45s, 0s'
        page.clock.fast_forward(6100)
        assert count(box) == '02 / 04'
        advance.click()
        assert count(box) == '03 / 04'
        advance.click()
        assert count(box) == '04 / 04'
        advance.click()
        assert count(box) == '01 / 04'
        page.mouse.move(0, 0)
        page.clock.fast_forward(6100)
        assert count(box) == '02 / 04'
        assert not errors, errors
        ctx.close()

        ctx = browser.new_context(viewport={'width':390,'height':844}, has_touch=True, is_mobile=True)
        page, box, errors = open_page(ctx)
        advance = box.locator('[data-carousel-advance]')
        assert count(box) == '01 / 04'
        swipe(ctx, page, advance, -80)
        assert count(box) == '02 / 04'
        swipe(ctx, page, advance, 80)
        assert count(box) == '01 / 04'
        advance.tap()
        assert count(box) == '01 / 04', 'tap must not advance'
        page.clock.fast_forward(6100)
        assert count(box) == '02 / 04'
        assert not errors, errors
        ctx.close()

        ctx = browser.new_context(reduced_motion='reduce')
        page, box, errors = open_page(ctx)
        page.clock.fast_forward(20000)
        assert count(box) == '01 / 04'
        advance = box.locator('[data-carousel-advance]')
        advance.focus()
        page.keyboard.press('Enter')
        assert count(box) == '02 / 04'
        page.keyboard.press('ArrowLeft')
        assert count(box) == '01 / 04'
        rotation = box.locator('[data-carousel-rotation]')
        assert rotation.inner_text() == 'Play'
        rotation.focus()
        assert rotation.evaluate("(el) => el.getBoundingClientRect().width > 10")
        assert not errors, errors
        ctx.close()

        ctx = browser.new_context(java_script_enabled=False)
        page = ctx.new_page()
        page.goto(base)
        assert page.locator('[data-carousel-slide]:visible').count() == 1
        assert page.locator('[data-carousel-slide]:visible a').get_attribute('href') == '/apps/'
        assert page.locator('[data-carousel-advance]').is_hidden()
        assert page.locator('[data-carousel-rotation]').is_hidden()
        assert page.locator('[data-carousel-count]:visible').count() == 0
        ctx.close()
        browser.close()
finally:
    server.shutdown()
print('PASS carousel fade, timer, click, touch, reduced motion, keyboard and no-script fallback')
