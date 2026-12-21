"""Read the public navigation map and optionally cache official Markdown locally."""

import argparse
import gzip
import re
import sqlite3
import sys
import time
from pathlib import Path
from urllib.parse import quote, urlsplit
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
HOST = "https://developers.weixin.qq.com"
CACHE = Path.home() / ".cache" / "wechat-miniprogram-wiki" / "pages.sqlite3"


def entries(prefix=""):
    for row in (ROOT / "references/pages.tsv").read_text(encoding="utf-8").splitlines():
        name, route = row.split("\t")
        path = Path(name)
        if path.is_absolute() or ".." in path.parts or not route.startswith("/miniprogram/"):
            raise ValueError("Invalid catalog entry")
        section = "开发" if route.startswith("/miniprogram/dev/") else path.parts[0]
        if not prefix or prefix == section or name.startswith(prefix.rstrip("/") + "/"):
            yield path, HOST + quote(route, safe="/%")


def fetch(url):
    md = url + "index.md" if url.endswith("/") else url.removesuffix(".html") + ".md"
    with urlopen(md, timeout=25) as response:
        if urlsplit(response.url).netloc != urlsplit(HOST).netloc:
            raise ValueError("Unexpected redirect")
        data = response.read()
    if data.startswith(b"\x1f\x8b"):
        data = gzip.decompress(data)
    body = data.decode("utf-8").strip()
    if not body or re.search(r"<!doctype|<html", body[:200], re.I):
        raise ValueError("Expected Markdown")
    return body


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prefix", default="")
    parser.add_argument("--page", help="Read one cached page by catalog path")
    parser.add_argument("--download", action="store_true")
    parser.add_argument("--refresh", action="store_true", help="Replace cached text after successful fetch")
    args = parser.parse_args()
    pages = dict(entries(args.prefix))
    if not pages:
        parser.error("Unknown section")
    if args.page:
        path = Path(args.page)
        if path not in pages:
            parser.error("Unknown page")
        if not args.download:
            if not CACHE.is_file():
                parser.error("No cache. Open " + pages[path])
            with sqlite3.connect(CACHE.as_uri() + "?mode=ro", uri=True) as db:
                row = db.execute("SELECT body FROM docs WHERE url=?", (pages[path],)).fetchone()
            if not row:
                parser.error("Not cached. Open " + pages[path])
            print(row[0])
            return 0
        pages = {path: pages[path]}
    if not args.download:
        print(f"{len(pages)} pages. Preview only. Add --download to fetch.")
        return 0
    CACHE.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    done = skipped = errors = consecutive = 0
    with sqlite3.connect(CACHE) as db:
        db.execute("CREATE TABLE IF NOT EXISTS docs(url TEXT PRIMARY KEY, body TEXT NOT NULL)")
        for url in pages.values():
            if not args.refresh and db.execute("SELECT 1 FROM docs WHERE url=?", (url,)).fetchone():
                skipped += 1
                continue
            try:
                body = fetch(url)
            except (OSError, ValueError) as exc:
                print(url, exc, file=sys.stderr)
                errors += 1
                consecutive += 1
                if consecutive >= 3 or getattr(exc, "code", None) in (401, 403, 429):
                    break
            else:
                db.execute("INSERT OR REPLACE INTO docs VALUES (?, ?)", (url, body))
                db.commit()
                done += 1
                consecutive = 0
            time.sleep(0.2)
    print(f"total={len(pages)} fetched={done} skipped={skipped} failed={errors}")
    return int(errors > 0)


if __name__ == "__main__":
    sys.exit(main())
