#!/usr/bin/env python3
"""jay-second-brain CI checks (updated 2026-12-17 for SCHEMA v2.8.0).

Hard fail: unparseable frontmatter, broken relative Markdown links,
generic secret-shaped strings, values outside the SCHEMA controlled
vocabularies (categories/status/lang/type, map period_ids), and
index/CHANGELOG version mismatch.
Warn only: backfill backlog (missing fields, legacy plain-URL sources,
sources objects missing fields, placeholder links, broken wikilinks,
expired stale_after) -- known P1/P2 tracked by the hourly lint and the
daily backfill batch, so phase 1 must not block PRs on them. Promote to
hard fail once the backlog is cleared.
Warn only (knowledge quality, SCHEMA v2.8.0, notes/ only): main-text
length below the floor, fewer than 2 sources, Facebook-only sources,
missing 出處與回訪 / 附錄 sections, and type: synthesis with a main
text under 300 chars. These are form indicators only -- passing them
does not prove an entry is L2 compiled knowledge; the depth/trace/reuse
review and human sign-off decide that. Quality warnings never block.
No private patterns are listed here: this file is public. Private-pattern
checks stay in the local pre-publication gate.
Vocabulary lists mirror SCHEMA.md; update both in the same PR.
"""
import datetime, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXEMPT = {"README.md", "CHANGELOG.md", "index.md", "SCHEMA.md"}
SECRET = re.compile(r"(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:\|[^\]]*)?\]\]")
CATEGORIES = {"taiwan-history", "taiwan-culture", "taiwan-literature", "taiwan-art",
              "taigi", "taigi-production", "ai-tools", "ai-tech", "ai-cli", "mcp",
              "skills", "github", "guide", "method", "fcc", "herdr",
              "desktop-commander", "cross-machine", "tailscale", "second-brain",
              "geopolitics"}
STATUS = {"active", "draft", "superseded", "retired"}
LANG = {"zh-TW", "nan-TW", "hak-TW", "en"}
TYPE = {"entity", "concept", "source", "synthesis", "comparison", "query", "method", "guide"}
PERIOD_IDS = {"prehistoric", "paleolithic", "neolithic", "metal-age", "protohistoric",
              "dutch-spanish", "ming-zheng", "qing", "japanese-era", "postwar-roc"}
SOURCE_TYPES = {"article", "book", "archive", "video", "audio", "dataset", "other"}
SOURCE_FIELDS = ("title", "url", "accessed", "type")
errors, warnings = [], []

md_files = [p for p in sorted(ROOT.rglob("*.md")) if ".git" not in p.parts]
titles, stems = set(), set()
for md in md_files:
    stems.add(md.stem)
    stems.add(str(md.relative_to(ROOT))[:-3])
    txt0 = md.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"^title:\s*(.+)$", txt0, re.M)
    if m:
        titles.add(m.group(1).strip().strip('"').strip("'"))
    am = re.search(r"^aliases:\s*\[(.*)\]", txt0, re.M)
    if am:
        for a in am.group(1).split(","):
            a = a.strip().strip('"').strip("'")
            if a:
                titles.add(a)

# Version consistency: index version must equal latest CHANGELOG version.
idx = (ROOT / "index.md").read_text(encoding="utf-8", errors="replace")
chg = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8", errors="replace")
iv = re.search(r"版本：(v[\d.]+)", idx)
cv = re.search(r"^## (v[\d.]+)", chg, re.M)
if iv and cv and iv.group(1) != cv.group(1):
    errors.append(f"version mismatch: index {iv.group(1)} != CHANGELOG {cv.group(1)}")

today = datetime.date.today()
for md in md_files:
    rel = md.relative_to(ROOT)
    text = md.read_text(encoding="utf-8", errors="replace")
    if SECRET.search(text):
        errors.append(f"{rel}: secret-shaped string found")
    placeholder_links = 0
    for target in LINK.findall(text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path = target.split("#")[0]
        if path and not (md.parent / path).exists():
            if path.endswith(".md") or "/" in path:
                errors.append(f"{rel}: broken relative link -> {target}")
            else:  # placeholder text left by redaction, not a real path
                placeholder_links += 1
    if placeholder_links:
        warnings.append(f"{rel}: {placeholder_links} placeholder link(s) left by redaction")
    # wikilink 須解析到實際檔案位置（2026-12-17）：路徑式解析不到=錯誤
    # （檔名對目錄錯算斷鏈）；裸名解析不到=警告；缺反向連結=警告。
    no_code = re.sub(r"`[^`]*`", "", re.sub(r"```.*?```", "", text, flags=re.DOTALL))
    broken_wikilinks, path_broken = [], []
    for target in WIKILINK.findall(no_code):
        t = target.strip()
        if not t or t == "...":
            continue
        if "/" in t:
            if t not in stems:
                path_broken.append(t)
        elif t not in titles and t not in stems:
            broken_wikilinks.append(t)
    if path_broken:
        errors.append(f"{rel}: path wikilink not resolving to a real file -> "
                      + ", ".join(f"[[{t}]]" for t in path_broken[:5]))
    if broken_wikilinks:
        shown = ", ".join(f"[[{t}]]" for t in broken_wikilinks[:5])
        suffix = "" if len(broken_wikilinks) <= 5 else f" (+{len(broken_wikilinks) - 5} more)"
        warnings.append(f"{rel}: wikilink target(s) not found -> {shown}{suffix}")
    if md.name in EXEMPT:
        continue
    if not text.startswith("---\n"):
        warnings.append(f"{rel}: no frontmatter")
        continue
    end = text.find("\n---", 4)
    if end == -1:
        errors.append(f"{rel}: frontmatter not closed")
        continue
    fm = text[4:end]
    for field in ("title:", "status:", "lang:", "sources:"):
        if not re.search(rf"^{field}", fm, re.M):
            warnings.append(f"{rel}: frontmatter missing {field[:-1]}")
    # reviewed.by 口徑（SCHEMA 2026-12-17）：(a)交叉查核寫明哪幾家
    # (b)編譯者簽核（誰+日期+開原文/編譯查核）；泛稱舊格式列警告。
    bym = re.search(r"^\s+by:\s*(.+)$", fm, re.M)
    if bym:
        by = bym.group(1)
        named = any(k in by for k in ("Claude","ChatGPT","Gemini","Grok","Perplexity"))
        signer = bool(re.search(r"20\d\d-\d\d-\d\d", by)) and any(k in by for k in ("查核","簽核","編譯","實測","核對"))
        if not (named or signer):
            warnings.append(f"{rel}: reviewed.by 未寫明查核家數或編譯者簽核格式（待補記，不編造）")
    def scalar(field):
        m = re.search(rf"^{field}:\s*([^\s#]+)", fm, re.M)
        return m.group(1) if m else None
    for field, vocab in (("status", STATUS), ("lang", LANG), ("type", TYPE)):
        v = scalar(field)
        if v and v not in vocab:
            errors.append(f"{rel}: {field} '{v}' not in SCHEMA vocabulary")
    def list_values(field):
        """Read an inline [a, b] list or a YAML block list for one field."""
        m = re.search(rf"^{field}:\s*\[([^\]]*)\]", fm, re.M)
        if m:
            return [x.strip().strip('"').strip("'")
                    for x in m.group(1).split(",") if x.strip()]
        m = re.search(rf"^{field}:\s*$", fm, re.M)
        if not m:
            return []
        values = []
        for line in fm[m.end():].splitlines():
            if re.match(r"^[A-Za-z_][\w-]*:", line):
                break
            item = re.match(r"^\s*-\s+([^\s#]+)", line)
            if item:
                values.append(item.group(1).strip('"').strip("'"))
        return values

    for c in list_values("categories"):
        if c not in CATEGORIES:
            errors.append(f"{rel}: category '{c}' not in SCHEMA vocabulary")
    for p in list_values("period_ids"):
        if p not in PERIOD_IDS:
            errors.append(f"{rel}: period_id '{p}' not in SCHEMA map vocabulary v1")

    # Sources are backlog warnings, aggregated per file. Parse every list
    # item regardless of which key comes first; the earlier title-first
    # pattern missed url-first objects and never checked for a missing
    # title, so it understated the known backfill backlog.
    src = re.search(r"^sources:[ \t]*(.*)$", fm, re.M)
    if src and src.group(1).strip() not in ("[]", ""):
        warnings.append(f"{rel}: sources is not a list of objects")
    elif src and src.group(1).strip() == "":
        block_lines = []
        for line in fm[src.end():].splitlines():
            if re.match(r"^[A-Za-z_][\w-]*:", line):
                break
            block_lines.append(line)
        items, current = [], None
        for line in block_lines:
            if re.match(r"^\s*-\s+", line):
                current = [line]
                items.append(current)
            elif current is not None:
                current.append(line)
        plain_urls = 0
        missing = Counter()
        for item_lines in items:
            item = "\n".join(item_lines)
            if re.match(r"^\s*-\s+https?://", item):
                plain_urls += 1
                continue
            fields = dict(re.findall(
                r"^\s*-?\s*(title|url|accessed|type):\s*(.*?)\s*$",
                item, re.M))
            for field in SOURCE_FIELDS:
                if not fields.get(field):
                    missing[field] += 1
            source_type = fields.get("type", "").strip('"').strip("'")
            if source_type and source_type not in SOURCE_TYPES:
                errors.append(
                    f"{rel}: source type '{source_type}' not in SCHEMA vocabulary")
        if plain_urls:
            warnings.append(
                f"{rel}: {plain_urls} source(s) still plain-URL format "
                "(backfill to objects)")
        if missing:
            detail = ", ".join(f"{field} x{missing[field]}"
                               for field in SOURCE_FIELDS if missing[field])
            warnings.append(f"{rel}: sources missing field(s): {detail}")
    m = re.search(r"^stale_after:\s*(\d{4}-\d{2}-\d{2})", fm, re.M)
    if m and datetime.date.fromisoformat(m.group(1)) < today:
        warnings.append(f"{rel}: stale_after {m.group(1)} expired")

    # Knowledge-quality form warnings (SCHEMA v2.8.0, warn-only, notes/ only).
    # Main text excludes frontmatter and the 出處與回訪 / 附錄 / 相關 sections,
    # so appendix length never inflates main-text depth.
    if rel.parts and rel.parts[0] == "notes":
        body = text[end + 4:]
        main_parts, in_excluded = [], False
        for line in body.splitlines():
            heading = re.match(r"^#{1,6}\s+(.*)$", line)
            if heading:
                in_excluded = any(k in heading.group(1)
                                  for k in ("出處與回訪", "附錄", "相關"))
                if in_excluded:
                    continue
            if not in_excluded:
                main_parts.append(line)
        main_len = len(re.sub(r"\s", "", "\n".join(main_parts)))
        if main_len < 500:
            warnings.append(
                f"{rel}: quality: main text {main_len} chars (< 500 floor; "
                "L2 candidate suggests >= 1500)")
        if scalar("type") == "synthesis" and main_len < 300:
            warnings.append(
                f"{rel}: quality: type synthesis but main text only "
                f"{main_len} chars (< 300)")
        src_urls = re.findall(r"^\s*-?\s*url:\s*(\S+)", fm, re.M)
        if not src_urls:  # legacy plain-URL source items
            src_urls = re.findall(r"^\s*-\s+(https?://\S+)", fm, re.M)
        if len(src_urls) < 2:
            warnings.append(
                f"{rel}: quality: sources {len(src_urls)} (< 2 independent "
                "sources required)")
        if src_urls and all("facebook.com" in u for u in src_urls):
            warnings.append(
                f"{rel}: quality: Facebook-only sources "
                f"({len(src_urls)}); an institutional/original source is required")
        if not re.search(r"^#{1,6}\s+.*出處與回訪", body, re.M):
            warnings.append(f"{rel}: quality: missing 出處與回訪 section")
        if not re.search(r"^#{1,6}\s+.*附錄", body, re.M):
            warnings.append(
                f"{rel}: quality: missing 附錄 section "
                "(verification record / contradictions / unresolved)")

for w in warnings:
    print(f"::warning::{w}")
for e in errors:
    print(f"::error::{e}")
print(f"checked: {len(warnings)} warnings, {len(errors)} errors")
sys.exit(1 if errors else 0)
