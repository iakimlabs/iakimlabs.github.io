"""Check the generated static site; external destination availability is not asserted."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
import json
import xml.etree.ElementTree as ET

ORIGIN = 'https://iakimlabs.com'
ROOT = Path('_site').resolve()
EXPECTED = {'/', '/apps/', '/games/', '/engineering/', '/labs/', '/products/',
            '/about/', '/journal/', '/contact/', '/privacy/', '/web/', '/web/ifs/',
            '/web/artemisingest/', '/apps/mousecrumbs/', '/apps/mousecrumbs/privacy/',
            '/apps/selftape/', '/apps/sysutils/', '/apps/flutternoise/',
            '/apps/catchroute/', '/apps/marbleshift/'}

class Document(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.ids, self.links, self.meta, self.canon, self.jsonld = [], [], {}, [], []
        self.h1 = 0
        self.main = 0
        self.title = ''
        self.in_title = False
        self.in_json = False
        self.json_text = ''
        self.missing_alt = 0
        self.feed(source)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get('id'): self.ids.append(a['id'])
        if tag == 'h1': self.h1 += 1
        if tag == 'main': self.main += 1
        if tag == 'title': self.in_title = True
        if tag == 'script' and a.get('type') == 'application/ld+json':
            self.in_json = True
            self.json_text = ''
        if tag == 'img' and 'alt' not in a: self.missing_alt += 1
        if tag in ('a', 'link') and a.get('href'):
            self.links.append(a['href'])
        if tag in ('img', 'script', 'source', 'iframe') and a.get('src'):
            self.links.append(a['src'])
        if tag == 'link' and 'canonical' in a.get('rel', '').split():
            self.canon.append(a.get('href'))
        if tag == 'meta':
            key = a.get('name') or a.get('property')
            if key: self.meta[key] = a.get('content', '')
    def handle_data(self, data):
        if self.in_title: self.title += data
        if self.in_json: self.json_text += data
    def handle_endtag(self, tag):
        if tag == 'title': self.in_title = False
        if tag == 'script' and self.in_json:
            self.in_json = False
            self.jsonld.append(self.json_text)

def file_for(path):
    p = (ROOT / unquote(path).lstrip('/')).resolve()
    if not p.is_relative_to(ROOT): raise ValueError(path)
    return p / 'index.html' if p.is_dir() else p

def route_for(path):
    rel = path.relative_to(ROOT).as_posix()
    return '/' + rel.removesuffix('index.html') if rel.endswith('/index.html') or rel == 'index.html' else '/' + rel

def run():
    pages = {route_for(p): Document(p.read_text()) for p in ROOT.rglob('*.html')}
    errors = []
    def check(ok, detail):
        if not ok: errors.append(detail)
    check(EXPECTED <= pages.keys(), f'missing routes: {EXPECTED - pages.keys()}')
    check(not (ROOT / 'docs').exists() and not (ROOT / 'tests').exists(), 'internal files exposed')
    references = 0
    for route, doc in pages.items():
        check(doc.h1 == 1 and doc.main == 1, f'{route}: headings/landmarks')
        check(bool(doc.title.strip()), f'{route}: missing title')
        check(bool(doc.meta.get('description', '').strip()), f'{route}: missing description')
        check(not doc.missing_alt, f'{route}: img without alt')
        check(not any(v > 1 for v in Counter(doc.ids).values()), f'{route}: duplicate IDs')
        if route != '/404.html':
            check(doc.canon == [ORIGIN + route], f'{route}: canonical {doc.canon}')
        else:
            check('noindex' in doc.meta.get('robots', ''), '404 must be noindex')
        for key in ('og:image', 'twitter:image'):
            check(bool(doc.meta.get(key)), f'{route}: {key} missing')
        for raw in doc.jsonld:
            try: json.loads(raw)
            except ValueError as exc: errors.append(f'{route}: invalid JSON-LD {exc}')
        for link in doc.links + [doc.meta[k] for k in ('og:image', 'twitter:image') if doc.meta.get(k)]:
            u = urlsplit(urljoin(ORIGIN + route, link))
            if u.scheme in ('mailto', 'tel'): continue
            if u.scheme != 'https':
                errors.append(f'{route}: unexpected scheme {link}')
                continue
            if u.netloc != 'iakimlabs.com': continue
            references += 1
            target = file_for(u.path)
            check(target.is_file(), f'{route}: broken {link}')
            if target.is_file() and target.suffix == '.html' and u.fragment:
                other = pages.get(route_for(target))
                check(other is not None and unquote(u.fragment) in other.ids, f'{route}: missing anchor {link}')
    sitemap = ET.parse(ROOT / 'sitemap.xml')
    urls = {el.text for el in sitemap.findall('.//{*}loc')}
    check({ORIGIN + p for p in EXPECTED} <= urls, 'sitemap missing public pages')
    check(all(u.startswith(ORIGIN + '/') and urlsplit(u).path in pages and urlsplit(u).path != '/404.html' for u in urls), f'non-page sitemap entries: {sorted(u for u in urls if urlsplit(u).path not in pages or urlsplit(u).path == "/404.html")}')
    check('Sitemap: ' + ORIGIN + '/sitemap.xml' in (ROOT / 'robots.txt').read_text(), 'robots sitemap')
    if errors:
        raise AssertionError('\n'.join(errors))
    print(f'PASS {len(pages)} HTML pages, {references} internal references, {len(urls)} sitemap URLs', flush=True)

if __name__ == '__main__':
    run()
