"""Test: website SEO sitemap canonical indexability static HTML.

Python 3 standard library. Supply a built site directory and public HTTPS origin.
Only supports sitemap.xml with same-origin, ASCII, unencoded directory routes
ending in / or explicit .html files. Checks HTML canonical and robots/googlebot
noindex/none; does not verify live redirects, response headers, robots.txt, dynamic
routes, sitemap indexes or actual search engine indexing. Do not treat noindex
as access control. Run after build and before deployment, then check live separately.
"""
import argparse
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.canonicals = []
        self.noindex = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'link' and 'canonical' in (a.get('rel') or '').lower().split():
            self.canonicals.append(a.get('href'))
        if tag == 'meta' and (a.get('name') or '').lower() in ('robots', 'googlebot'):
            directives = re.split(r'[,\s]+', (a.get('content') or '').lower())
            self.noindex |= bool({'noindex', 'none'}.intersection(directives))


def check(root, origin):
    root = Path(root).resolve()
    u = urlsplit(origin)
    if u.scheme != 'https' or not u.netloc or u.username or u.password or u.path or u.query or u.fragment:
        raise ValueError('origin must be https://host without trailing slash')
    ns = '{http://www.sitemaps.org/schemas/sitemap/0.9}'
    tree = ET.parse(root / 'sitemap.xml').getroot()
    if tree.tag != ns + 'urlset':
        raise ValueError('expected sitemap urlset')
    urls = [e.text or '' for e in tree.findall(f'{ns}url/{ns}loc')]
    if not urls or len(urls) != len(set(urls)):
        raise ValueError('empty or duplicate sitemap URLs')
    for url in urls:
        v = urlsplit(url)
        if (v.scheme, v.netloc) != (u.scheme, u.netloc) or v.query or v.fragment:
            raise ValueError(f'not a same-origin page URL: {url}')
        path = v.path
        if not re.fullmatch(r'/[A-Za-z0-9_./-]*', path) or '//' in path or any(x in ('.', '..') for x in path.split('/')):
            raise ValueError(f'unsupported path: {path}')
        if path.endswith('/'):
            path += 'index.html'
        elif not path.endswith('.html'):
            raise ValueError(f'unsupported route: {path}')
        file = (root / path.lstrip('/')).resolve()
        if root not in file.parents:
            raise ValueError('path escapes site directory')
        page = Page()
        page.feed(file.read_text(encoding='utf-8'))
        page.close()
        if page.canonicals != [url] or page.noindex:
            raise ValueError(f'canonical or indexability mismatch: {url}')
    return len(urls)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('built_site', type=Path)
    p.add_argument('origin')
    args = p.parse_args()
    try:
        print(f'PASS: {check(args.built_site, args.origin)} sitemap URLs')
    except (ValueError, OSError, ET.ParseError) as e:
        p.exit(1, f'FAIL: {e}\n')
