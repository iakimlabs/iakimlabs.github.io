"""Feature branch smoke tests; no deployment or artifact uploads."""
from pathlib import Path
from urllib.parse import urlparse, parse_qs
import shutil
import yaml
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright

config = yaml.safe_load(Path('_data/theme.yml').read_text())
palette = config['palettes'][config['active_palette']]
root = Path('_site').resolve()
assert palette['primary'].lower() in (root / 'assets/css/theme.css').read_text().lower()
assert palette['primary'].lower() in (root / 'assets/img/favicon.svg').read_text().lower()
brand = root / 'assets/img/brand' / config['active_palette']
for name in ('logo-512.png', 'og.png'):
    assert (brand / name).read_bytes().startswith(b'\x89PNG\r\n\x1a\n'), name
home = (root / 'index.html').read_text()
assert f"/assets/img/brand/{config['active_palette']}/og.png" in home
assert f"/assets/img/brand/{config['active_palette']}/logo-512.png" in home
routes = ['/', '/apps/', '/apps/mousecrumbs/', '/apps/mousecrumbs/privacy/',
          '/web/', '/web/ifs/', '/about/', '/contact/', '/privacy/', '/404.html',
          '/robots.txt', '/sitemap.xml', '/products/', '/games/', '/engineering/', '/labs/',
          '/apps/selftape/', '/apps/sysutils/', '/apps/flutternoise/', '/apps/catchroute/',
          '/apps/marbleshift/', '/web/artemisingest/', '/journal/']
for route in routes:
    path = root / route.lstrip('/')
    if route.endswith('/'):
        path /= 'index.html'
    assert path.is_file(), route
assert not (root / 'docs').exists()
assert not (root / 'tests').exists()
assert 'com.iakimlabs.mouse_crumbs' in (root / 'apps/mousecrumbs/privacy/index.html').read_text()
assert 'developer@iakimlabs.com' in (root / 'apps/mousecrumbs/privacy/index.html').read_text()
server = ThreadingHTTPServer(('127.0.0.1', 0), partial(SimpleHTTPRequestHandler, directory=str(root)))
Thread(target=server.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{server.server_port}'
def assert_reflow(page, route, width):
    result = page.evaluate("""() => ({
      viewport: innerWidth,
      scrollWidth: document.documentElement.scrollWidth,
      offenders: Array.from(document.querySelectorAll('body *')).map(el => {
        const r = el.getBoundingClientRect();
        return {tag: el.tagName, cls: String(el.className).slice(0,120),
                left: Math.round(r.left), right: Math.round(r.right)};
      }).filter(r => r.right > innerWidth + 1 && r.right > r.left).slice(0,25)
    })""")
    assert result['scrollWidth'] <= result['viewport'], f'{route} at {width}px: {result}'

try:
    with sync_playwright() as p, TemporaryDirectory() as temp:
        chrome = shutil.which('google-chrome') or shutil.which('chromium')
        browser = p.chromium.launch(executable_path=chrome) if chrome else p.chromium.launch()
        for width in (320, 390, 1440):
            for theme in ('dark', 'light'):
                ctx = browser.new_context(viewport={'width': width, 'height': 900},
                                          color_scheme=theme, reduced_motion='reduce')
                page = ctx.new_page()
                errors = []
                page.on('pageerror', lambda error: errors.append(str(error)))
                page.goto(base, wait_until='load')
                page.wait_for_function("typeof bootstrap !== 'undefined'")
                assert not errors, errors
                assert page.locator('html').get_attribute('data-bs-theme') == theme
                assert page.locator('h1').count() == 1
                assert page.locator('h1').inner_text() == 'Ideas into reality.'
                assert page.locator('.studio-direction').count() == 4
                assert page.locator('.studio-orbit__svg:visible').count() == 1
                assert page.locator('.phone').count() == 0
                carousel = page.locator('[data-studio-carousel]')
                assert carousel.locator('[data-carousel-slide]').count() == 4
                assert carousel.locator('[data-carousel-rotation]').inner_text() == 'Play'
                assert carousel.locator('[data-carousel-slide].is-active [data-carousel-count]').inner_text() == '01 / 04'
                assert carousel.locator('[data-carousel-slide].is-active').count() == 1
                assert carousel.locator('[data-carousel-controls], [data-carousel-to], [data-carousel-prev], [data-carousel-next]').count() == 0
                for link in page.locator('main a[href]').evaluate_all('(els) => els.map(a => a.getAttribute("href"))'):
                    if link.startswith('/'):
                        assert page.request.get(base + link).ok, link
                    elif link.startswith('#'):
                        assert page.locator(link).count() == 1, link
                assert_reflow(page, '/', width)
                assert page.evaluate("""expected => {
                  const s=getComputedStyle(document.documentElement);
                  return s.getPropertyValue('--brand').trim().toLowerCase() === expected[0] &&
                    s.getPropertyValue('--brand-ink').trim().toLowerCase() === expected[1] &&
                    s.getPropertyValue('--bs-body-bg').trim().toLowerCase() === expected[2];
                }""", [palette['primary'].lower(), palette[theme]['accent'].lower(), palette[theme]['canvas'].lower()])
                page.keyboard.press('Tab')
                assert page.locator('.skip-link').evaluate('(el) => el === document.activeElement')
                assert page.locator('.skip-link').evaluate("(el) => getComputedStyle(el).outlineStyle !== 'none'")
                if width < 1200:
                    page.locator('.navbar-toggler').click()
                    page.locator('#mainNav').wait_for(state='visible')
                    assert page.locator('.navbar-toggler').get_attribute('aria-expanded') == 'true'
                    page.locator('.navbar-toggler').click()
                advance = carousel.locator('[data-carousel-advance]')
                for count in ('02 / 04', '03 / 04', '04 / 04', '01 / 04'):
                    advance.click()
                    assert carousel.locator('[data-carousel-slide].is-active [data-carousel-count]').inner_text() == count
                    assert carousel.locator('[data-carousel-slide]:not(.is-active)[inert][aria-hidden="true"]').count() == 3
                advance.focus()
                page.keyboard.press('ArrowLeft')
                assert carousel.locator('[data-carousel-slide].is-active [data-carousel-count]').inner_text() == '04 / 04'
                page.keyboard.press('ArrowLeft')
                assert carousel.locator('[data-carousel-slide].is-active a').get_attribute('href') == '/engineering/'
                assert carousel.locator('[data-carousel-slide].is-active').evaluate("(el) => getComputedStyle(el).transitionDuration") == '0s'
                assert_reflow(page, '/', width)
                page.locator('[data-theme-toggle]').click()
                other = 'light' if theme == 'dark' else 'dark'
                assert page.locator('html').get_attribute('data-bs-theme') == other, errors
                assert page.locator('[data-theme-toggle]').get_attribute('aria-pressed') == str(other == 'dark').lower()
                page.reload(wait_until='load')
                assert page.locator('html').get_attribute('data-bs-theme') == other
                page.screenshot(path=f'{temp}/home-{width}-{other}.png', full_page=True)
                for route in ('/apps/', '/games/', '/engineering/', '/labs/', '/apps/mousecrumbs/', '/web/ifs/', '/contact/', '/apps/mousecrumbs/privacy/', '/apps/selftape/', '/about/', '/journal/'):
                    assert page.goto(base+route, wait_until='load').ok, route
                    assert page.locator('h1').count() == 1, route
                    assert_reflow(page, route, width)
                assert page.goto(base + '/products/', wait_until='load').ok
                assert_reflow(page, '/products/', width)
                cards = page.locator('[data-app-grid] [data-app-card]')
                assert cards.count() == 10
                for group, count in [('game',2), ('app',4), ('engineering',2), ('labs',2), ('testing',2), ('all',10)]:
                    btn = page.locator(f'[data-filter="{group}"]')
                    btn.click()
                    assert btn.get_attribute('aria-pressed') == 'true'
                    assert page.locator('[data-app-grid] [data-app-card]:visible').count() == count, group
                page.get_by_role('searchbox', name='Search projects').fill('SelfTape')
                assert page.locator('[data-app-grid] [data-app-card]:visible').count() == 1
                page.get_by_role('searchbox', name='Search projects').fill('nonexistent-project')
                assert page.locator('[data-app-grid] [data-app-card]:visible').count() == 0
                assert page.locator('[data-empty]').is_visible()
                page.get_by_role('searchbox', name='Search projects').fill('')
                assert page.locator('[data-app-grid] [data-app-card]:visible').count() == 10
                assert page.goto(base + '/journal/', wait_until='load').ok
                assert page.locator('.journal-empty').is_visible()
                assert page.locator('nav[aria-label="Main navigation"] a[href="/journal/"]').count() == 1
                assert page.goto(base + '/contact/?subject=Tester%20for%20Mouse%20Crumbs', wait_until='load').ok
                assert page.locator('#cf-subject').input_value() == 'Tester for Mouse Crumbs'
                assert page.locator('#cf-topic').input_value() == 'Become a tester'
                assert page.locator('[data-mail-ready]').is_hidden()
                assert page.locator('[data-mail-form]').evaluate('(form) => form.checkValidity()') is False
                page.locator('#cf-name').fill('Synthetic tester')
                page.locator('#cf-msg').fill('Test & café?')
                page.locator('button[type="submit"]').click()
                assert page.locator('[data-mail-ready]').is_visible()
                draft = urlparse(page.locator('[data-mail-draft]').get_attribute('href'))
                params = parse_qs(draft.query)
                assert draft.scheme == 'mailto' and draft.path == 'developer@iakimlabs.com'
                assert params['subject'] == ['[Become a tester] Tester for Mouse Crumbs']
                assert params['body'] == ['Test & café?\n\n— Synthetic tester']
                assert not errors, errors
                print(f'PASS {width}px {theme}: navigation, focus, theme persistence, routes, reflow, screenshot')
                ctx.close()
        browser.close()
finally:
    server.shutdown()
print('PASS design smoke')
