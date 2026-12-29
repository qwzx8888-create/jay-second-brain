#!/usr/bin/env python3
"""check_docs Q3 guides 目錄免表（SCHEMA v2.13.0，不限 L1）+ Q9 明標歸屬收斂成對測試（2026-12-29）。

跑法：python3 scripts/test_check_docs_q3q9.py
作法同 test_check_docs_q14q18.py：暫存目錄組最小 repo，逐案寫一領
條目跑 check_docs.py CI 模式，斷言 [Q3]/[Q9]/[Q9W] 警告出現/不出現。
每項規則通過/失敗各一案；Q9 明標案同時斷言 Q9W advisory 仍在
（收斂不擦除追蹤）。
"""
import shutil, subprocess, sys, tempfile, unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
FM = """---
title: 測試條目
status: {status}
lang: zh-TW
type: {type}
categories: [method]
quality:
  level: {level}
  fact_level: {fact}
  publishable: {pub}
reviewed:
  by: 編譯者查核 2026-12-29
  signoff: {signoff}
sources:
  - title: 公開來源
    url: https://example.org/a
    accessed: 2026-12-29
    type: article
    independent: true
{extra}---
"""
WITHHELD = """  - title: 線索來源
    url: null
    url_status: withheld-private
    private_queue_id: pq-test
    public_scope: unverified
    accessed: 2026-12-29
    type: article
    independent: false
"""
CLAIM = """
## 附錄：claim 對帳

| claim | 來源編號 | 事實等級 |
|---|---|---|
| 某事發生 | S1 | FU |
"""


def run_case(body, path="notes/test-entry.md", extra="", level="L1",
             fact="FU", pub="false", status="draft", signoff="pending",
             type="concept"):
    tmp = Path(tempfile.mkdtemp())
    try:
        (tmp / "scripts").mkdir()
        for name in ("check_docs.py", "check_mirror_manifest.py"):
            shutil.copy(SCRIPTS / name, tmp / "scripts" / name)
        (tmp / "index.md").write_text("# index\n版本：v0.0.1\n", encoding="utf-8")
        (tmp / "CHANGELOG.md").write_text("## v0.0.1\n", encoding="utf-8")
        (tmp / "mirror-manifest.json").write_text('{"entries": []}', encoding="utf-8")
        entry = tmp / path
        entry.parent.mkdir(parents=True)
        entry.write_text(FM.format(extra=extra, level=level, fact=fact,
                                   pub=pub, status=status,
                                   signoff=signoff, type=type) + body,
                         encoding="utf-8")
        r = subprocess.run([sys.executable, str(tmp / "scripts" / "check_docs.py")],
                           capture_output=True, text=True)
        return r.stdout + r.stderr
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


class Q3GuidesExemption(unittest.TestCase):
    def test_guide_l1_without_claim_table_passes(self):
        out = run_case("\n# 指南\n\n照此步驟操作。\n",
                       path="guides/test-guide.md", type="guide")
        self.assertNotIn("[Q3]", out)

    def test_note_without_claim_table_fails(self):
        out = run_case("\n# 筆記\n\n某事發生。\n")
        self.assertIn("[Q3]", out)

    def test_guide_l2_without_claim_table_passes(self):
        out = run_case("\n# 指南\n\n照此步驟操作。\n",
                       path="guides/test-guide.md", type="guide",
                       level="L2", fact="F3")
        self.assertNotIn("[Q3]", out)

    def test_guide_publishable_without_claim_table_passes(self):
        out = run_case("\n# 指南\n\n照此步驟操作。\n",
                       path="guides/test-guide.md", type="guide",
                       level="L2", fact="F2", pub="true", status="active",
                       signoff="維護者交叉簽通過（2026-12-29）")
        self.assertNotIn("[Q3]", out)

    def test_guide_coverage_wording_still_fails(self):
        out = run_case("\n# 指南\n\nclaim 覆蓋率 100%。\n",
                       path="guides/test-guide.md", type="guide")
        self.assertIn("[Q3]", out)

    def test_guide_with_claim_table_rows_still_checked(self):
        # 免表不免查：表存在時列照查（F2 列單發布者 Q2）。
        body = ("\n# 指南\n\n照此步驟操作。\n\n## 附錄：claim 對帳\n\n"
                "| claim | 來源編號 | 事實等級 |\n|---|---|---|\n"
                "| 某事發生 | S1 | F2 |\n")
        out = run_case(body, path="guides/test-guide.md", type="guide",
                       fact="F3")
        self.assertIn("[Q2]", out)


class Q9MarkedAttribution(unittest.TestCase):
    def test_unmarked_summary_in_main_fails(self):
        out = run_case("\n貼文主張某事發生，留言精華補充了細節。\n"
                       "\n出處公開範圍未核實。\n" + CLAIM, extra=WITHHELD)
        self.assertIn("[Q9]", out)

    def test_marked_attribution_paragraph_passes_with_advisory(self):
        out = run_case("\n貼文主張某事發生（公開範圍未核實，主張層，"
                       "轉述等級 F3，不作事實結論）。\n" + CLAIM,
                       extra=WITHHELD)
        self.assertNotIn("[Q9]", out)
        self.assertIn("[Q9W]", out)

    def test_marker_in_other_paragraph_does_not_cover(self):
        out = run_case("\n本篇起點公開範圍未核實，僅作線索登記。\n"
                       "\n貼文主張某事發生，留言精華補充了細節。\n" + CLAIM,
                       extra=WITHHELD)
        self.assertIn("[Q9]", out)

    def test_trigger_only_in_source_section_passes(self):
        out = run_case("\n主文只寫公開查證部分。\n"
                       "\n## 出處與回訪\n\n原貼文公開範圍未核實，"
                       "留言精華見私人區。\n" + CLAIM, extra=WITHHELD)
        self.assertNotIn("[Q9]", out)
        self.assertIn("[Q9W]", out)

    def test_trigger_only_in_heading_passes(self):
        out = run_case("\n## 留言主張的查核結果\n\n"
                       "公開範圍未核實，逐項查核如下，結論列附錄。\n"
                       + CLAIM, extra=WITHHELD)
        self.assertNotIn("[Q9]", out)

    def test_no_unverified_phrase_no_q9(self):
        out = run_case("\n貼文主張某事發生。\n" + CLAIM)
        self.assertNotIn("[Q9]", out)
        self.assertNotIn("[Q9W]", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
