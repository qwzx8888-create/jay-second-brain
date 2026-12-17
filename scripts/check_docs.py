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
Pre-push L2 self-check (2026-12-17, notes/ + guides/ entries, codes
Q1-Q8): status/quality consistency, F2 independent-source count,
claim reconciliation table, per-source independent field, role name
YEN in body, wikilink path resolution + reverse link, and the
platform-domain ruling (Q8: a platform domain such as github.com or
doi.org is not itself an institution/publisher; independent is judged
by publisher/author institution -- different publishers on one
platform may each be independent, multiple repos/pages from one
publisher may not). Default CI mode
reports Q1-Q8 as warnings for the whole repo (legacy backlog must not
break CI); `--pre-push [file...]` makes them hard FAIL for the scoped
batch files only (no file = git-changed .md; `--pre-push --all` = every
entry, audit mode). Push only after the scoped run passes; see SCHEMA
"推前 L2 自查硬檢查".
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
import datetime, re, subprocess, sys
from urllib.parse import unquote, urlparse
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

# ---- pre-push scope (Q1-Q8 hard only for scoped batch files) ----
PRE_PUSH = "--pre-push" in sys.argv[1:]
PRE_ALL = "--all" in sys.argv[1:]
_scope_args = [a for a in sys.argv[1:] if a not in ("--pre-push", "--all")]
if _scope_args and not PRE_PUSH:
    print("usage: check_docs.py [--pre-push [--all | file...]]", file=sys.stderr)
    sys.exit(2)
def _git_changed():
    out = set()
    for cmd in (["git", "diff", "--name-only", "HEAD"],
                ["git", "ls-files", "--others", "--exclude-standard"]):
        try:
            r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
            out.update(x.strip() for x in r.stdout.splitlines() if x.strip())
        except OSError:
            pass
    return sorted(out)
if PRE_PUSH and PRE_ALL:
    scope = None  # every entry
elif PRE_PUSH and _scope_args:
    scope = {str(Path(a).resolve().relative_to(ROOT.resolve()))
             if Path(a).resolve().is_relative_to(ROOT.resolve()) else a
             for a in _scope_args}
elif PRE_PUSH:
    scope = {x for x in _git_changed() if x.endswith(".md")}
else:
    scope = set()
def in_scope(rel):
    return PRE_PUSH and (scope is None or str(rel) in scope)
prepush_failures = []  # (rel, code, msg) hard failures in scope
prepush_backlog = []   # same checks, out of scope / CI mode -> warnings

md_files = [p for p in sorted(ROOT.rglob("*.md")) if ".git" not in p.parts]
titles, stems = set(), set()
link_map = {}   # rel-path-noext / stem / title / alias -> Path
stem_paths = {}
for md in md_files:
    stems.add(md.stem)
    stems.add(str(md.relative_to(ROOT))[:-3])
    link_map.setdefault(str(md.relative_to(ROOT))[:-3], md)
    stem_paths.setdefault(md.stem, []).append(md)
    txt0 = md.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"^title:\s*(.+)$", txt0, re.M)
    if m:
        titles.add(m.group(1).strip().strip('"').strip("'"))
        link_map.setdefault(m.group(1).strip().strip('"').strip("'"), md)
    am = re.search(r"^aliases:\s*\[(.*)\]", txt0, re.M)
    if am:
        for a in am.group(1).split(","):
            a = a.strip().strip('"').strip("'")
            if a:
                titles.add(a)
                link_map.setdefault(a, md)

for _stem, _paths in stem_paths.items():
    if len(_paths) == 1:
        link_map.setdefault(_stem, _paths[0])

# Version consistency: index version must equal latest CHANGELOG version.
idx = (ROOT / "index.md").read_text(encoding="utf-8", errors="replace")
chg = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8", errors="replace")
iv = re.search(r"版本：(v[\d.]+)", idx)
cv = re.search(r"^## (v[\d.]+)", chg, re.M)
if iv and cv and iv.group(1) != cv.group(1):
    errors.append(f"version mismatch: index {iv.group(1)} != CHANGELOG {cv.group(1)}")


# ---- Q1-Q8 pre-push L2 self-check (notes/ + guides/ entries) ----
def _fm_block(fm, key):
    """Indented sub-fields of a frontmatter mapping block, as dict."""
    m = re.search(rf"^{key}:[ \t]*$", fm, re.M)
    if not m:
        return None
    out = {}
    for line in fm[m.end():].splitlines():
        if re.match(r"^[A-Za-z_][\w-]*:", line):
            break
        mm = re.match(r"^\s+([\w-]+):\s*(.*?)\s*$", line)
        if mm:
            out[mm.group(1)] = mm.group(2).strip('"').strip("'")
    return out

def _source_items(fm):
    """sources list items as dicts; plain-URL items -> {'_plain': url}."""
    src = re.search(r"^sources:[ \t]*(.*)$", fm, re.M)
    if not src or src.group(1).strip() == "[]":
        return []
    if src.group(1).strip():
        return [{"_plain": src.group(1).strip()}]
    items, current = [], None
    for line in fm[src.end():].splitlines():
        if re.match(r"^[A-Za-z_][\w-]*:", line):
            break
        if re.match(r"^\s*-\s+", line):
            current = [line]; items.append(current)
        elif current is not None:
            current.append(line)
    out = []
    for lines in items:
        item = "\n".join(lines)
        pm = re.match(r"^\s*-\s+(https?://\S+)", item)
        if pm:
            out.append({"_plain": pm.group(1)}); continue
        out.append(dict(re.findall(
            r"^\s*-?\s*([\w-]+):\s*(.*?)\s*$", item, re.M)))
    return out

def _claim_table(body):
    """(found, rows) for a claim/對帳 heading followed by a md table.
    rows = data-row cell lists (header/separator excluded)."""
    lines = body.splitlines()
    for i, line in enumerate(lines):
        h = re.match(r"^#{1,6}\s+(.*)$", line)
        if not h or not re.search(r"claim|對帳|主張與來源對照|主張對照",
                                  h.group(1), re.I):
            continue
        rows, seen_sep = [], False
        for nxt in lines[i + 1:]:
            if re.match(r"^#{1,6}\s+", nxt) and rows:
                break
            if re.match(r"^\|?[\s:|-]+\|?$", nxt) and "-" in nxt:
                seen_sep = True; continue
            if nxt.strip().startswith("|"):
                if seen_sep:
                    rows.append([c.strip() for c in
                                 nxt.strip().strip("|").split("|")])
            elif rows:
                break
        if rows:
            return True, rows
    return False, []

# ---- 平台網域 independent 口徑（2026-12-17 裁決，Q8；SCHEMA/技能同口徑）----
# 平台網域本身不算機構、不算發布者：independent 依發布者/作者機構判定，
# 不依網域判定。同平台不同發布者可各自 independent:true；同發布者多
# repo/多頁/多篇至多一筆 true，其餘 false。fork/mirror/轉載同一上游
# 即使帳號不同也算同一來源（腳本查不到，靠登記與人工簽核）。
# owner 可由 URL 路徑判定者（github/gitlab/bitbucket/huggingface/
# youtube 頻道/medium 作者/facebook 專頁/x/instagram/threads 帳號）
# 以 platform:owner 為發布者鍵，同鍵重複標 true = Q8 FAIL。
# owner 無法由 URL 判定者（doi.org 解析器、arxiv/zenodo/archive.org/
# osf/researchgate/semanticscholar 等寄存/彙編平台）網域不折算成一個
# 機構、也不自動算多個機構：每筆以其識別路徑暫計，另發 Q8W 警告，
# independent:true 須在附錄註明發布者/作者機構並經人工簽核。
PLATFORM_OWNER_DOMAINS = {
    "github.com", "gitlab.com", "bitbucket.org", "huggingface.co",
    "youtube.com", "medium.com", "facebook.com", "x.com",
    "twitter.com", "instagram.com", "threads.net",
}
PLATFORM_UNKNOWN_DOMAINS = {
    "doi.org", "dx.doi.org", "arxiv.org", "zenodo.org", "archive.org",
    "osf.io", "researchgate.net", "semanticscholar.org", "youtu.be",
    "wikipedia.org", "wikimedia.org", "drive.google.com",
    "docs.google.com", "notion.so",
}
_PLATFORM_RESERVED = {  # 路徑首段是平台功能頁、不是發布者
    "watch", "shorts", "photo", "photos", "profile.php", "search",
    "explore", "login", "signup", "settings", "features", "about",
    "orgs", "topics", "marketplace", "notifications", "messages",
}

def _platform_kind(domain):
    if domain in PLATFORM_OWNER_DOMAINS or domain.endswith(".medium.com"):
        return "platform-owner"
    if (domain in PLATFORM_UNKNOWN_DOMAINS
            or domain.endswith(".wikipedia.org")
            or domain.startswith("scholar.google.")
            or domain.endswith(".notion.site")):
        return "platform-unknown"
    return None

def publisher_key(url):
    """回 (key, kind, domain)。kind: publisher（一般網域=發布者代理）/
    platform-owner（平台+路徑發布者）/ platform-unknown（平台寄存，
    URL 判不出發布者）/ unknown（無 URL）。"""
    try:
        parsed = urlparse(url or "")
        domain = (parsed.hostname or "").lower()
    except ValueError:
        return "", "unknown", ""
    if domain.startswith("www."):
        domain = domain[4:]
    if not domain:
        return "", "unknown", ""
    segments = [unquote(s).lower() for s in parsed.path.split("/") if s]
    kind = _platform_kind(domain)
    if kind is None:
        return domain, "publisher", domain
    if domain.endswith(".medium.com"):
        return f"medium.com:{domain[:-len('.medium.com')]}", kind, domain
    if kind == "platform-unknown":
        ident = "/".join(segments)
        return f"unknown:{domain}:{ident}", kind, domain
    owner = ""
    if domain == "huggingface.co" and segments and \
            segments[0] in ("datasets", "models", "spaces", "papers"):
        owner = segments[1] if len(segments) > 1 else ""
    elif domain == "youtube.com" and segments:
        if segments[0].startswith("@"):
            owner = segments[0]
        elif segments[0] in ("channel", "c", "user") and len(segments) > 1:
            owner = segments[1]
    elif segments:
        owner = segments[0].lstrip("@")
    if not owner or owner in _PLATFORM_RESERVED:
        ident = "/".join(segments)
        return f"unknown:{domain}:{ident}", "platform-unknown", domain
    return f"{domain}:{owner}", "platform-owner", domain

def q8_checks(items):
    """items: sources dict 清單（含 url/independent，純 URL 用 _plain）。
    同發布者鍵重複標 independent:true -> Q8；平台寄存判不出發布者
    -> Q8W advisory。回 [(code, msg)]，與 check_docs.py 同口徑。"""
    out, seen = [], {}
    for n, it in enumerate(items, 1):
        if it.get("independent") != "true":
            continue
        url = it.get("url") or it.get("_plain") or ""
        key, kind, domain = publisher_key(url)
        if kind == "platform-unknown":
            out.append(("Q8W",
                        f"sources[{n}] 平台網域 {domain} 本身不算機構，"
                        "URL 判不出發布者/作者機構；independent:true "
                        "須在附錄註明發布者/作者機構並人工簽核"))
        if not key:
            continue
        if key in seen:
            out.append(("Q8",
                        f"sources[{seen[key]}] 與 sources[{n}] 同發布者"
                        f"（{key}）卻都標 independent:true；同發布者多 "
                        "repo/多頁/多篇不獨立，至多一筆 true、其餘 false"
                        "（平台網域本身不算機構，依發布者/作者機構判定）"))
        else:
            seen[key] = n
    return out

def q_checks(rel, fm, body, status):
    """Return [(code, msg)] Q1-Q8 violations for one entry.
    Claim-row F2 source-count is advisory only (returned as Q2W):
    the template entry itself has F2 rows resting on one archive
    source, so that call stays with human sign-off, not the script."""
    out = []
    quality = _fm_block(fm, "quality")
    level = fact = pub = None
    if quality is None:
        out.append(("Q1", "缺 quality 欄位（level/fact_level/publishable）"))
    else:
        level, fact = quality.get("level"), quality.get("fact_level")
        pub = quality.get("publishable")
        if level not in ("L0", "L1", "L2"):
            out.append(("Q1", f"quality.level 缺漏或不合法：{level!r}"))
        if fact not in ("F1", "F2", "F3", "F4", "FU"):
            out.append(("Q1", f"quality.fact_level 缺漏或不合法：{fact!r}"))
        if pub not in ("true", "false"):
            out.append(("Q1", f"quality.publishable 缺漏或不合法：{pub!r}"))
    if status == "active":
        if pub == "false":
            out.append(("Q1", "status:active 但 quality.publishable:false"
                              "（未 publishable 不得 active，應 draft）"))
        if level in ("L0", "L1"):
            out.append(("Q1", f"status:active 但 quality.level:{level}"
                              "（L0/L1 不得 active，應 draft）"))
        if quality is None:
            out.append(("Q1", "status:active 但無 quality 分級"
                              "（未判定不得 active）"))
    if pub == "true":
        if level != "L2":
            out.append(("Q1", f"publishable:true 但 level:{level}（須 L2）"))
        if status != "active":
            out.append(("Q1", f"publishable:true 但 status:{status}"
                              "（一致性：publishable 條目應 active）"))
        if fact not in ("F1", "F2"):
            out.append(("Q1", f"publishable:true 但 fact_level:{fact}"
                              "（主文只收 F1/F2）"))
        reviewed = _fm_block(fm, "reviewed") or {}
        if not reviewed.get("signoff"):
            out.append(("Q1", "publishable:true 但 reviewed.signoff 缺漏"
                              "（未人工簽核不得 publishable）"))
    items = _source_items(fm)
    if not items:
        out.append(("Q4", "sources 為空，無可追溯來源"))
    indep_true = 0
    for n, it in enumerate(items, 1):
        v = it.get("independent")
        if v not in ("true", "false"):
            out.append(("Q4", f"sources[{n}] 缺 independent:true/false"
                              + ("（純 URL 格式）" if "_plain" in it else "")))
        elif v == "true":
            indep_true += 1
    if fact == "F2" and indep_true < 2:
        out.append(("Q2", f"fact_level:F2 但 independent:true 僅 "
                          f"{indep_true} 筆（須 ≥2，F2 灌水）"))
    out.extend(q8_checks(items))  # Q8 平台網域/同發布者口徑
    found, rows = _claim_table(body)
    if not found:
        out.append(("Q3", "缺 claim 對帳表（附錄 claim/對帳小節須含"
                          "表格且至少一列主張）"))
    else:
        for row in rows:
            cells = " | ".join(row)
            if re.search(r"\bF2\b", cells):
                refs = set(re.findall(r"\bS\d+\b|\[\d+\]", cells))
                if len(refs) < 2:
                    out.append(("Q2W", "claim 表 F2 列來源引用 <2："
                                       + cells[:60]))
    if rows and fact != "FU" and any(re.search(r"\bFU\b", " | ".join(r)) for r in rows):
        out.append(("Q7", f"claim 表有 FU 列但 fact_level:{fact}（最弱主張原則，複合列有 FU 改 FU）"))
    no_code = re.sub(r"`[^`]*`", "",
                     re.sub(r"```.*?```", "", body, flags=re.DOTALL))
    yen = [i + 1 for i, ln in enumerate(no_code.splitlines())
           if re.search(r"\bYEN\b", ln)]
    if yen:
        out.append(("Q5", f"正文出現角色名 YEN（body 第 {yen[:5]} 行；"
                          "改「使用者」或角色名）"))
    if re.search(r"\bYEN\b", fm):
        out.append(("Q5W", "frontmatter 出現 YEN（建議同步改角色名，"
                           "警告不硬擋）"))
    return out

# Resolved outgoing wikilinks per file (for Q6 reverse-link check).
outgoing = {}
for _md in md_files:
    _txt = _md.read_text(encoding="utf-8", errors="replace")
    _nc = re.sub(r"`[^`]*`", "", re.sub(r"```.*?```", "", _txt, flags=re.DOTALL))
    outgoing[_md] = {link_map[t.strip()] for t in WIKILINK.findall(_nc)
                     if t.strip() in link_map}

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
    # Q6: reverse link must exist (entry targets only; index/SCHEMA etc.
    # exempt). Hard FAIL in --pre-push scope, backlog warning otherwise.
    # Bare-name unresolved targets likewise FAIL in scope (cannot verify
    # reverse); path-style unresolved already hard-fail above in all modes.
    if rel.parts and rel.parts[0] in ("notes", "guides"):
        no_reverse = []
        for dest in sorted(outgoing.get(md, ())):
            if dest == md:
                continue
            drel = dest.relative_to(ROOT)
            if not drel.parts or drel.parts[0] not in ("notes", "guides"):
                continue
            if md not in outgoing.get(dest, ()):
                no_reverse.append(str(drel)[:-3])
        q6 = []
        if no_reverse:
            q6.append("wikilink 缺反向連結（目標未連回本檔）-> "
                      + ", ".join(no_reverse[:5]))
        if broken_wikilinks:
            q6.append("裸名 wikilink 解析不到實際檔案 -> "
                      + ", ".join(broken_wikilinks[:5]))
        for msg in q6:
            if in_scope(rel):
                prepush_failures.append((str(rel), "Q6", msg))
                errors.append(f"{rel}: [Q6] {msg}")
            else:
                prepush_backlog.append((str(rel), "Q6", msg))
                if not PRE_PUSH:
                    warnings.append(f"{rel}: [Q6] {msg} (pre-push backlog)")
    if md.name in EXEMPT and not (rel.parts and rel.parts[0] in ("notes", "guides")):
        continue
    if not text.startswith("---\n"):
        warnings.append(f"{rel}: no frontmatter")
        if rel.parts and rel.parts[0] in ("notes", "guides"):
            msg = "無 frontmatter，缺 quality/status/sources"
            if in_scope(rel):
                prepush_failures.append((str(rel), "Q1", msg))
                errors.append(f"{rel}: [Q1] {msg}")
            else:
                prepush_backlog.append((str(rel), "Q1", msg))
                if not PRE_PUSH:
                    warnings.append(f"{rel}: [Q1] {msg} (pre-push backlog)")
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

    # Q1-Q8 pre-push L2 self-check (notes/ + guides/ entries).
    if rel.parts and rel.parts[0] in ("notes", "guides"):
        for code, msg in q_checks(rel, fm, text[end + 4:], scalar("status")):
            if code.endswith("W"):  # advisory, never hard
                if not PRE_PUSH or in_scope(rel):
                    warnings.append(f"{rel}: [{code}] {msg}")
            elif in_scope(rel):
                prepush_failures.append((str(rel), code, msg))
                errors.append(f"{rel}: [{code}] {msg}")
            else:
                prepush_backlog.append((str(rel), code, msg))
                if not PRE_PUSH:
                    warnings.append(f"{rel}: [{code}] {msg} (pre-push backlog)")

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
        # 獨立來源數依發布者鍵計，不依 URL 筆數/網域數計（Q8 口徑）：
        # 同平台不同發布者算多個、同發布者多 repo 只算一個、平台網域
        # 本身不算機構。判不出發布者的平台寄存以識別路徑暫計（Q8W）。
        _pub_keys = {publisher_key(it.get("url") or it.get("_plain") or "")[0]
                     for it in _source_items(fm)
                     if it.get("independent") == "true"}
        _pub_keys.discard("")
        if len(_pub_keys) < 2:
            warnings.append(
                f"{rel}: quality: independent publishers {len(_pub_keys)} "
                "(< 2 required; judged by publisher/author institution, "
                "not by platform domain -- see Q8)")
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
if PRE_PUSH:
    _scope_desc = "all entries" if scope is None else f"{len(scope)} scoped file(s)"
    _by_code = Counter(c for _, c, _ in prepush_failures)
    _files = len({f for f, _, _ in prepush_failures})
    if scope is not None and not any(
            x.split("/")[0] in ("notes", "guides") for x in scope):
        print("pre-push WARNING: scope contains no notes//guides/ entry; "
              "nothing was hard-checked (pass batch files explicitly)")
    print(f"pre-push L2 self-check ({_scope_desc}): "
          f"{'FAIL' if prepush_failures else 'PASS'} "
          f"{len(prepush_failures)} violation(s) in {_files} file(s) "
          f"{dict(sorted(_by_code.items()))}")
else:
    _by_code = Counter(c for _, c, _ in prepush_backlog)
    _files = len({f for f, _, _ in prepush_backlog})
    print(f"pre-push backlog (CI warn-only; hard FAIL only via --pre-push "
          f"on scoped batch files): {len(prepush_backlog)} violation(s) "
          f"in {_files} file(s) {dict(sorted(_by_code.items()))}")
sys.exit(1 if errors else 0)
