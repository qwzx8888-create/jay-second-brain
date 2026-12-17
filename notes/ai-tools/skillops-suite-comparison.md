---
title: SkillOps 三技能對照 — creator、evolution、optimizer（2026-12-11 快照編譯版）
type: comparison
aliases: []
categories: [ai-tools, skills]
sources:
  - url: https://github.com/AllanYiin/skills/tree/main/skills/
    title: AllanYiin/skills（MIT，三技能原始 repo）
    type: article
    accessed: 2026-12-11
  - url: https://www.microsoft.com/en-us/research/blog/skillopt-agent-skills-as-trainable-parameters/
    title: SkillOpt — Microsoft Research 官方部落格
    type: article
    accessed: 2026-12-17
  - url: https://github.com/microsoft/skillopt/blob/HEAD/README.md
    title: microsoft/SkillOpt 官方 repo README
    type: article
    accessed: 2026-12-17
status: active
stale_after: 2027-01-17
lang: zh-TW
quality:
  level: L1
  fact_level: F2
  publishable: false
created: 2026-12-11
updated: 2026-12-17
reviewed:
  by: 阿文（2026-12-17 依 v2.8.0 品質標準編譯查核）；人工簽核待 YEN
  at: 2026-12-17
---

# SkillOps 三技能對照 — creator、evolution、optimizer（2026-12-11 快照編譯版）

> 快照聲明：三技能的版本與規模數字是 2026-12-11 讀取上傳檔案包（MIT 授權）核對的快照，之後上游可能已更新；方法結論可重用，數字引用時須標快照日期。主文只收 F1／F2 主張；數字矛盾更正與過時快照在附錄。

## 結論

三個 skill 是一組 SkillOps，互相接棒：**建立新 skill → 從失敗改進 → 有數據後系統化優化**。不要只裝其中一個，也不要把整包腳本搬進不相容的環境——借方法，不搬整包[F2：三份 SKILL.md 全文核對]。

## 對照表（原創轉換，快照 2026-12-11）

| 面向 | skill-creator-advanced | skill-evolution | skill-optimizer |
|---|---|---|---|
| 一句話 | 把「做 skill」變成可重複、可驗證的工程流程 | 把失敗經驗轉成可驗證的更新、eval 與治理決策 | 用 benchmark、rollout、held-out 驗證系統化優化既有 skill |
| 版本（快照） | 2026.8.15 | 2026.8.15（舊版 2026.6.23） | 2026.8.15 |
| 規模（快照） | 114 檔、scripts 61 支 | 39 檔、scripts 1 支、schemas 6 份 | 10 檔、scripts 0 支 |
| 輸入 | 目標工作、現有與鄰近 skills、eval／benchmark、已知回饋 | 至少一筆失敗案例（紀錄、trace、錯誤、糾正、regression） | 目標 skill 快照、train／validation／test 切分、評分器、成本限制 |
| 輸出 | 邊界清楚、可安裝可測的 skill 修改＋gate 結果 | evolution decision record（分類、根因、最小修改、eval、rollback／retirement 決策） | optimization spec、候選 patch、paired gate 結果、adopt／reject／rollback 決策 |
| 適用 | 建立、改版、檢核、拆併、淘汰、打包 | 失敗轉更新、regression 轉 eval、library drift 治理 | 已有可重跑 baseline 與評分資料，要用 bounded edits 改善 |
| 不適用 | 一次性 prompt、單一 tool schema | 無失敗證據的全新建立；直接微調模型 | 從零建立、單一未量化失敗 |

規模加總更正：三者合計 114＋39＋10＝**163 檔**；舊版寫「共 148 個檔案」是算術錯誤（F4），更正記錄在附錄。61 支腳本全在 creator 一領，不可誤讀為三領合計。

## 1. skill-creator-advanced：建立

流程：界定工作與邊界 → 修正語意結構與證據 → 執行機械 gate → 交付與維護。值得借用的做法[F2]：

- `description` 是觸發關鍵：寫清「何時用」與「何時不用」，從大致能用調到穩定觸發且不亂觸發。
- 主檔要短，長內容放 `references/`（progressive disclosure）；每步有動作、輸入、輸出、驗證。
- 要有 output contract、examples、eval、regression gate、lifecycle；任一必要 gate FAIL／BLOCKED 就停止，人工 checklist 不能覆蓋機械 gate。
- 改名、合併、拆分、淘汰是高風險變更，走 migration governance，保留相容期與回滾。

注意：61 支腳本很重，部分執行外部 CLI、使用網路與模型認證，搬移前逐支評估環境相容性。

## 2. skill-evolution：從失敗改進

流程：確認證據 → 正規化失敗案例 → 分類根因選 decision route → 最小相容修改 → 轉 eval 與 gate → patch 計畫或 scoped patch → 驗證並更新 lifecycle。2026.8.15 版核心變化[F2]：六條 decision routes（core-patch、lifecycle-governance、tool-environment、safety-stop、optimizer-handoff、creator-handoff）一次只走一條；成功案例不直接升格永久規則（須重複成功、對照或反例 eval，證據不足只能 NO-CHANGE 或 EVAL-ONLY）；安全訊號優先 safety-stop；任一 gate FAIL／BLOCKED 時結論只能 FAIL 或 BLOCKED，局部 PASS 不具放行效力。

值得借用：失敗先分類（trigger、workflow、tool contract、環境漂移、安全、output contract、drift、eval 缺口、過時知識），一個失敗不推出多個無關修改；修改順序由小到大（no-change → eval-only → description → workflow gate → reference → script → regression gate → handoff → merge／split → deprecate／retire），選能阻止復發且影響面最小者；每個 lesson 對應 patch、eval 或明確 no-change 決定。

## 3. skill-optimizer：用數據優化

方法來源是 Microsoft SkillOpt：把 skill 文件視為可訓練的文字狀態，target agent 凍結，optimizer 只分析 trajectory 並提出有上限的 add／delete／replace 修改，候選修改須通過 held-out validation gate 才採納[F2：Microsoft Research 官方部落格＋官方 repo 一致；其 benchmark 宣稱屬研究自述，見附錄]。

值得借用：沒有 paired held-out 證據不能宣稱已改善，只能輸出 BENCHMARK-DESIGN 或 CANDIDATE-PATCH；validation／test 不可含 optimizer 用過的 train 例子；每輪只改少數變數，保留舊版與 rollback；被拒修改保存原因作負回饋；採納前須 old baseline 對 candidate 的配對比較，含 pass-rate、成本、延遲、trigger 與鄰近混淆門檻。

## 交棒規則

- 建立新 skill → creator；失敗／糾正／regression／drift → evolution 先產決策，再交 creator 實作；已有評分資料與 held-out 切分 → optimizer 做採納／回退決策；domain 任務本身交 domain skill，不塞進 ops 三領。

## 出處與回訪

- 三技能原始 repo：https://github.com/AllanYiin/skills/tree/main/skills/
- SkillOpt 官方部落格：https://www.microsoft.com/en-us/research/blog/skillopt-agent-skills-as-trainable-parameters/
- SkillOpt 官方 repo：https://github.com/microsoft/skillopt/blob/HEAD/README.md

## 附錄：查證紀錄、矛盾與未裁決

### 數字矛盾更正

- F4 算術錯誤：舊版「三領共 148 個檔案」與分項（114＋39＋10＝163）矛盾，更正為 163；分項數字本身是 2026-12-11 快照，未重新盤點。
- F4 過時快照：舊版「目前自訂 skill 是空的（2026-12-11）」「系統 skill 共 57 個」屬當日環境快照，其後環境已變，移出主文；引用環境數字必須標日期、不可當現況。

### 查證紀錄

- 2026-12-11：讀三份 SKILL.md 全文與檔案結構，未安裝、未執行腳本；evolution 同日更新版一併核對。
- 2026-12-17：補 SkillOpt 官方來源（Microsoft Research 部落格＋repo），確認 optimizer 方法出處；SkillOpt 論文 benchmark 數字（52 cells 全勝等）是研究團隊自述，未獨立複現，標 F3，不入主文作效果保證。

### 未裁決清單（FU）

- FU：三技能上游目前版本與規模未再盤點，快照可能已過時（stale_after 2027-01-17）。
- FU：61 支 creator 腳本在目標環境的可跑比例未實測。

## 相關筆記

- [[notes/ai-tools/mcp-skill-tools-summary|MCP、Skill 與工具討論摘要]]
- [[notes/second-brain/how-to-build-second-brain|如何建立個人第二大腦]]
