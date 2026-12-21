#!/usr/bin/env python3
"""Search a generated Wiki Skill's Markdown corpus without dependencies."""

from __future__ import annotations

import argparse
import re
import sys
import sqlite3
from catalog import CACHE, ROOT, entries
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Match:
    score: int
    path: Path
    snippets: list[tuple[int, str]]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="Keywords, an exact product term, or an API/class name")
    parser.add_argument(
        "--prefix",
        default="",
        help="Limit to a section or directory, e.g. 开发, API, 运营",
    )
    parser.add_argument("--max-results", type=int, default=8)
    parser.add_argument("--snippets", type=int, default=3)
    return parser.parse_args()


def tokenize(query: str) -> list[str]:
    return [part.casefold() for part in re.findall(r"[\w.-]+", query) if len(part) > 1]


def score_file(
    path: Path,
    text: str,
    url: str,
    query: str,
    terms: list[str],
    snippet_limit: int,
) -> Match | None:
    relative = path
    relative_text = relative.as_posix().casefold()
    folded = text.casefold()
    headings = "\n".join(
        line for line in folded.splitlines() if line.lstrip().startswith("#")
    )
    phrase = query.casefold().strip()

    score = 18 if phrase in url.rsplit("/", 1)[-1].casefold() else 0
    # Prefer the exact reference over mock examples and compatibility guides.
    name = (relative.parent.name if relative.stem == "index" else relative.stem).casefold()
    if name == phrase or name in terms:
        score += 65
    if relative.parts[0] == "服务端" and any(
        "接口英文名：" + term + "\n" in folded for term in terms
    ):
        score += 80
    if phrase and phrase in relative_text:
        score += 30
    if phrase and phrase in headings:
        score += 20
    if phrase and phrase in folded:
        score += 12
    for term in terms:
        if term in relative_text:
            score += 10
        if term in headings:
            score += 6
        score += min(folded.count(term), 8)

    if score == 0:
        return None

    snippets: list[tuple[int, str]] = []
    for number, line in enumerate(text.splitlines(), start=1):
        line_folded = line.casefold()
        if (phrase and phrase in line_folded) or any(
            term in line_folded for term in terms
        ):
            snippets.append((number, line.strip()[:240]))
            if len(snippets) >= snippet_limit:
                break
    return Match(score=score, path=relative, snippets=snippets)


def main() -> int:
    args = parse_args()
    if args.max_results < 1 or args.snippets < 1:
        print("--max-results and --snippets must be positive", file=sys.stderr)
        return 2

    pages = dict(entries(args.prefix))
    if not pages:
        print("Unknown section", file=sys.stderr)
        return 2

    terms = tokenize(args.query)
    if not terms:
        print("Query must contain searchable letters or numbers", file=sys.stderr)
        return 2

    matches = []
    sources = {}
    db = sqlite3.connect(CACHE.as_uri() + "?mode=ro", uri=True) if CACHE.is_file() else None
    for path, url in pages.items():
        local = ROOT / "references/docs" / path
        row = db.execute("SELECT body FROM docs WHERE url=?", (url,)).fetchone() if db else None
        if row:
            text, source = row[0], "缓存"
        elif local.is_file():
            text, source = local.read_text(encoding="utf-8"), "references/docs"
        else:
            text, source = "", "目录"
        match = score_file(path, text, url, args.query, terms, args.snippets)
        if match:
            matches.append(match)
            sources[path] = source
    if db:
        db.close()
    matches.sort(key=lambda item: (-item.score, item.path.as_posix()))
    if not matches:
        print(f"No matches for: {args.query}")
        print("Try a synonym, product term, API/class name, or a broader --prefix.")
        return 1

    for match in matches[: args.max_results]:
        print(f"[{match.score:>3}] {sources[match.path]}/{match.path.as_posix()}  {pages[match.path]}")
        for line_number, snippet in match.snippets:
            print(f"      L{line_number}: {snippet}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
