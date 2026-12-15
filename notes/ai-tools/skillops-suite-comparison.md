---
title: SkillOps 三技能精簡對照表：skill-creator-advanced、skill-evolution、skill-optimizer
type: comparison
aliases: []
categories: [ai-tools, skills]
sources:
  - url: https://github.com/AllanYiin/skills/tree/main/skills/
    title: AllanYiin/skills（MIT，使用者 上傳 skills.zip 核對）
    accessed: 2026-12-11
status: active
stale_after: 2027-03-12
lang: zh-TW
created: 2026-12-11
updated: 2026-12-12
---

# SkillOps 三技能精簡對照表：skill-creator-advanced、skill-evolution、skill-optimizer

> 語言：台灣正體中文。整理時間：2026-12-11。來源：使用者 上傳的 `skills.zip`（277K），內含 Allan Yiin 的三個 skill，MIT 授權，首頁皆在 `github.com/AllanYiin/skills/tree/main/skills/`。本檔只讀、未安裝、未執行任何腳本；結論來自三份 `SKILL.md` 全文與檔案結構核對。
> 用途：以後自己建立 skill 時的參考書，不是直接安裝的說明。
> 2026-12-11 補：`skill-evolution` 已更新至 2026.8.15（使用者 同日上傳的 `skill-evolution.zip`，40K），本檔第 2 節與對照表已依新版修正；舊版為 2026.6.23。

## 結論

三個 skill 是一組 SkillOps，互相接棒：**建立新 skill → 從失敗改進 → 有數據後系統化優化**。不要只裝其中一個，也不要把 61 支腳本整包搬到 Muse。

|  | skill-creator-advanced | skill-evolution | skill-optimizer |
|---|---|---|---|
| 一句話 | 把「做 skill」變成可重複、可驗證的工程流程 | 把失敗經驗轉成可驗證的 skill 更新、eval 與治理決策 | 用 benchmark、rollout、held-out 驗證系統化優化既有 skill |
| 版本 | 2026.8.15 | 2026.8.15（新版；舊版 2026.6.23） | 2026.8.15 |
| 規模 | 114 個檔案，SKILL.md 245 行，references 29 份，scripts 61 支 | 39 個檔案，SKILL.md 235 行，references 12 份，scripts 1 支，schemas 6 份 | 10 個檔案，SKILL.md 168 行，references 4 份，scripts 0 支 |
| 輸入 | 目標工作、現有 skill、鄰近 skills、預期 hosts、eval／benchmark、已知回饋 | 至少一筆失敗案例：對話紀錄、tool trace、錯誤訊息、使用者糾正、benchmark regression | 目標 skill 快照、train／validation／test 切分、評分器、成本限制、鄰近 skill |
| 輸出 | 邊界清楚、可安裝、可測的 skill 修改，以及可重跑的 gate 結果與限制 | evolution decision record：失敗分類、根因、最小修改、eval 新增、regression gate、相容性風險、rollback／retirement 決策 | optimization spec、候選 patch、paired gate 結果、adopt／reject／rollback 決策 |
| 適用 | 建立、改版、檢核、評估、拆併、淘汰、打包 skill | 失敗轉更新、regression 轉 eval、skill library drift 治理 | 既有 skill 有可重跑 baseline 與評分資料，要用 bounded edits 改善 |
| 不適用 | 一次性 prompt、單一 tool schema、應由 domain skill 直接完成的任務 | 沒有失敗證據的全新 skill 建立；執行 domain 任務；直接微調模型 | 從零建立 skill、單一未量化失敗、直接微調模型權重 |

## 1. skill-creator-advanced：建立

流程：界定工作與邊界 → 修正語意結構與證據 → 執行機械 gate → 交付與維護。

值得借用的做法：

- `description` 是觸發關鍵：要寫「用在什麼時候」與「不要用在什麼時候」，從「大致能用」調到「穩定觸發且不亂觸發」。
- 主檔要短，長內容放 `references/`，維持 progressive disclosure；每個 workflow 步驟都要有動作、輸入、輸出與驗證。
- 要有 output contract、examples、eval、regression gate、release evidence、lifecycle；任一必要 gate 為 FAIL／BLOCKED 就停止，人工 checklist 不能覆蓋機械 gate。
- 改名、合併、拆分、淘汰、退役是高風險變更，要走 migration governance，保留相容期與回滾路徑。

注意：61 支腳本很重，部分會執行 Claude CLI、使用網路與模型認證，在 Muse 雲端不一定能跑，不要整包搬。

## 2. skill-evolution：從失敗改進（2026.8.15 新版）

流程：確認證據與工具 → 正規化失敗案例與對照證據 → 分類根因並選擇 decision route → 選擇最小相容修改 → 轉成 eval 與 gate → 產出 patch 計畫或套用 scoped patch → 驗證並更新 lifecycle 證據。

新版（2026.8.15，相對 2026.6.23）的核心變化：

- 新增「六條 decision routes」：分類完成後依 intent、artifacts、risk、capability、authorization 選唯一 current route（`core-patch`、`lifecycle-governance`、`tool-environment`、`safety-stop`、`optimizer-handoff`、`creator-handoff`），每條 route 只載入自己的 references，不建立 module capsules；結構化 state 以 `schemas/decision-route.schema.json` 保存。
- 新增 `references/decision-routes.md`、`references/maintainer-index.md`，以及 `schemas/context-budget.schema.json`、`schemas/decision-route.schema.json`，`assets/evals/` 新增 `context-budget-trace.json`、`decision-route-example.json`。
- 成功案例不再直接當 lesson：單次成功不得直接升格成永久規則，須先有重複成功、baseline／失敗對照、變體或反例 eval，證據不足時只能是 `NO-CHANGE` 或 `EVAL-ONLY`；成功模式先成為 eval candidate，通過重複性、反例與成本檢查後才可轉成條件式規則。
- 安全訊號優先 `safety-stop`；已有 frozen scorer／held-out set 時直接 `optimizer-handoff`；同一輪只有一個 current route。
- 輸出結論新增 `FAIL`：任一 final／stage／policy gate 為 FAIL／BLOCKED 時，結論只能是 FAIL 或 BLOCKED；局部 PASS 只可列在定位資訊，須明確標註不具放行效力。

值得借用的做法：

- 失敗先分類：trigger、workflow、tool contract、環境漂移、安全／政策、output contract、library drift、eval 缺口、過時知識；一個失敗不能直接推出多個無關修改。
- 修改順序：no-change → eval-only → description 調整 → workflow gate → reference 規則 → script helper → regression gate → handoff → merge／split → deprecate／retire，選能阻止復發且影響面最小的方案。
- 每個接受的 lesson 至少對應一個 patch surface、eval 新增，或明確的 no-change 決定；結論只能是 NO-CHANGE／PATCH／EVAL-ONLY／ROLLBACK／MERGE-SPLIT／RETIRE／FAIL／BLOCKED。
- 不要把所有心得都塞進 `SKILL.md`，那會造成 over-trigger 與 context 膨脹。

## 3. skill-optimizer：用數據優化

方法來源：Microsoft SkillOpt。把 skill 文件視為可訓練的文字狀態，target agent 凍結，optimizer 只分析 trajectory 並提出修改。

流程：固定目標、baseline 與切分 → 收集 rollout 與反思訊號 → 產生有上限的候選修改 → held-out validation gate → final test、ROI 與相容性審查 → 採納、記錄與後續監控。

值得借用的做法：

- 沒有 paired held-out 證據，就不能宣稱已改善，只能輸出 BENCHMARK-DESIGN 或 CANDIDATE-PATCH。
- validation／test 不能包含 optimizer 用來產生修改的 train／dream 例子；每輪只改少數變數，大改寫要保留舊版與 rollback 路徑。
- 被 gate 拒絕的修改要保存原因，下一輪避免重複同類錯誤；多輪後只有跨 epoch 都成立的經驗，才寫成長期規則。
- 採納前至少要有 old-skill baseline 與 candidate-skill validation 比較，並通過 pass-rate、成本、延遲、trigger 與鄰近混淆門檻。

## 三者如何交棒

- 建立新 skill：`skill-creator-advanced`
- 失敗、糾正、regression、drift：`skill-evolution` 先產出演化決策，再交給 creator 或 domain skill 實作
- 已有評分資料、benchmark、held-out 切分：`skill-optimizer` 做採納／回退決策
- Domain 任務本身：交給對應的 domain skill，不要塞進這三個 ops skill

## 對 Muse、對 使用者 的對照

- Muse 自訂 skill 的位置：`custom-skills 資料夾/<名稱>/SKILL.md`；範本在 `/opt/muse/skills/custom-connector-setup/templates/skill/`。目前自訂 skill 是空的（2026-12-11 核對）。
- 系統 skill 共 57 個，在 `/opt/muse/skills/`，概念與這三個 skill 相通：主檔短、references 分層、description 決定觸發。
- 起手建議：先用 creator 的 quickstart 起一領輕量版，只留 name、description、decision boundary、workflow、output contract；失敗後照 evolution 補 eval；有數據後才照 optimizer 做對照。
- 不要整包搬的：61 支 audit／benchmark 腳本、release evidence、ROI dashboard、lifecycle 報表；等真正要發布、要長期維護一領 skill 時再加。

## 來源

- `skill-creator-advanced/SKILL.md`，版本 2026.8.15，`github.com/AllanYiin/skills/tree/main/skills/skill-creator-advanced`
- `skill-evolution/SKILL.md`，版本 2026.8.15（新版；舊版 2026.6.23），`github.com/AllanYiin/skills/tree/main/skills/skill-evolution`
- `skill-optimizer/SKILL.md`，版本 2026.8.15，`github.com/AllanYiin/skills/tree/main/skills/skill-optimizer`
- 原始檔案：使用者 2026-12-11 上傳的 `skills.zip`，三領 skill 共 148 個檔案；新版 `skill-evolution.zip`（40K），`skill-evolution/` 共 39 個檔案，SKILL.md 23,312 字節。


## 相關筆記

- [[notes/ai-tools/mcp-skill-tools-summary|MCP、Skill 與工具討論摘要]]
- [[notes/second-brain/how-to-build-second-brain|如何建立個人第二大腦]]
