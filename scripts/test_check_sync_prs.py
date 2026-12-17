#!/usr/bin/env python3
"""check_sync_prs 離線測試：模擬 2026-12-17 的 #80/#81/#82 清單與未處理情境。

#80/#81：阿文 APPROVED review 簽 L1 入庫後 merge。
#82：阿文 comment 交叉 review 結論後 merge。
另加一領假想 open PR（無留痕、無 label）證明未處理會被抓出 FAIL，
以及 sync: label、寬限期、排除本領三條路徑。
跑法：python3 scripts/test_check_sync_prs.py
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import check_sync_prs as m

AWEN = {"login": "ychuang1980517-bit"}
MOCHI = {"login": "qwzx8888-create"}
REPO = "ychuang1980517-bit/jay-second-brain"


def pr(number, **kw):
    base = {"number": number, "title": f"PR {number}", "state": "open",
            "user": MOCHI, "labels": [], "_repo": REPO,
            "_reviews": [], "_issue_comments": [], "_review_comments": [],
            "created_at": "2026-12-17T14:40:00Z",
            "updated_at": "2026-12-17T14:55:00Z",
            "html_url": f"https://github.com/{REPO}/pull/{number}"}
    base.update(kw)
    return base


HISTORY_80_81_82 = [
    pr(80, state="closed", merged_at="2026-12-17T14:54:24Z",
       _reviews=[{"user": AWEN, "state": "APPROVED"}]),
    pr(81, state="closed", merged_at="2026-12-17T14:54:35Z",
       _reviews=[{"user": AWEN, "state": "APPROVED"}]),
    pr(82, state="closed", merged_at="2026-12-17T14:55:22Z", user=AWEN,
       _issue_comments=[{"user": AWEN}, {"user": MOCHI}]),
]


class TestSyncCheck(unittest.TestCase):
    def test_history_80_81_82_all_handled(self):
        rows = m.evaluate(HISTORY_80_81_82, m.DEFAULT_REVIEWER)
        self.assertEqual([r["number"] for r in rows], [80, 81, 82])
        self.assertTrue(all(r["handled"] for r in rows), rows)

    def test_open_without_trace_fails(self):
        rows = m.evaluate([pr(99)], m.DEFAULT_REVIEWER)
        self.assertFalse(rows[0]["handled"])
        self.assertIn("無", rows[0]["reason"])

    def test_other_reviewer_trace_does_not_count(self):
        rows = m.evaluate(
            [pr(99, _issue_comments=[{"user": MOCHI}],
                _reviews=[{"user": MOCHI, "state": "APPROVED"}])],
            m.DEFAULT_REVIEWER)
        self.assertFalse(rows[0]["handled"])

    def test_pending_review_does_not_count(self):
        rows = m.evaluate(
            [pr(99, _reviews=[{"user": AWEN, "state": "PENDING"}])],
            m.DEFAULT_REVIEWER)
        self.assertFalse(rows[0]["handled"])

    def test_sync_label_counts_as_status(self):
        rows = m.evaluate(
            [pr(99, labels=[{"name": "sync:waiting-author"}])],
            m.DEFAULT_REVIEWER)
        self.assertTrue(rows[0]["handled"])

    def test_review_comment_counts(self):
        rows = m.evaluate(
            [pr(99, _review_comments=[{"user": AWEN}])], m.DEFAULT_REVIEWER)
        self.assertTrue(rows[0]["handled"])

    def test_exclude_current_pr(self):
        rows = m.evaluate([pr(99), pr(100)], m.DEFAULT_REVIEWER,
                          exclude={(REPO, 99)})
        self.assertEqual([r["number"] for r in rows], [100])

    def test_report_exit_semantics(self):
        rows = m.evaluate(HISTORY_80_81_82 + [pr(99)], m.DEFAULT_REVIEWER)
        unhandled = m.report(rows, warn_only=False)
        self.assertEqual([r["number"] for r in unhandled], [99])


if __name__ == "__main__":
    unittest.main(verbosity=2)
