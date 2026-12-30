#!/usr/bin/env python3
"""merge 後自動補列 mirror-manifest（2026-12-30 使用者核可）。

manifest 是衍生登記、不是知識真相：真相是內容頁。先 merge 才有
鏡像、再回真相補列會形成先後死結（PR #153–#184 實例），所以
新頁缺列不擋 merge（checker 降 WARN），merge 後由本腳本掃描
repo 頁面、照分工規則補 pending 列：
- owner：notes/taiwan-culture/ = mochi，其餘 = arwen
- notebook：阿文分類一類一本（滿 50 開同類第二本 -2、-3…）；
  台灣頁無時期欄位可機械判定，先入「跨時期總覽」pending，
  麻糬鏡像時再照時期改分本（改列不算重工）。
只補缺列，不動既有列、不刪殭屍列（殭屍列仍由 checker 擋）。
冪等：無缺列時不寫檔、exit 0。--check 只列缺列不寫檔。
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_mirror_manifest import (  # noqa: E402
    MANIFEST, MAX_SOURCES, expected_notebook, expected_owner, repo_pages)

TAIWAN_DEFAULT_NOTEBOOK = "跨時期總覽"


def pick_notebook(rel: str, counts: Counter) -> str:
    base = expected_notebook(rel) or TAIWAN_DEFAULT_NOTEBOOK
    if counts[base] < MAX_SOURCES:
        return base
    n = 2
    while counts[f"{base}-{n}"] >= MAX_SOURCES:
        n += 1
    return f"{base}-{n}"


def autofill(write: bool = True) -> list[dict]:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    entries = data["entries"]
    listed = {e["path"] for e in entries}
    counts = Counter(e["notebook"] for e in entries)
    added = []
    for rel in repo_pages():
        if rel in listed:
            continue
        nb = pick_notebook(rel, counts)
        row = {"path": rel, "owner": expected_owner(rel),
               "notebook": nb, "status": "pending"}
        entries.append(row)
        counts[nb] += 1
        added.append(row)
    if added and write:
        # 只 append 新列、保留既有順序，避免整檔重排 diff
        MANIFEST.write_text(
            json.dumps(data, ensure_ascii=False, indent=1) + "\n",
            encoding="utf-8")
    return added


if __name__ == "__main__":
    added = autofill(write="--check" not in sys.argv)
    for row in added:
        print(f"autofill pending: {row['path']} "
              f"({row['owner']}／{row['notebook']})")
    print(f"mirror manifest autofill: {len(added)} rows added")
