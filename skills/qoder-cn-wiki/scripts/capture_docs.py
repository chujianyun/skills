#!/usr/bin/env python3
"""Capture the simplified-Chinese Qoder CN navigation into a Baize staging directory."""

from __future__ import annotations

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import gzip
import hashlib
from html import unescape
import json
from pathlib import Path
import posixpath
import re
import sys
import unicodedata
from urllib.parse import quote, unquote, urljoin, urlsplit
from urllib.request import Request, urlopen
from xml.etree import ElementTree

ORIGIN = 'https://docs.qoder.cn'
ENTRY = '/cli/overview'
DOC_INDEX = re.compile(r'^- \[(.+?)\]\(https://docs\.qoder\.cn/([^\s)]+)\.md\)', re.M)
LINK = re.compile(r'(!?\[[^\]\n]*\]\()(<[^>\n]+>|[^\s)]+)(\))')
FENCE = re.compile(r'^[ \t]*(\x60{3,}|~{3,})(.*)$')
ALERTS = {'Note': '说明', 'Tip': '提示', 'Warning': '警告', 'Info': '信息'}


def fetch(url: str) -> tuple[bytes, str]:
    parts = urlsplit(url)
    if parts.scheme != 'https' or parts.username or parts.password:
        raise ValueError('Expected an unauthenticated HTTPS URL')
    if re.search(r'(?i)(?:token|signature|credential|secret|expires)=', parts.query):
        raise ValueError('Credential-bearing URL cannot be fetched')
    for attempt in range(3):
        try:
            req = Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urlopen(req, timeout=18) as response:
                data = response.read()
                mime = response.headers.get_content_type()
            if data.startswith(b'\x1f\x8b'):
                data = gzip.decompress(data)
            return data, mime
        except OSError:
            if attempt == 2:
                raise
    raise RuntimeError('Unreachable retry state')


def get_text(url: str) -> str:
    return fetch(url)[0].decode('utf-8')


def navigation(html: str) -> dict:
    for flight in re.finditer(r'<script[^>]*>self\.__next_f\.push\((\[1,.*?\])\)</script>', html, re.S):
        try:
            data = json.loads(flight[1])[1]
        except ValueError:
            continue
        marker = '"navigation":'
        start = data.find(marker)
        if start == -1:
            continue
        config, _ = json.JSONDecoder().raw_decode(data[start + len(marker):])
        for locale in config.get('languages', []):
            if locale.get('language') == 'zh' and locale.get('tabs'):
                return locale
    raise ValueError('Could not read the official simplified-Chinese tab and sidebar tree')


def discover() -> tuple[dict[str, list[tuple[str, ...]]], dict[str, str]]:
    with ThreadPoolExecutor(max_workers=3) as executor:
        html, index, sitemap = executor.map(
            get_text, (ORIGIN + ENTRY, ORIGIN + '/llms.txt', ORIGIN + '/sitemap.xml')
        )
    titles = {path: unescape(title) for title, path in DOC_INDEX.findall(index)}
    sitemap_paths = {
        element.text.removeprefix(ORIGIN + '/')
        for element in ElementTree.fromstring(sitemap).findall('./{*}url/{*}loc')
        if element.text and element.text.startswith(ORIGIN + '/')
        and not element.text.startswith(ORIGIN + '/en/')
    }
    paths = {}

    def visit(nodes, parents):
        for node in nodes:
            if isinstance(node, str):
                paths.setdefault(node, []).append(parents)
            else:
                visit(node['pages'], (*parents, node['group']))

    tabs = navigation(html)['tabs']
    for tab in tabs:
        visit(tab['groups'], (tab['tab'],))
    if not paths or not titles or not sitemap_paths:
        raise ValueError('An official discovery source was empty')
    unplaced = (titles.keys() | sitemap_paths) - paths.keys()
    if unplaced:
        raise ValueError(f'Official index or sitemap has routes missing from navigation: {sorted(unplaced)}')
    nav_only = paths.keys() - (titles.keys() | sitemap_paths)
    print(
        f'MAPPED: {len(tabs)} tabs, {len(paths)} unique pages; '
        f'index={len(titles)}, sitemap={len(sitemap_paths)}, navigation-only={len(nav_only)}',
        flush=True,
    )
    return paths, titles


def read_page(path: str) -> str:
    data, mime = fetch(ORIGIN + '/' + path + '.md')
    if mime != 'text/markdown':
        raise ValueError(f'Expected official Markdown, received {mime}')
    return data.decode('utf-8')


def safe_name(value: str) -> str:
    name = re.sub(r'[<>:"/\\|?*\x00-\x1f]', ' - ', unicodedata.normalize('NFC', value))
    name = ' '.join(name.split()).strip(' .')
    if not name:
        raise ValueError('Empty navigation name')
    return name


def outside_code(text: str, transform) -> str:
    output = []
    prose = []
    fence = None
    for line in text.splitlines(keepends=True):
        marker = FENCE.match(line)
        if fence:
            output.append(line)
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
        elif marker:
            output.extend((transform(''.join(prose)), line))
            prose.clear()
            fence = marker[1]
        else:
            prose.append(line)
    if fence:
        raise ValueError('Unclosed Markdown code fence')
    output.append(transform(''.join(prose)))
    return ''.join(output)


def markdown_prose(text: str) -> str:
    def attribute(tag, key):
        match = re.search(r'\b' + key + r'\s*=\s*"([^"]*)"', tag)
        return unescape(match[1]) if match else ''

    def image(match):
        alt = attribute(match[0], 'alt').replace(']', r'\]')
        src = attribute(match[0], 'src')
        return f'![{alt}](<{src}>)' if src else match[0]

    def heading(match):
        title = attribute(match[0], 'title')
        return '\n\n#### ' + title + '\n\n' if title else '\n'

    def card(match):
        title = attribute(match[1], 'title')
        href = attribute(match[1], 'href')
        heading = f'[{title}](<{href}>)' if title and href else title
        body = (match[2] or '').strip()
        return '\n\n' + '\n\n'.join(part for part in (heading, body) if part) + '\n\n'

    def alert(match):
        lines = match[2].strip().splitlines()
        return f'\n\n> **{ALERTS[match[1]]}**\n>\n' + '\n'.join('> ' + line if line else '>' for line in lines) + '\n\n'

    text = re.sub(r'<img\b[^\n]*?>', image, text)
    text = re.sub(r'<(?:a|div)\s+id="([^"]+)"[^>\n]*?/\s*>', r'<a id="\1"></a>', text)
    text = re.sub(r'<(Tab|Step|Accordion)\b[^>]*>', heading, text)
    text = re.sub(r'<Card(?=[\s/>])([^>]*?)(?:/\s*>|>(.*?)</Card>)', card, text, flags=re.S)
    text = re.sub(r'</?(?:Tabs|Tab|Steps|Step|Accordion|CodeGroup|CardGroup|Columns|Frame)\s*>', '\n', text)
    return re.sub(r'<(Note|Tip|Warning|Info)>\s*(.*?)\s*</\1>', alert, text, flags=re.S)


def make_page(path, headings, titles, raw):
    prefix = r'\A(?:> ## Documentation Index\r?\n(?:>[^\n]*\n)+\s*)?'
    text = re.sub(prefix, '', raw).strip()
    match = re.search(r'^# ([^\n]+)', text, re.M)
    if not match or not text[match.end():].strip():
        raise ValueError('Missing title or body')
    title = titles.get(path, match[1])
    summary = re.match(r'\s*> ([^\n]+)', text[match.end():])
    return {
        'title': title,
        'source_url': ORIGIN + '/' + path,
        'source_path': '/' + path,
        'local_path': '/'.join(safe_name(value) for value in (*headings, title)) + '.md',
        'summary': summary[1] if summary else '',
        'keywords': [*headings[1:], path.rsplit('/', 1)[-1]],
    }, outside_code(text + '\n', markdown_prose)


def asset_name(url):
    filename = safe_name(unquote(urlsplit(url).path.rsplit('/', 1)[-1]))
    digest = hashlib.sha256(url.encode()).hexdigest()[:16]
    return f'images/{digest}-{filename}'


def link_url(source_url, target):
    return urljoin(source_url, unescape(target.strip('<>')))


def capture(staging, cache=None):
    nav, titles = discover()

    def capture_page(path):
        try:
            cached = cache / (path + '.md') if cache else None
            raw = cached.read_text() if cached and cached.is_file() else read_page(path)
            return make_page(path, nav[path][0], titles, raw)
        except (OSError, ValueError) as error:
            raise ValueError(f'{path}: {error}') from error

    with ThreadPoolExecutor(max_workers=9) as executor:
        captured = list(executor.map(capture_page, nav))
    print(f'CAPTURED: {len(captured)}/{len(nav)} Markdown pages', flush=True)

    canonical = {}
    used = set()
    for page, _ in captured:
        local = page['local_path']
        if local.casefold() in used:
            suffix = page['source_path'].rsplit('/', 1)[-1]
            local = local.removesuffix('.md') + ' (' + safe_name(suffix) + ').md'
        if local.casefold() in used:
            raise ValueError(f'Duplicate Markdown destination: {local}')
        used.add(local.casefold())
        page['local_path'] = local
        canonical[page['source_path']] = local

    image_urls = set()
    for page, text in captured:
        def collect(prose):
            for match in LINK.finditer(prose):
                if match[1].startswith('!'):
                    url = link_url(page['source_url'], match[2])
                    if url.startswith('https://'):
                        image_urls.add(url)
            return prose

        outside_code(text, collect)

    def download(url):
        data, mime = fetch(url)
        if not data or not mime.startswith('image/'):
            raise ValueError(f'Expected an image at {url}, received {mime}')
        local = asset_name(url)
        target = staging / 'assets' / local
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        return url, local

    print(f'IMAGES: downloading {len(image_urls)} unique figure URLs', flush=True)
    with ThreadPoolExecutor(max_workers=9) as executor:
        assets = dict(executor.map(download, sorted(image_urls)))

    for page, text in captured:
        def rewrite(prose):
            def replace(match):
                target = match[2].strip('<>')
                absolute = link_url(page['source_url'], target)
                parsed = urlsplit(absolute)
                path = unquote(parsed.path).rstrip('/').removesuffix('.md')
                parent = posixpath.dirname(page['local_path'])
                if match[1].startswith('!') and absolute in assets:
                    destination = posixpath.relpath('../assets/' + assets[absolute], parent)
                elif parsed.netloc == 'docs.qoder.cn' and path in canonical and not target.startswith('#'):
                    destination = posixpath.relpath(canonical[path], parent)
                    if parsed.fragment:
                        destination += '#' + parsed.fragment
                elif target.startswith('#'):
                    destination = target
                elif parsed.scheme in {'http', 'https'}:
                    destination = absolute
                else:
                    return match[0]
                return match[1] + quote(destination, safe=":/%#?&=@;,+!$'~-_.[]") + match[3]

            return LINK.sub(replace, prose)

        output = outside_code(text, rewrite)
        target = staging / 'docs' / page['local_path']
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(output, encoding='utf-8')

    inventory = {
        'schema_version': 1,
        'source_root': ORIGIN,
        'coverage': {
            'discovered': len(nav),
            'captured': len(captured),
            'failed': [],
            'excluded': [
                {'url': ORIGIN + '/en/', 'reason': '英文站点'},
                {'url': 'https://docs.qoder.com/', 'reason': '国际版 Qoder'},
                {'url': 'https://changelog.qoder.cn/', 'reason': '顶栏外部站点，非简体中文文档导航页'},
            ],
        },
        'pages': [page for page, _ in captured],
        'assets': [{'source_url': url, 'local_path': local} for url, local in sorted(assets.items())],
    }
    inventory_file = staging / '.inventory.tmp'
    inventory_file.write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    inventory_file.replace(staging / 'inventory.json')
    print(f'READY: {len(captured)} pages, {len(assets)} images', flush=True)
    counts = Counter(page['local_path'].split('/')[0] for page, _ in captured)
    for tab, count in counts.items():
        print(f'  {tab}: {count}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--staging-dir', type=Path, required=True)
    parser.add_argument('--source-cache', type=Path, help='Reuse previously downloaded raw Markdown during a retry.')
    args = parser.parse_args()
    if not args.staging_dir.is_dir() or any(args.staging_dir.iterdir()):
        parser.error('--staging-dir must be an existing empty directory')
    try:
        capture(args.staging_dir, args.source_cache)
    except (OSError, ValueError) as error:
        print(f'CAPTURE FAILED: {error}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
