#!/usr/bin/env python3
"""SYNC 全掃機械檢查（SCHEMA「SYNC 全掃清單」執行面，v2.8.9）。

列出指定 repo 全部 open PR（分頁掃完），逐領判定是否已處理：
  - 指定審查者（預設阿文 ychuang1980517-bit）有 review（非 PENDING），或
  - 指定審查者有 issue comment／review comment 留痕，或
  - PR 掛有處理狀態 label（`sync:` 前綴，如 sync:waiting-author、
    sync:waiting-maintainer、sync:superseded），或
  - PR 已 merge／closed（歷史清單模式，如 --numbers 80,81,82）。
未處理者逐領輸出 FAIL 提醒並以 exit 1 結束（--warn-only 時只警告、exit 0，
供 PR CI 使用，避免新 PR 因其他未處理 PR 被擋死；每日排程用嚴格模式）。

用法：
  python3 scripts/check_sync_prs.py                 # 兩 repo open PR 全掃（嚴格）
  python3 scripts/check_sync_prs.py --warn-only     # PR CI 用
  python3 scripts/check_sync_prs.py --numbers 80,81,82   # 歷史清單對帳
  python3 scripts/check_sync_prs.py --fixture sim.json   # 離線模擬（測試用）

Token：讀 GH_TOKEN／GITHUB_TOKEN（CI 傳入）；公開 repo 無 token 亦可讀，
token 對跨 repo 回 404 時自動改無 token 重試一次。
只用標準函式庫。本腳本只讀 GitHub，不寫任何留言或 label。
"""
import argparse
import datetime
import json
import os
import sys
import urllib.error
import urllib.request

API = "https://api.github.com"
DEFAULT_REPOS = ["ychuang1980517-bit/jay-second-brain",
                 "ychuang1980517-bit/jay-muse-skills"]
DEFAULT_REVIEWER = "ychuang1980517-bit"  # 阿文
HANDLED_LABEL_PREFIX = "sync:"


def api_get(path, token):
    """GET GitHub API；回傳解析後 JSON。token 被拒（401/403/404）時無 token 重試。"""
    for use_token in ([True, False] if token else [False]):
        req = urllib.request.Request(API + path, headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "jay-second-brain-sync-check",
            **({"Authorization": f"Bearer {token}"} if use_token else {}),
        })
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as e:
            if use_token and e.code in (401, 403, 404):
                continue  # 跨 repo token 範圍不足：公開 repo 改無 token 讀
            raise


def api_list(path, token):
    """分頁掃到空為止（per_page=100）。"""
    items, page = [], 1
    while True:
        sep = "&" if "?" in path else "?"
        batch = api_get(f"{path}{sep}per_page=100&page={page}", token)
        if not batch:
            return items
        items.extend(batch)
        if len(batch) < 100:
            return items
        page += 1


def fetch_pr(owner_repo, number, token):
    pr = api_get(f"/repos/{owner_repo}/pulls/{number}", token)
    return enrich(owner_repo, pr, token)


def enrich(owner_repo, pr, token):
    n = pr["number"]
    pr["_reviews"] = api_list(f"/repos/{owner_repo}/pulls/{n}/reviews", token)
    pr["_issue_comments"] = api_list(
        f"/repos/{owner_repo}/issues/{n}/comments", token)
    pr["_review_comments"] = api_list(
        f"/repos/{owner_repo}/pulls/{n}/comments", token)
    pr["_repo"] = owner_repo
    return pr


def fetch_open(owner_repo, token):
    prs = api_list(f"/repos/{owner_repo}/pulls?state=open", token)
    return [enrich(owner_repo, pr, token) for pr in prs]


def login_of(item):
    return (item.get("user") or {}).get("login", "")


def disposition(pr, reviewer):
    """回傳 (handled: bool, reason: str)。"""
    for r in pr.get("_reviews", []):
        if login_of(r) == reviewer and r.get("state") != "PENDING":
            return True, f"{reviewer} review：{r.get('state')}"
    for c in pr.get("_issue_comments", []):
        if login_of(c) == reviewer:
            return True, f"{reviewer} comment 留痕"
    for c in pr.get("_review_comments", []):
        if login_of(c) == reviewer:
            return True, f"{reviewer} review comment 留痕"
    for label in pr.get("labels", []):
        name = label.get("name", "") if isinstance(label, dict) else str(label)
        if name.startswith(HANDLED_LABEL_PREFIX):
            return True, f"處理狀態 label：{name}"
    if pr.get("merged_at") or pr.get("merged"):
        return True, f"已 merge（{pr.get('merged_at') or 'merged'}）"
    if pr.get("state") == "closed":
        return True, "已 closed"
    return False, f"無 {reviewer} review/comment 留痕、無 sync: 處理狀態 label"


def age_hours(pr, now=None):
    created = pr.get("created_at")
    if not created:
        return None
    t = datetime.datetime.fromisoformat(created.replace("Z", "+00:00"))
    now = now or datetime.datetime.now(datetime.timezone.utc)
    return (now - t).total_seconds() / 3600


def evaluate(prs, reviewer, grace_hours=0, exclude=()):
    rows = []
    for pr in sorted(prs, key=lambda p: (p.get("_repo", ""), p["number"])):
        if (pr.get("_repo", ""), pr["number"]) in exclude:
            continue
        handled, reason = disposition(pr, reviewer)
        if not handled and grace_hours:
            age = age_hours(pr)
            if age is not None and age < grace_hours:
                handled, reason = True, f"寬限期內（開 {age:.1f}h < {grace_hours}h）"
        rows.append({"repo": pr.get("_repo", ""), "number": pr["number"],
                     "title": pr.get("title", ""), "author": login_of(pr),
                     "state": pr.get("state", ""), "draft": bool(pr.get("draft")),
                     "updated_at": pr.get("updated_at", ""),
                     "url": pr.get("html_url", ""),
                     "handled": handled, "reason": reason})
    return rows


def report(rows, warn_only=False):
    unhandled = [r for r in rows if not r["handled"]]
    print(f"SYNC 全掃清單：共 {len(rows)} 領"
          f"（已處理 {len(rows) - len(unhandled)}、未處理 {len(unhandled)}）")
    for r in rows:
        mark = "OK  " if r["handled"] else "FAIL"
        draft = " draft" if r["draft"] else ""
        print(f"[{mark}] {r['repo']}#{r['number']} {r['title']}"
              f"（作者 {r['author']}、{r['state']}{draft}、更新 {r['updated_at']}）"
              f"— {r['reason']} {r['url']}")
    # 對帳：開掃 N 領 = 已處理 + 未處理，逐領編號列明，不得漏領
    print("對帳：開掃 {} 領 = 處置 {} 領（{}）".format(
        len(rows), len(rows),
        "、".join(f"#{r['number']}" for r in rows) or "0 領"))
    for r in unhandled:
        level = "warning" if warn_only else "error"
        print(f"::{level}::SYNC 未處理：{r['repo']}#{r['number']} {r['title']}"
              f" — {r['reason']}；請補 review/comment 留痕或掛 sync: 處理狀態 label")
    if unhandled and not warn_only:
        print(f"FAIL：{len(unhandled)} 領 open PR 未處理，SYNC 未完成")
    elif unhandled:
        print(f"WARN：{len(unhandled)} 領 open PR 未處理（warn-only，不擋 PR）")
    else:
        print("PASS：全部 PR 皆有留痕或處理狀態，無漏領")
    return unhandled


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--repo", action="append", dest="repos",
                    help="owner/repo，可重複；預設兩領 repo 全掃")
    ap.add_argument("--reviewer", default=DEFAULT_REVIEWER)
    ap.add_argument("--numbers", help="歷史清單模式：逗號分隔 PR 編號（單一 repo）")
    ap.add_argument("--fixture", help="離線模擬 JSON（PR 物件清單，含 _reviews 等欄位）")
    ap.add_argument("--warn-only", action="store_true")
    ap.add_argument("--grace-hours", type=float, default=0)
    ap.add_argument("--exclude-pr", default="",
                    help="排除本領 PR（PR CI 用），格式 owner/repo#編號或純編號（第一領 repo）")
    ap.add_argument("--json", action="store_true", help="另輸出 JSON 結果")
    args = ap.parse_args(argv)
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    repos = args.repos or DEFAULT_REPOS

    if args.fixture:
        with open(args.fixture, encoding="utf-8") as f:
            prs = json.load(f)
        for pr in prs:
            pr.setdefault("_repo", repos[0])
    elif args.numbers:
        numbers = [int(x) for x in args.numbers.split(",") if x.strip()]
        prs = [fetch_pr(repos[0], n, token) for n in numbers]
    else:
        prs = []
        for repo in repos:
            found = fetch_open(repo, token)
            print(f"{repo}：open PR {len(found)} 領")
            prs.extend(found)

    exclude = set()
    if args.exclude_pr.strip():
        spec = args.exclude_pr.strip()
        if "#" in spec:
            repo, _, num = spec.rpartition("#")
            if num.isdigit():  # push 事件無 PR 編號時 spec 以 # 結尾，不排除
                exclude.add((repo, int(num)))
        else:
            exclude.add((repos[0], int(spec)))
    rows = evaluate(prs, args.reviewer, args.grace_hours, exclude)
    unhandled = report(rows, args.warn_only)
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    return 1 if unhandled and not args.warn_only else 0


if __name__ == "__main__":
    sys.exit(main())
