#!/usr/bin/env python3
"""Capture official Ant Design English documentation into a Baize staging directory."""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import posixpath
import re
import shutil
import subprocess
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit, urlunsplit

BASE_URL = "https://ant.design"
LLMS_TXT_URL = f"{BASE_URL}/llms.txt"
SITEMAP_URL = f"{BASE_URL}/sitemap.xml"
DEFAULT_INPUT_URL = "https://ant.design/docs/react/introduce"


def fetch_text(url: str, timeout: int = 30, retries: int = 2) -> str:
    """Fetch UTF-8 text via curl (preferred for HTTP/2 & TLS stability) or urllib."""
    curl_bin = shutil.which("curl")
    last_err = ""
    for attempt in range(retries + 1):
        if curl_bin:
            proc = subprocess.run(
                [
                    curl_bin,
                    "-sS",
                    "--fail",
                    "--location",
                    "--max-time",
                    str(timeout),
                    url,
                ],
                capture_output=True,
                text=True,
            )
            if proc.returncode == 0 and proc.stdout:
                return proc.stdout
            last_err = proc.stderr.strip() or f"curl exit {proc.returncode}"
        else:
            try:
                req = urllib.request.Request(
                    url, headers={"User-Agent": "ant-design-wiki-capture/1.0"}
                )
                with urllib.request.urlopen(req, timeout=timeout) as resp:
                    return resp.read().decode("utf-8", errors="replace")
            except Exception as exc:  # noqa: BLE001
                last_err = str(exc)
    raise RuntimeError(f"Failed to fetch {url}: {last_err}")


def parse_frontmatter(raw: str) -> tuple[dict[str, Any], str]:
    """Parse simple YAML frontmatter without third-party dependencies."""
    text = raw.replace("\r\n", "\n").replace("\r", "\n")
    match = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
    if not match:
        return {}, text

    fm_block = match.group(1)
    body = text[match.end() :]
    data: dict[str, Any] = {}
    current_parent: str | None = None

    for line in fm_block.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip(" "))
        stripped = line.strip()
        if ":" not in stripped:
            continue
        key, val = stripped.split(":", 1)
        key = key.strip()
        val = val.strip().strip('"').strip("'")
        if indent == 0:
            if val == "":
                data[key] = {}
                current_parent = key
            else:
                data[key] = val
                current_parent = None
        elif current_parent and isinstance(data.get(current_parent), dict):
            data[current_parent][key] = val

    return data, body


def sanitize_segment(name: str) -> str:
    """Turn a display title into a clean, portable filename segment."""
    cleaned = name.strip()
    cleaned = cleaned.replace("/", " - ").replace("\\", " - ")
    cleaned = re.sub(r'[<>:"|?*]', "", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip(" .")
    return cleaned or "Untitled"


def canonical_html_url(md_url: str) -> str:
    """Convert an ant.design .md export URL to its canonical web URL."""
    if md_url == f"{BASE_URL}/design.md":
        return md_url
    if md_url.endswith("/semantic.md") or "/semantic_" in md_url:
        return md_url
    if md_url.endswith(".md"):
        return md_url[:-3]
    return md_url


def extract_llms_sections(llms_text: str) -> dict[str, list[str]]:
    parts = re.split(r"(^## .+$)", llms_text, flags=re.M)
    sections: dict[str, list[str]] = {}
    for i in range(1, len(parts), 2):
        sec = parts[i].strip()
        urls = re.findall(r"\((https://ant\.design/[^)]+)\)", parts[i + 1])
        sections[sec] = urls
    return sections


def parse_sitemap(sitemap_text: str) -> list[str]:
    root = ET.fromstring(sitemap_text)
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    return [el.text.strip() for el in root.findall("s:url/s:loc", ns) if el.text]


def discover_targets() -> tuple[list[dict[str, str]], list[dict[str, str]], dict[str, Any]]:
    llms_text = fetch_text(LLMS_TXT_URL)
    sitemap_text = fetch_text(SITEMAP_URL)

    sections = extract_llms_sections(llms_text)
    sitemap_urls = parse_sitemap(sitemap_text)

    docs_en = sections.get("## Docs (EN)", [])
    comp_en = sections.get("## Component Docs (EN)", [])
    sem_en = sections.get("## Semantic (EN)", [])

    targets: list[dict[str, str]] = []
    seen_md: set[str] = set()

    def add_target(md_url: str, kind: str) -> None:
        if md_url in seen_md:
            return
        seen_md.add(md_url)
        targets.append(
            {
                "md_url": md_url,
                "source_url": canonical_html_url(md_url),
                "kind": kind,
            }
        )

    excluded: list[dict[str, str]] = []
    seen_excluded: set[str] = set()

    def add_excluded(url: str, reason: str) -> None:
        if url not in seen_excluded:
            seen_excluded.add(url)
            excluded.append({"url": url, "reason": reason})

    # 1. Core English Docs (docs/react/*, docs/spec/*, docs/resources, changelog)
    for u in docs_en:
        if "/docs/blog/" in u:
            add_excluded(canonical_html_url(u), "blog post outside core documentation")
            continue
        if "/docs/react/" in u:
            add_target(u, "react")
        elif "/docs/spec/" in u:
            add_target(u, "spec")
        elif u.endswith("/docs/resources.md"):
            add_target(u, "resources")
        elif u.endswith("/changelog.md"):
            add_target(u, "changelog")
        else:
            add_target(u, "other")

    # 2. Design Language summary (design.md from Navigation)
    add_target(f"{BASE_URL}/design.md", "design_md")

    # 3. English Component Docs
    for u in comp_en:
        add_target(u, "component")

    # 4. English Semantic DOM Docs
    for u in sem_en:
        add_target(u, "semantic")

    # Cross-check against sitemap.xml
    target_source_urls = {t["source_url"] for t in targets}
    missing_from_llms: list[str] = []
    for u in sitemap_urls:
        if u.endswith("-cn") or "-cn/" in u:
            add_excluded(u, "different language (Chinese)")
            continue
        if u in (BASE_URL, f"{BASE_URL}/", f"{BASE_URL}/theme-editor"):
            add_excluded(u, "interactive app or landing page")
            continue
        if "/docs/blog/" in u:
            add_excluded(u, "blog post outside core documentation")
            continue
        if u not in target_source_urls:
            missing_from_llms.append(u)

    discovery_summary = {
        "llms_docs_en": len(docs_en),
        "llms_components_en": len(comp_en),
        "llms_semantic_en": len(sem_en),
        "sitemap_total": len(sitemap_urls),
        "in_scope_total": len(targets),
        "excluded_total": len(excluded),
        "missing_from_llms_vs_sitemap": missing_from_llms,
    }
    return targets, excluded, discovery_summary


def extract_group(fm: dict[str, Any]) -> str:
    grp = fm.get("group")
    if isinstance(grp, dict):
        return str(grp.get("title", "")).strip()
    if isinstance(grp, str):
        return grp.strip()
    return ""


def first_heading(body: str) -> str:
    for line in body.splitlines():
        m = re.match(r"^#{1,2}\s+(.+?)(?:\s+\{#[^}]+\})?\s*$", line.strip())
        if m:
            return m.group(1).strip()
    return ""


def compute_local_path(
    item: dict[str, str], fm: dict[str, Any], body: str, comp_titles: dict[str, str]
) -> tuple[str, str]:
    kind = item["kind"]
    md_url = item["md_url"]
    path = urlsplit(md_url).path
    slug = Path(path).stem

    title = str(fm.get("title", "")).strip()
    if not title:
        title = first_heading(body) or slug.replace("-", " ").title()

    group = extract_group(fm)
    doc_type = str(fm.get("type", "")).strip()

    if kind == "react":
        parts = ["Development"]
        if group:
            parts.append(sanitize_segment(group))
        parts.append(f"{sanitize_segment(title)}.md")
        return title, "/".join(parts)

    if kind == "component":
        parts = ["Components"]
        if group:
            parts.append(sanitize_segment(group))
        parts.append(f"{sanitize_segment(title)}.md")
        return title, "/".join(parts)

    if kind == "semantic":
        # Path like /components/button/semantic.md or /components/badge/semantic_ribbon.md
        segs = [s for s in path.split("/") if s]
        comp_slug = segs[1] if len(segs) >= 3 else slug
        comp_title = comp_titles.get(comp_slug, comp_slug.replace("-", " ").title())
        sem_stem = Path(segs[-1]).stem
        if sem_stem == "semantic":
            sem_title = f"{comp_title} Semantic DOM"
            filename = f"{sanitize_segment(comp_title)}.md"
        else:
            suffix = sem_stem.replace("semantic_", "").replace("_", " ").replace("-", " ").title()
            sem_title = f"{comp_title} ({suffix}) Semantic DOM"
            filename = f"{sanitize_segment(comp_title)} ({sanitize_segment(suffix)}).md"
        return sem_title, f"Semantic DOM/{filename}"

    if kind == "spec":
        parts = ["Design"]
        if group:
            parts.append(sanitize_segment(group))
        if doc_type and doc_type != group:
            parts.append(sanitize_segment(doc_type))
        parts.append(f"{sanitize_segment(title)}.md")
        return title, "/".join(parts)

    if kind == "resources":
        return title, "Resources.md"

    if kind == "design_md":
        return "Ant Design Design Language (DESIGN.md)", "Design Language.md"

    if kind == "changelog":
        return title or "Changelog", "Changelog.md"

    return title, f"Other/{sanitize_segment(title)}.md"


def extract_summary(fm: dict[str, Any], body: str) -> str:
    desc = str(fm.get("description", "")).strip()
    if desc:
        return desc[:200]
    in_code = False
    for line in body.splitlines():
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not s:
            continue
        if s.startswith("#") or s.startswith("<") or s.startswith("---") or s.startswith("|") or s.startswith("!"):
            continue
        cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
        cleaned = re.sub(r"`([^`]+)`", r"\1", cleaned)
        cleaned = re.sub(r"\s+", " ", cleaned).strip()
        if len(cleaned) >= 12:
            return cleaned[:200]
    return ""


def extract_keywords(title: str, item: dict[str, str], fm: dict[str, Any], body: str) -> list[str]:
    kws: list[str] = []
    seen: set[str] = set()

    def add(val: str) -> None:
        v = val.strip()
        if v and v.casefold() not in seen:
            seen.add(v.casefold())
            kws.append(v)

    add(title)
    grp = extract_group(fm)
    if grp:
        add(grp)
    doc_type = str(fm.get("type", "")).strip()
    if doc_type:
        add(doc_type)

    path_parts = [p for p in urlsplit(item["source_url"]).path.split("/") if p]
    if path_parts:
        add(path_parts[-1].replace(".md", ""))
    if item["kind"] == "semantic" and len(path_parts) >= 2:
        add(path_parts[1])
        add("semantic")
        add("classNames")
        add("styles")

    # Add up to 4 H2 headings as keywords
    for m in re.finditer(r"^##\s+([^\n]+)", body, re.M):
        heading = re.sub(r"\s*\{#[^}]+\}\s*$", "", m.group(1)).strip()
        heading = re.sub(r"^[^\w]+", "", heading).strip()
        if heading and len(heading) <= 40:
            add(heading)
        if len(kws) >= 10:
            break

    return kws[:10]


def clean_markdown(title: str, body: str) -> str:
    text = body.strip()
    # Remove <audio>...</audio> blocks
    text = re.sub(r"<audio\b[^>]*>.*?</audio>\s*", "", text, flags=re.S | re.I)
    # Replace <Audio ...>text</Audio> with inner text
    text = re.sub(r"<Audio\b[^>]*>(.*?)</Audio>", r"\1", text, flags=re.S)
    # Remove empty <ComponentOverview></ComponentOverview> placeholder note
    text = text.replace(
        "<ComponentOverview></ComponentOverview>",
        "_See the `Components/` directory and `references/INDEX.md` for the full list of components._",
    )
    # Strip trailing {#anchor} custom heading markers only if desired? Keep clean Markdown headings
    if not re.match(r"^#\s+", text):
        text = f"# {title}\n\n{text}"
    return text.strip() + "\n"


def rewrite_internal_links(
    content: str, current_local_path: str, url_to_local: dict[str, str]
) -> str:
    current_dir = posixpath.dirname(current_local_path)

    def lookup(raw_url: str) -> str | None:
        parsed = urlsplit(raw_url.strip())
        if parsed.scheme in ("http", "https") and parsed.netloc not in ("ant.design", "www.ant.design"):
            return None
        if parsed.scheme and parsed.scheme not in ("http", "https"):
            return None
        path = parsed.path
        if not path or not path.startswith("/"):
            return None
        # Normalize path
        norm = path.rstrip("/")
        if norm.endswith("-cn"):
            return None
        candidates = [
            f"{BASE_URL}{norm}",
            f"{BASE_URL}{norm}.md",
            f"{BASE_URL}{norm[:-3]}" if norm.endswith(".md") else f"{BASE_URL}{norm}",
        ]
        target_local = None
        for cand in candidates:
            if cand in url_to_local:
                target_local = url_to_local[cand]
                break
        if not target_local:
            return None
        rel = posixpath.relpath(target_local, start=current_dir or ".")
        # URL-encode spaces in markdown links if needed
        rel_encoded = rel.replace(" ", "%20")
        if parsed.fragment:
            return f"{rel_encoded}#{parsed.fragment}"
        return rel_encoded

    # Avoid rewriting links inside fenced code blocks
    lines = content.splitlines(keepends=True)
    out_lines: list[str] = []
    in_code = False
    link_re = re.compile(r"(!?\[[^\]]*\])\(([^)\s]+)(\s+\"[^\"]*\")?\)")

    for line in lines:
        if line.lstrip().startswith("```"):
            in_code = not in_code
            out_lines.append(line)
            continue
        if in_code:
            out_lines.append(line)
            continue

        def repl(match: re.Match[str]) -> str:
            prefix, url, title_part = match.group(1), match.group(2), match.group(3) or ""
            if prefix.startswith("!"):
                return match.group(0)
            rewritten = lookup(url)
            if rewritten is None:
                return match.group(0)
            return f"{prefix}({rewritten}{title_part})"

        out_lines.append(link_re.sub(repl, line))

    return "".join(out_lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--staging-dir", required=True, help="Empty staging directory path")
    parser.add_argument("--workers", type=int, default=12, help="Concurrent fetch workers")
    parser.add_argument(
        "--input-url",
        action="append",
        default=[],
        help="User-provided input URL (repeatable)",
    )
    args = parser.parse_args()

    staging = Path(args.staging_dir).resolve()
    docs_dir = staging / "docs"
    docs_dir.mkdir(parents=True, exist_ok=True)

    print("Discovering Ant Design documentation via llms.txt and sitemap.xml...")
    targets, excluded, discovery = discover_targets()
    print(json.dumps(discovery, ensure_ascii=False, indent=2))

    if discovery["missing_from_llms_vs_sitemap"]:
        print(
            "WARNING: URLs in sitemap.xml missing from llms.txt:",
            discovery["missing_from_llms_vs_sitemap"],
            file=sys.stderr,
        )

    print(f"Fetching {len(targets)} pages with {args.workers} workers...")
    fetched: dict[str, str] = {}
    failed: list[dict[str, str]] = []

    def worker(item: dict[str, str]) -> tuple[dict[str, str], str | None, str | None]:
        try:
            content = fetch_text(item["md_url"])
            return item, content, None
        except Exception as exc:  # noqa: BLE001
            return item, None, str(exc)

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        for item, content, err in pool.map(worker, targets):
            if err or not content or not content.strip():
                failed.append(
                    {
                        "url": item["md_url"],
                        "error": err or "empty response",
                    }
                )
            else:
                fetched[item["md_url"]] = content

    # First pass: parse frontmatter for components so semantic docs get exact component titles
    parsed_items: list[tuple[dict[str, str], dict[str, Any], str]] = []
    comp_titles: dict[str, str] = {}

    for item in targets:
        raw = fetched.get(item["md_url"])
        if raw is None:
            continue
        fm, body = parse_frontmatter(raw)
        parsed_items.append((item, fm, body))
        if item["kind"] == "component":
            comp_slug = Path(urlsplit(item["md_url"]).path).stem
            comp_title = str(fm.get("title", "")).strip() or comp_slug.replace("-", " ").title()
            comp_titles[comp_slug] = comp_title

    # Second pass: assign unique local_path and build URL map
    used_paths: set[str] = set()
    records: list[dict[str, Any]] = []
    url_to_local: dict[str, str] = {}

    for item, fm, body in parsed_items:
        title, local_path = compute_local_path(item, fm, body, comp_titles)
        if local_path.casefold() in used_paths:
            slug = Path(urlsplit(item["md_url"]).path).stem
            stem = local_path[:-3]
            local_path = f"{stem} ({sanitize_segment(slug)}).md"
        used_paths.add(local_path.casefold())

        url_to_local[item["source_url"]] = local_path
        url_to_local[item["md_url"]] = local_path

        records.append(
            {
                "item": item,
                "fm": fm,
                "body": body,
                "title": title,
                "local_path": local_path,
            }
        )

    # Third pass: clean markdown, rewrite internal links, and write files
    pages: list[dict[str, Any]] = []
    for rec in records:
        item = rec["item"]
        fm = rec["fm"]
        title = rec["title"]
        local_path = rec["local_path"]

        cleaned = clean_markdown(title, rec["body"])
        rewritten = rewrite_internal_links(cleaned, local_path, url_to_local)

        out_path = docs_dir / local_path
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(rewritten, encoding="utf-8")

        pages.append(
            {
                "title": title,
                "source_url": item["source_url"],
                "source_path": urlsplit(item["source_url"]).path,
                "local_path": local_path,
                "summary": extract_summary(fm, rec["body"]),
                "keywords": extract_keywords(title, item, fm, rec["body"]),
            }
        )

    input_urls = args.input_url or [DEFAULT_INPUT_URL]
    inventory = {
        "schema_version": 1,
        "source_root": BASE_URL,
        "input_urls": input_urls,
        "coverage": {
            "discovered": len(targets),
            "captured": len(pages),
            "failed": failed,
            "excluded": excluded,
        },
        "pages": sorted(pages, key=lambda p: p["local_path"].casefold()),
        "assets": [],
    }
    (staging / "inventory.json").write_text(
        json.dumps(inventory, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (staging / "discovery.json").write_text(
        json.dumps(discovery, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(
        f"Done: discovered={len(targets)}, captured={len(pages)}, failed={len(failed)}, excluded={len(excluded)}"
    )
    if failed:
        for f in failed[:10]:
            print("  FAILED:", f, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
