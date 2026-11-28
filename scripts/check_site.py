#!/usr/bin/env python3
"""Validate the static site's local references and page structure; no dependencies."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
ERRORS = []
VOID = set('area base br col embed hr img input link meta param source track wbr'.split())


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.ids = set()
        self.refs = []
        self.stack = []
        self.current = 0
        self.titles = 0
        self.mains = 0
        self.h1s = 0
        self.description = False
        self.canonical = None

    def error(self, message):
        ERRORS.append(f'{self.path.name}:{self.getpos()[0]}: {message}')

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag not in VOID:
            self.stack.append(tag)
        if 'id' in attrs:
            if attrs['id'] in self.ids:
                self.error(f'duplicate id: {attrs["id"]}')
            self.ids.add(attrs['id'])
        for key in ('href', 'src'):
            if key in attrs:
                if not attrs[key]:
                    self.error(f'empty {key}')
                else:
                    self.refs.append(attrs[key])
        if tag == 'img' and not attrs.get('alt', '').strip():
            self.error('image has no descriptive alt text')
        if tag == 'img' and not all(attrs.get(x) for x in ('width', 'height')):
            self.error('image needs width and height to reserve layout space')
        if tag == 'title':
            self.titles += 1
        if tag == 'main':
            self.mains += 1
        if tag == 'h1':
            self.h1s += 1
        if attrs.get('aria-current') == 'page':
            self.current += 1
            if attrs.get('href') != self.path.name:
                self.error('active navigation points to a different page')
        if tag == 'meta' and attrs.get('name') == 'description':
            self.description = bool(attrs.get('content', '').strip())
        if tag == 'link' and attrs.get('rel') == 'canonical':
            self.canonical = attrs.get('href')

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack or self.stack[-1] != tag:
            self.error(f'unexpected closing tag: {tag}')
        else:
            self.stack.pop()


def main():
    pages = {}
    for path in sorted(ROOT.glob('*.html')):
        page = Page(path)
        page.feed(path.read_text(encoding='utf-8'))
        pages[path.resolve()] = page
        if page.stack:
            ERRORS.append(f'{path.name}: unclosed tags: {page.stack}')
        for label, count in [('title', page.titles), ('main', page.mains), ('h1', page.h1s), ('active navigation link', page.current)]:
            if count != 1:
                ERRORS.append(f'{path.name}: expected one {label}, found {count}')
        if not page.description or not page.canonical:
            ERRORS.append(f'{path.name}: missing description or canonical URL')

    checked = 0
    for path, page in pages.items():
        for ref in page.refs:
            url = urlsplit(ref)
            if url.scheme or url.netloc:
                if url.scheme not in ('http', 'https', 'mailto'):
                    ERRORS.append(f'{path.name}: unexpected URL scheme: {ref}')
                continue
            if url.path.startswith('/'):
                ERRORS.append(f'{path.name}: root-relative URL breaks project hosting: {ref}')
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if not target.is_relative_to(ROOT.resolve()):
                ERRORS.append(f'{path.name}: reference escapes website: {ref}')
            elif not target.is_file():
                ERRORS.append(f'{path.name}: missing local target: {ref}')
            elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                ERRORS.append(f'{path.name}: missing anchor: {ref}')
            checked += 1

    try:
        sitemap = ET.parse(ROOT / 'sitemap.xml')
        urls = {item.text for item in sitemap.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}
        if urls != {page.canonical for page in pages.values()}:
            ERRORS.append('sitemap.xml: URLs must match all page canonical URLs')
        if 'Sitemap: ' + pages[ROOT / 'index.html'].canonical + 'sitemap.xml' not in (ROOT / 'robots.txt').read_text():
            ERRORS.append('robots.txt: sitemap URL does not match the homepage URL')
    except (OSError, ET.ParseError) as exc:
        ERRORS.append(f'Sitemap validation failed: {exc}')

    if ERRORS:
        print('\n'.join(ERRORS), file=sys.stderr)
        return 1
    print(f'PASS: {len(pages)} pages; {checked} local references; page structure, navigation, images, and sitemap valid.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
