#!/usr/bin/env python3
"""新 commit 作者/提交者信箱網域檢查（信箱止血，2026-12-17 定案）。

往後 commit 一律 GitHub noreply（users.noreply.github.com）或
GitHub web-flow（github.com）；其他網域 FAIL。只印 commit 短碼，不印信箱與網域本身。範圍：環境變數 COMMIT_RANGE（CI 傳入），
未設則查 HEAD 一筆。
"""
import os, subprocess, sys

ALLOWED = ("users.noreply.github.com", "github.com")
rng = os.environ.get("COMMIT_RANGE") or "HEAD~1..HEAD"
out = subprocess.run(
    ["git", "log", "--format=%h %ae %ce", rng],
    capture_output=True, text=True)
if out.returncode != 0:  # 淺 clone 無父 commit 等，退查 HEAD
    out = subprocess.run(["git", "log", "-1", "--format=%h %ae %ce"],
                         capture_output=True, text=True)
bad = []
for line in out.stdout.splitlines():
    parts = line.split()
    if len(parts) != 3:
        continue
    sha, author, committer = parts
    for role, email in (("author", author), ("committer", committer)):
        domain = email.rsplit("@", 1)[-1].lower()
        if domain not in ALLOWED:
            bad.append(f"{sha} {role} 信箱非 GitHub noreply 網域"
                       "（往後 commit 用 GitHub noreply，見 SCHEMA 信箱止血）")
for b in bad:
    print(f"::error::{b}")
print(f"commit email check: {len(bad)} violation(s)")
sys.exit(1 if bad else 0)
