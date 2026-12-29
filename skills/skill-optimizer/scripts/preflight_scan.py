#!/usr/bin/env python3
"""Read-only preflight scanner for Agent Skills.

Checks:
1. Markdown line counts, SKILL.md length advisories, and TOC presence/validity for >200-line docs.
2. SKILL.md relative reference links (existence, slash style, cross-file anchor) and 1-level depth.
3. Heuristic multi-step SKILL.md check for missing Markdown Checklist or explicit checkpoints.
4. Read-only sensitive information scan (keys, tokens, private keys, internal IPs, local paths, PII).
   Strictly reports category, file path, and line number ONLY — never echoes matched values.

Uses Python 3 standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Set, Tuple
from urllib.parse import unquote

SKIP_DIRS: Set[str] = {
    ".git",
    "__pycache__",
    ".venv",
    "venv",
    "node_modules",
    ".pytest_cache",
    ".mypy_cache",
    ".idea",
    ".vscode",
}

BINARY_EXTENSIONS: Set[str] = {
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".webp",
    ".svg",
    ".ico",
    ".bmp",
    ".pdf",
    ".zip",
    ".tar",
    ".gz",
    ".tgz",
    ".7z",
    ".pyc",
    ".pyo",
    ".so",
    ".dylib",
    ".dll",
    ".exe",
    ".woff",
    ".woff2",
    ".ttf",
    ".otf",
    ".mp3",
    ".mp4",
    ".mov",
    ".wav",
}

TEXT_EXTENSIONS: Set[str] = {
    ".md",
    ".txt",
    ".py",
    ".sh",
    ".bash",
    ".zsh",
    ".json",
    ".yaml",
    ".yml",
    ".toml",
    ".ini",
    ".cfg",
    ".conf",
    ".env",
    ".js",
    ".ts",
    ".tsx",
    ".jsx",
    ".html",
    ".css",
    ".xml",
    ".sql",
    ".csv",
    ".rb",
    ".go",
    ".rs",
    ".java",
    ".prompt",
}

TOC_HEADING_RE = re.compile(r"^(?:目录|toc|table of contents|contents)$", re.IGNORECASE)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
MD_LINK_RE = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
TOC_BULLET_LINK_RE = re.compile(r"^\s*[-*+]\s+\[([^\]]+)\]\(#([^)\s]+)\)")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")

CHECKLIST_RE = re.compile(r"^\s*[-*+]\s+\[[ xX]\]\s+")
CHECKPOINT_KEYWORD_RE = re.compile(
    r"(检查点|checkpoint|完成检查|门禁|验收清单|checklist|执行进度)",
    re.IGNORECASE,
)
NUMBERED_HEADING_RE = re.compile(
    r"^(#{2,4})\s+(?:(?:\d+[\.\、\s])|(?:步骤|阶段|step|stage|phase)\s*\d+|[一二三四五六七八九十]+、)",
    re.IGNORECASE,
)
ORDERED_LIST_ITEM_RE = re.compile(r"^\s*(\d+)\.\s+\S")

# Sensitive-info patterns (carefully written so this script never triggers on itself)
PRIVATE_KEY_RE = re.compile(
    r"-----BEGIN\s+(?:RSA\s+|EC\s+|DSA\s+|OPENSSH\s+|PGP\s+)?PRIVATE\s+KEY-----"
)
KNOWN_TOKEN_RE = re.compile(
    r"(?:"
    r"\bsk-(?:ant-|proj-|live-|test-)?[A-Za-z0-9_-]{20,}\b"
    r"|\bgh[pousr]_[A-Za-z0-9]{20,}\b"
    r"|\bgithub_pat_[A-Za-z0-9_]{20,}\b"
    r"|\bAKIA[0-9A-Z]{16}\b"
    r"|\bLTAI[A-Za-z0-9]{12,}\b"
    r"|\bAIza[0-9A-Za-z_-]{35}\b"
    r"|\bxox[baprs]-[A-Za-z0-9-]{10,}\b"
    r")"
)
BEARER_TOKEN_RE = re.compile(r"\bBearer\s+([A-Za-z0-9._~+/-]{20,}=*)")
ASSIGNED_SECRET_RE = re.compile(
    r"(?i)\b(?:api[_-]?key|secret[_-]?key|access[_-]?key|access[_-]?token|"
    r"auth[_-]?token|client[_-]?secret|private[_-]?token|db[_-]?password|"
    r"password|passwd|cookie)\b\s*[:=]\s*['\"]?"
    r"(\$\{[^}]+\}|<[^>]+>|[^\s'\"`;,>}{)]{12,})['\"]?"
)
RFC1918_IP_RE = re.compile(
    r"(?<!\d)(?:"
    r"10\.(?:25[0-5]|2[0-4]\d|1?\d?\d)\.(?:25[0-5]|2[0-4]\d|1?\d?\d)\.(?:25[0-5]|2[0-4]\d|1?\d?\d)"
    r"|192\.168\.(?:25[0-5]|2[0-4]\d|1?\d?\d)\.(?:25[0-5]|2[0-4]\d|1?\d?\d)"
    r"|172\.(?:1[6-9]|2\d|3[01])\.(?:25[0-5]|2[0-4]\d|1?\d?\d)\.(?:25[0-5]|2[0-4]\d|1?\d?\d)"
    r")(?!\d)"
)
LOCAL_PATH_RE = re.compile(
    r"(?:(?:/Users/|/home/)([A-Za-z0-9._-]+)/(?=\S)|[A-Za-z]:\\Users\\([A-Za-z0-9._-]+)\\(?=\S))"
)
EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b")
CN_PHONE_RE = re.compile(r"(?<!\d)(1[3-9]\d{9})(?!\d)")

SAFE_EMAIL_DOMAINS: Set[str] = {
    "example.com",
    "example.org",
    "example.net",
    "test.com",
    "localhost",
    "your-domain.com",
    "domain.com",
    "company.com",
}

SAFE_USERNAMES: Set[str] = {
    "user",
    "username",
    "yourname",
    "your-name",
    "example",
    "demo",
    "placeholder",
    "xxx",
    "name",
    "me",
}

SAFE_DUMMY_PHONES: Set[str] = {
    "13800000000",
    "13800138000",
    "13900000000",
    "13000000000",
    "18800000000",
}

PLACEHOLDER_VALUE_RE = re.compile(
    r"(?i)^(?:\$\{[^}]+\}|\$[A-Z0-9_]+|<[^>]+>|your[_-]|example|placeholder|dummy|fake|test[_-]|changeme|replace[_-]|xxx+|\*+|\.\.\.|https?://)"
)


@dataclass
class Finding:
    severity: str  # P0, P1, P2
    code: str
    file: str
    line: int
    message: str


@dataclass
class MarkdownMetric:
    file: str
    lines: int
    needs_toc: bool
    has_toc: bool
    toc_entries: int
    h2_count: int


def github_slug(title: str) -> str:
    """Approximate GitHub/Markdown heading anchor slug (ASCII + CJK)."""
    text = title.strip().lower()
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"\\([_\-*])", r"\1", text)
    text = re.sub(r"[^\w\s\u4e00-\u9fff-]", "", text)
    text = re.sub(r"\s+", "-", text).strip("-")
    return text


def iter_non_fenced_lines(lines: Sequence[str]) -> Iterable[Tuple[int, str]]:
    """Yield (1-based line number, line text) outside fenced code blocks."""
    in_fence = False
    fence_char = ""
    fence_len = 0
    for idx, line in enumerate(lines, 1):
        m = FENCE_RE.match(line)
        if m:
            marker = m.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
            continue
        if not in_fence:
            yield idx, line


def strip_frontmatter(lines: Sequence[str]) -> Tuple[Optional[Dict[str, str]], int]:
    """Parse simple top-level YAML frontmatter key:value pairs. Returns (meta, body_start_idx)."""
    if not lines or lines[0].strip() != "---":
        return None, 0
    meta: Dict[str, str] = {}
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return meta, i + 1
        m = re.match(r"^([A-Za-z0-9_-]+)\s*:\s*(.*)$", lines[i])
        if m:
            meta[m.group(1).strip()] = m.group(2).strip().strip("'\"")
    return None, 0


def parse_markdown_structure(
    lines: Sequence[str],
) -> Tuple[List[Tuple[int, int, str, str]], List[Tuple[int, str, str]], bool]:
    """Extract headings, TOC entries, and whether a top TOC exists.

    Returns:
        headings: list of (line_no, level, title, slug)
        toc_entries: list of (line_no, label, anchor_slug)
        has_toc: bool
    """
    headings: List[Tuple[int, int, str, str]] = []
    slug_counts: Dict[str, int] = {}

    for lineno, line in iter_non_fenced_lines(lines):
        m = HEADING_RE.match(line)
        if not m:
            continue
        level = len(m.group(1))
        title = m.group(2).strip()
        base_slug = github_slug(title)
        count = slug_counts.get(base_slug, 0)
        slug = base_slug if count == 0 else f"{base_slug}-{count}"
        slug_counts[base_slug] = count + 1
        headings.append((lineno, level, title, slug))

    toc_entries: List[Tuple[int, str, str]] = []
    has_toc = False

    # Case 1: explicit ## 目录 / ## TOC heading near top (within first 120 lines)
    toc_heading_idx: Optional[int] = None
    for idx, (lineno, level, title, _slug) in enumerate(headings):
        if lineno <= 120 and level in (2, 3) and TOC_HEADING_RE.match(title):
            toc_heading_idx = idx
            break

    if toc_heading_idx is not None:
        start_line = headings[toc_heading_idx][0]
        end_line = (
            headings[toc_heading_idx + 1][0]
            if toc_heading_idx + 1 < len(headings)
            else len(lines) + 1
        )
        for lineno, line in iter_non_fenced_lines(lines):
            if start_line < lineno < end_line:
                m = TOC_BULLET_LINK_RE.match(line)
                if m:
                    toc_entries.append((lineno, m.group(1), unquote(m.group(2)).lower()))
        if toc_entries:
            has_toc = True
    else:
        # Case 2: >=3 bullet anchor links near top of document (first 80 lines)
        first_body_h2 = next(
            (lineno for lineno, level, _t, _s in headings if level == 2), len(lines) + 1
        )
        limit_line = max(80, first_body_h2)
        run: List[Tuple[int, str, str]] = []
        for lineno, line in iter_non_fenced_lines(lines):
            if lineno > limit_line:
                break
            m = TOC_BULLET_LINK_RE.match(line)
            if m:
                run.append((lineno, m.group(1), unquote(m.group(2)).lower()))
        if len(run) >= 3:
            toc_entries = run
            has_toc = True

    return headings, toc_entries, has_toc


def is_placeholder_value(val: str) -> bool:
    if PLACEHOLDER_VALUE_RE.match(val):
        return True
    # Avoid matching regex syntax itself (e.g., character classes)
    if any(ch in val for ch in ("\\d", "\\s", "\\w", "[A-Z", "(?:")):
        return True
    return False


def scan_sensitive_in_file(rel_path: str, lines: Sequence[str]) -> List[Finding]:
    """Scan lines for sensitive info. Strictly never includes matched values in output."""
    findings: List[Finding] = []
    for lineno, line in enumerate(lines, 1):
        # 1. Private key blocks (P0)
        if PRIVATE_KEY_RE.search(line):
            findings.append(
                Finding(
                    severity="P0",
                    code="sensitive_private_key",
                    file=rel_path,
                    line=lineno,
                    message="检测到疑似私钥块头部（已省略原值，请删除私钥正文并改为本地路径配置）",
                )
            )
            continue

        # 2. Known provider key/token prefixes (P0)
        if KNOWN_TOKEN_RE.search(line):
            findings.append(
                Finding(
                    severity="P0",
                    code="sensitive_api_key",
                    file=rel_path,
                    line=lineno,
                    message="检测到疑似明文 API Key 或访问令牌（已省略原值，请改用环境变量或占位符）",
                )
            )
            continue

        # 3. Bearer literal token (P0)
        bm = BEARER_TOKEN_RE.search(line)
        if bm and not is_placeholder_value(bm.group(1)):
            findings.append(
                Finding(
                    severity="P0",
                    code="sensitive_bearer_token",
                    file=rel_path,
                    line=lineno,
                    message="检测到疑似硬编码 Bearer 令牌（已省略原值，请改用占位符或环境变量）",
                )
            )
            continue

        # 4. Assigned secret / password / cookie (P0)
        am = ASSIGNED_SECRET_RE.search(line)
        if am and not is_placeholder_value(am.group(1)):
            findings.append(
                Finding(
                    severity="P0",
                    code="sensitive_hardcoded_credential",
                    file=rel_path,
                    line=lineno,
                    message="检测到疑似硬编码凭据、密码或 Cookie 赋值（已省略原值，请脱敏替换）",
                )
            )

        # 5. Private RFC1918 IP (P1)
        if RFC1918_IP_RE.search(line):
            findings.append(
                Finding(
                    severity="P1",
                    code="sensitive_private_ip",
                    file=rel_path,
                    line=lineno,
                    message="检测到疑似私有内网 IP 地址（已省略原值，建议改为占位地址）",
                )
            )

        # 6. Hardcoded local machine user path (P1)
        pm = LOCAL_PATH_RE.search(line)
        if pm:
            username = (pm.group(1) or pm.group(2) or "").lower()
            if username and username not in SAFE_USERNAMES and not username.startswith("<"):
                findings.append(
                    Finding(
                        severity="P1",
                        code="sensitive_local_path",
                        file=rel_path,
                        line=lineno,
                        message="检测到疑似包含个人用户名的本机绝对路径（已省略原值，建议改用相对路径或环境变量）",
                    )
                )

        # 7. Email PII (P1)
        for em in EMAIL_RE.finditer(line):
            domain = em.group(1).lower()
            if domain not in SAFE_EMAIL_DOMAINS:
                findings.append(
                    Finding(
                        severity="P1",
                        code="sensitive_pii_email",
                        file=rel_path,
                        line=lineno,
                        message="检测到疑似个人或内部邮箱地址（已省略原值，公开分发前请脱敏）",
                    )
                )
                break

        # 8. Mainland China mobile number PII (P1)
        for ph in CN_PHONE_RE.finditer(line):
            num = ph.group(1)
            if (
                num not in SAFE_DUMMY_PHONES
                and not num.endswith("00000000")
                and not num.endswith("12345678")
            ):
                findings.append(
                    Finding(
                        severity="P1",
                        code="sensitive_pii_phone",
                        file=rel_path,
                        line=lineno,
                        message="检测到疑似中国大陆手机号（已省略原值，公开分发前请脱敏）",
                    )
                )
                break

    return findings


def check_multi_step_checklist(rel_path: str, lines: Sequence[str], body_start: int) -> Optional[Finding]:
    """Heuristic check: detect >=3 explicit sequential steps without checklist or checkpoints."""
    body_lines = lines[body_start:]
    has_checklist_or_checkpoint = False
    numbered_headings_by_level: Dict[int, int] = {}
    max_ordered_run = 0
    current_run = 0
    last_num = 0

    for _lineno, line in iter_non_fenced_lines(body_lines):
        if CHECKLIST_RE.match(line) or CHECKPOINT_KEYWORD_RE.search(line):
            has_checklist_or_checkpoint = True

        hm = NUMBERED_HEADING_RE.match(line)
        if hm:
            lvl = len(hm.group(1))
            numbered_headings_by_level[lvl] = numbered_headings_by_level.get(lvl, 0) + 1

        om = ORDERED_LIST_ITEM_RE.match(line)
        if om:
            n = int(om.group(1))
            if n == 1:
                current_run = 1
            elif n == last_num + 1:
                current_run += 1
            else:
                current_run = 1
            last_num = n
            if current_run > max_ordered_run:
                max_ordered_run = current_run
        elif line.strip() == "" or line.startswith("#"):
            current_run = 0
            last_num = 0

    heading_steps = max(numbered_headings_by_level.values(), default=0)
    detected_steps = max(heading_steps, max_ordered_run)

    if detected_steps >= 3 and not has_checklist_or_checkpoint:
        return Finding(
            severity="P2",
            code="multi_step_no_checklist",
            file=rel_path,
            line=1,
            message=(
                f"启发式提示：检测到约 {detected_steps} 个明确顺序步骤，但未发现可勾选 Checklist（`- [ ]`）"
                "或阶段检查点；若为先后依赖的多步骤流程，建议优先补充 Checklist（简单任务可忽略）"
            ),
        )
    return None


def iter_target_files(root: Path) -> List[Path]:
    files: List[Path] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        files.append(path)
    return files


def is_text_file(path: Path) -> bool:
    ext = path.suffix.lower()
    if ext in BINARY_EXTENSIONS:
        return False
    if ext in TEXT_EXTENSIONS or path.name in ("Makefile", "Dockerfile", "LICENSE"):
        return True
    try:
        chunk = path.read_bytes()[:1024]
        return b"\x00" not in chunk
    except OSError:
        return False


def scan_skill(
    target: Path,
    toc_threshold: int = 200,
    skill_warn_lines: int = 200,
    skill_high_lines: int = 500,
) -> Dict[str, object]:
    root = target.parent if target.is_file() and target.name == "SKILL.md" else target
    root = root.resolve()

    findings: List[Finding] = []
    md_metrics: List[MarkdownMetric] = []
    md_headings_cache: Dict[Path, Set[str]] = {}

    skill_md = root / "SKILL.md"
    if not skill_md.is_file():
        findings.append(
            Finding(
                severity="P0",
                code="missing_skill_md",
                file="SKILL.md",
                line=1,
                message="目标目录下缺少必需的 SKILL.md 文件",
            )
        )

    all_files = iter_target_files(root)

    # First pass: inspect all Markdown files (line count, TOC, headings cache)
    for path in all_files:
        if path.suffix.lower() != ".md":
            continue
        rel = path.relative_to(root).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        lines = text.splitlines()
        line_count = len(lines)
        headings, toc_entries, has_toc = parse_markdown_structure(lines)
        valid_slugs = {slug for _ln, _lv, _t, slug in headings}
        md_headings_cache[path.resolve()] = valid_slugs

        h2_headings = [
            (ln, t, s)
            for ln, lv, t, s in headings
            if lv == 2 and not TOC_HEADING_RE.match(t)
        ]
        needs_toc = line_count > toc_threshold
        md_metrics.append(
            MarkdownMetric(
                file=rel,
                lines=line_count,
                needs_toc=needs_toc,
                has_toc=has_toc,
                toc_entries=len(toc_entries),
                h2_count=len(h2_headings),
            )
        )

        # SKILL.md specific checks
        if path.resolve() == skill_md.resolve():
            meta, body_start = strip_frontmatter(lines)
            if meta is None:
                findings.append(
                    Finding(
                        severity="P0",
                        code="missing_frontmatter",
                        file=rel,
                        line=1,
                        message="SKILL.md 缺少合法的 YAML frontmatter（--- 包裹）",
                    )
                )
            else:
                if not meta.get("name"):
                    findings.append(
                        Finding(
                            severity="P0",
                            code="missing_name",
                            file=rel,
                            line=1,
                            message="SKILL.md frontmatter 缺少 name 字段",
                        )
                    )
                elif meta["name"] != root.name:
                    findings.append(
                        Finding(
                            severity="P1",
                            code="name_dir_mismatch",
                            file=rel,
                            line=1,
                            message="SKILL.md frontmatter name 与技能目录名不一致",
                        )
                    )
                if not meta.get("description"):
                    findings.append(
                        Finding(
                            severity="P0",
                            code="missing_description",
                            file=rel,
                            line=1,
                            message="SKILL.md frontmatter 缺少 description 字段",
                        )
                    )

            if line_count > skill_high_lines:
                findings.append(
                    Finding(
                        severity="P1",
                        code="skill_too_long",
                        file=rel,
                        line=1,
                        message=(
                            f"SKILL.md 共 {line_count} 行，超过 {skill_high_lines} 行高优拆解阈值；"
                            "建议拆分细则到 references/、scripts/、assets/ 并压缩根文档"
                        ),
                    )
                )
            elif line_count > skill_warn_lines:
                findings.append(
                    Finding(
                        severity="P2",
                        code="skill_length_advisory",
                        file=rel,
                        line=1,
                        message=(
                            f"SKILL.md 共 {line_count} 行，超过 {skill_warn_lines} 行预警线；"
                            "建议评估按需拆解，并确保顶部已有 TOC"
                        ),
                    )
                )

            ms_finding = check_multi_step_checklist(rel, lines, body_start)
            if ms_finding:
                findings.append(ms_finding)

        # >200-line TOC presence & integrity check (covers SKILL.md + references/ + all .md)
        if needs_toc and not has_toc:
            findings.append(
                Finding(
                    severity="P1",
                    code="missing_toc",
                    file=rel,
                    line=1,
                    message=f"文档共 {line_count} 行（超过 {toc_threshold} 行），顶部缺少 TOC（目录索引）",
                )
            )
        elif has_toc:
            broken_anchors = [
                ln for ln, _label, anchor in toc_entries if anchor not in valid_slugs
            ]
            for ln in broken_anchors:
                findings.append(
                    Finding(
                        severity="P1",
                        code="broken_toc_anchor",
                        file=rel,
                        line=ln,
                        message="TOC 目录锚点未匹配到正文标题，请核对标题与锚点一致性",
                    )
                )
            if len(h2_headings) >= 3:
                toc_anchor_set = {anchor for _ln, _label, anchor in toc_entries}
                covered = sum(1 for _ln, _t, slug in h2_headings if slug in toc_anchor_set)
                uncovered = len(h2_headings) - covered
                if covered / len(h2_headings) < 0.6 and uncovered >= 2:
                    findings.append(
                        Finding(
                            severity="P2",
                            code="incomplete_toc",
                            file=rel,
                            line=1,
                            message=(
                                f"TOC 仅覆盖 {covered}/{len(h2_headings)} 个主要二级标题，"
                                "建议同步补全目录索引"
                            ),
                        )
                    )

    # Second pass: verify SKILL.md relative links & 1-level reference depth
    direct_refs: Set[Path] = set()
    if skill_md.is_file():
        skill_lines = skill_md.read_text(encoding="utf-8").splitlines()
        for lineno, line in iter_non_fenced_lines(skill_lines):
            for _label, raw_target in MD_LINK_RE.findall(line):
                if raw_target.startswith(("http://", "https://", "mailto:", "file://", "#")):
                    continue
                if raw_target.startswith("<") and raw_target.endswith(">"):
                    continue
                if "\\" in raw_target:
                    findings.append(
                        Finding(
                            severity="P1",
                            code="windows_path_separator",
                            file="SKILL.md",
                            line=lineno,
                            message="引用路径包含反斜杠，请统一使用正斜杠（/）",
                        )
                    )
                path_part, _, frag_part = raw_target.partition("#")
                resolved = (root / unquote(path_part)).resolve()
                if not resolved.exists():
                    findings.append(
                        Finding(
                            severity="P0",
                            code="broken_reference_link",
                            file="SKILL.md",
                            line=lineno,
                            message=f"SKILL.md 引用的本地路径不存在：{path_part}",
                        )
                    )
                    continue
                direct_refs.add(resolved)
                if frag_part and resolved in md_headings_cache:
                    anchor = unquote(frag_part).lower()
                    if anchor not in md_headings_cache[resolved]:
                        findings.append(
                            Finding(
                                severity="P1",
                                code="broken_reference_anchor",
                                file="SKILL.md",
                                line=lineno,
                                message=f"SKILL.md 引用的文档锚点不存在：{raw_target}",
                            )
                        )

    # Check references/ for broken links and >1-level hidden nested references
    refs_dir = root / "references"
    if refs_dir.is_dir():
        for path in sorted(refs_dir.rglob("*.md")):
            if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
                continue
            rel = path.relative_to(root).as_posix()
            try:
                ref_lines = path.read_text(encoding="utf-8").splitlines()
            except UnicodeDecodeError:
                continue
            for lineno, line in iter_non_fenced_lines(ref_lines):
                for _label, raw_target in MD_LINK_RE.findall(line):
                    if raw_target.startswith(("http://", "https://", "mailto:", "file://", "#")):
                        continue
                    if raw_target.startswith("<") and raw_target.endswith(">"):
                        continue
                    path_part, _, frag_part = raw_target.partition("#")
                    resolved = (path.parent / unquote(path_part)).resolve()
                    if not resolved.exists():
                        findings.append(
                            Finding(
                                severity="P1",
                                code="broken_nested_link",
                                file=rel,
                                line=lineno,
                                message=f"参考文档中的相对链接不存在：{path_part}",
                            )
                        )
                        continue
                    if frag_part and resolved in md_headings_cache:
                        anchor = unquote(frag_part).lower()
                        if anchor not in md_headings_cache[resolved]:
                            findings.append(
                                Finding(
                                    severity="P1",
                                    code="broken_reference_anchor",
                                    file=rel,
                                    line=lineno,
                                    message=f"参考文档引用的目标锚点不存在：{raw_target}",
                                )
                            )
                    # Nested depth > 1: reference links to another local .md not directly linked from SKILL.md
                    if (
                        resolved.suffix.lower() == ".md"
                        and resolved != path.resolve()
                        and resolved != skill_md.resolve()
                        and root in resolved.parents
                        and resolved not in direct_refs
                    ):
                        nested_rel = resolved.relative_to(root).as_posix()
                        findings.append(
                            Finding(
                                severity="P1",
                                code="nested_reference_depth",
                                file=rel,
                                line=lineno,
                                message=(
                                    f"存在超过一级深度的嵌套参考链接（{nested_rel} 未从 SKILL.md 直接链接），"
                                    "建议在 SKILL.md 补充一级直链"
                                ),
                            )
                        )

    # Third pass: sensitive info scan across all text files (never echoes matched text)
    for path in all_files:
        if not is_text_file(path):
            continue
        rel = path.relative_to(root).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        findings.extend(scan_sensitive_in_file(rel, text.splitlines()))

    # Sort findings by severity (P0 -> P1 -> P2), then file, then line
    sev_order = {"P0": 0, "P1": 1, "P2": 2}
    findings.sort(key=lambda f: (sev_order.get(f.severity, 9), f.file, f.line, f.code))

    counts = {
        "P0": sum(1 for f in findings if f.severity == "P0"),
        "P1": sum(1 for f in findings if f.severity == "P1"),
        "P2": sum(1 for f in findings if f.severity == "P2"),
    }

    return {
        "target": str(root),
        "thresholds": {
            "toc_lines": toc_threshold,
            "skill_warn_lines": skill_warn_lines,
            "skill_high_lines": skill_high_lines,
        },
        "summary": counts,
        "markdown_files": [asdict(m) for m in md_metrics],
        "findings": [asdict(f) for f in findings],
    }


def format_text_report(result: Dict[str, object]) -> str:
    summary = result["summary"]
    md_files = result["markdown_files"]
    findings = result["findings"]
    thresholds = result["thresholds"]

    lines: List[str] = [
        f"Skill Preflight Scan: {result['target']}",
        f"Summary: P0={summary['P0']} | P1={summary['P1']} | P2={summary['P2']}",
        "",
        f"Markdown Files (TOC threshold > {thresholds['toc_lines']} lines):",
    ]
    for m in md_files:
        if m["needs_toc"]:
            toc_status = f"TOC ok ({m['toc_entries']} entries)" if m["has_toc"] else "MISSING TOC"
        else:
            toc_status = f"TOC present ({m['toc_entries']})" if m["has_toc"] else "n/a"
        lines.append(f"  - {m['file']}: {m['lines']} lines | {toc_status}")

    lines.append("")
    if not findings:
        lines.append("Findings: none (all deterministic checks passed).")
    else:
        lines.append("Findings:")
        for f in findings:
            lines.append(f"  [{f['severity']}] {f['file']}:{f['line']} ({f['code']}) {f['message']}")
    return "\n".join(lines)


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Read-only preflight scanner for Agent Skills (stdlib only)."
    )
    parser.add_argument("target", help="Target skill directory (or path to SKILL.md)")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    parser.add_argument(
        "--toc-threshold",
        type=int,
        default=200,
        help="Markdown line count threshold requiring top TOC (default: 200)",
    )
    parser.add_argument(
        "--skill-warn-lines",
        type=int,
        default=200,
        help="SKILL.md advisory line threshold (default: 200)",
    )
    parser.add_argument(
        "--skill-high-lines",
        type=int,
        default=500,
        help="SKILL.md high-priority split line threshold (default: 500)",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit non-zero on P0 or P1 findings (default: exit non-zero on P0 only)",
    )
    args = parser.parse_args(argv)

    target = Path(args.target)
    if not target.exists():
        print(f"Error: target path does not exist: {args.target}", file=sys.stderr)
        return 1

    result = scan_skill(
        target,
        toc_threshold=args.toc_threshold,
        skill_warn_lines=args.skill_warn_lines,
        skill_high_lines=args.skill_high_lines,
    )

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(format_text_report(result))

    summary = result["summary"]
    if summary["P0"] > 0:
        return 2
    if args.strict and summary["P1"] > 0:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
