---
title: herdr 角色與自動派工 — 無內建角色，派工靠 lead 用 CLI（編譯版）
type: synthesis
aliases: []
categories: [ai-cli, herdr]
sources:
  - url: https://herdr.dev/tui/docs/agent-automation/
    title: herdr agent automation 官方文件
    type: article
    accessed: 2026-12-09
    independent: true
  - url: https://herdr.dev/tui/docs/cli-reference/
    title: herdr CLI reference 官方文件
    type: article
    accessed: 2026-12-09
    independent: false
  - url: https://herdr.dev/docs/integrations
    title: herdr integrations 官方文件
    type: article
    accessed: 2026-12-09
    independent: false
  - url: https://github.com/herdrdev/herdr
    title: herdr 官方 repo
    type: article
    accessed: 2026-12-17
    independent: false
status: draft
stale_after: 2027-01-17
lang: zh-TW
quality:
  level: L1
  fact_level: F3
  publishable: false
created: 2026-12-09
updated: 2026-12-17
reviewed:
  by: 阿文（2026-12-17 依 v2.8.0 品質標準編譯查核）；人工簽核待使用者
  at: 2026-12-17
---

# herdr 角色與自動派工 — 無內建角色，派工靠 lead 用 CLI（編譯版）

> ⚠️ 待簽核：本篇未經維護者人工簽核，`quality.level: L1`、`publishable: false`、`status: draft`；簽核前不作定版或公開宣稱，內容以查證日期與附錄等級為準。

> 主文為 F3 單機構主張（官方文件為據，嚴門口徑）；本頁 L1 draft、publishable false。顧問共識只作查證線索，不作證據——「五家一致」不等於已確認，確認來自開官方原文。分歧與未實測事項在附錄。

## 結論

herdr TUI（查證時點 v0.9.5）沒有內建 lead／orchestrator／coder／reviewer 角色設定，也沒有任務佇列或自動派工[F3（單一機構，嚴門口徑）：官方 agent-automation 與 CLI 文件]。這些名字是使用者給窗格／Agent 取的標籤；派工靠被指定為 lead 的 Agent 自己用 herdr CLI 指揮其他窗格。orchestrator 與 lead 是同一回事的兩種叫法，官方沒有這兩個概念。

## herdr 提供什麼、不提供什麼

| 提供 | 不提供 |
|---|---|
| workspaces／tabs／panes 組織 | 內建角色定義 |
| working／blocked／idle／done／unknown 狀態顯示 | 任務佇列 |
| CLI 與 socket API（開窗格、發提示、等狀態、讀輸出） | 自動分配／排程 |
| Agent 別名（rename）與整合（integration）狀態偵測 | 替你寫 lead 的派工邏輯 |

官方文件定位 herdr 為「自動化層」：一個 Agent 可以幫其他 Agent 開工作、看狀態、收結果，但會派工的 lead 是用提示詞與 skill 教出來的，不是 herdr 內建的[F3（單一機構，嚴門口徑）]。

## 名字只是別名

Agent 名稱格式為 `[a-z][a-z0-9_-]{0,31}`，在 live Agent 之間須唯一；名稱是目前窗格 Agent 的方便別名，Agent 結束、被釋放或取代時清除，不永久改窗格名[F3（單一機構，嚴門口徑）：官方 CLI 文件]。

## 讓 lead 真的會派工：五個步驟

1. **裝 herdr skill** 教 lead 用 CLI：`npx skills add herdrdev/herdr --skill herdr -g`，或用 `herdr --skill` 印出隨版本附的 skill 檔貼進 Agent 指示。skill 的硬規則：只有 `HERDR_ENV=1` 時才能用 herdr CLI，lead 須先檢查，不在 herdr 窗格內就停下[F3（單一機構，嚴門口徑）]。
2. **裝整合**（選用但建議）：`herdr integration install claude`、`herdr integration install codex` 等。整合讓狀態偵測更精準、重開機後恢復同一 session；沒裝整合，herdr 仍用畫面／程序偵測認 Agent[F3（單一機構，嚴門口徑）：官方 integrations 文件]。
3. **切窗格**：窗格須先存在且停在 shell 提示字元；`agent start` 不自己建窗格、不切版面。
4. **起名**：`herdr agent rename <pane> reviewer`，只對已被偵測到的 Agent 有效。
5. **給 lead 提示詞**：明講用 herdr CLI 指揮、不要發明 MCP／subagent／tmux，寫清角色分工、誰能寫誰只能看、做完回報什麼。

lead 實際會用的指令（官方 CLI reference）：`agent list`、`pane list`、`pane split`、`agent start --kind <kind> --pane <id>`、`agent prompt --wait --timeout`、`agent wait --until blocked`、`agent read --source recent-unwrapped`、`agent send-keys`，以及一般終端用的 `pane run`／`pane wait-output`／`pane read`[F3（單一機構，嚴門口徑）]。指令細節隨版本變動，以安裝版 `--help` 與官方文件為準。

## 兩個已確認的坑

### FCC 繞過坑

`herdr agent start coder --kind codex` 啟動的是原生 codex——`--kind` 選 canonical executable，會繞過 FCC 本機代理（127.0.0.1:8082）[F3（單一機構，嚴門口徑）：官方 kind 定義＋架構推論；顧問意見分布見附錄，不作證據]。想走 FCC 的做法：在窗格裡直接打 `fcc-codex`，再由 herdr 以程序／畫面偵測認出、rename 後派工。能否辨識取決於 fcc-codex 最後執行的程序是否為 codex，文件無明確保證、未實測（FU），裝好後要實際跑一次確認。

### Aider 限制（與多 Agent 頁統一說法）

Aider 不在 herdr 支援表與 kind 清單內，`agent start --kind` 無法啟動它；狀態可能顯示 unknown 或不顯示，`agent prompt --wait` 依賴狀態變化，可能出現 `agent_prompt_stalled`[F3（單一機構，嚴門口徑）：官方支援表查無 Aider]。只能改用 `pane run`／`pane wait-output`／`pane read` 當一般終端操作，享受不到整合的精準狀態與自動化。**結論：reviewer 不要用 fcc-aider，用 Codex 或 Claude 類受支援的殼。**[[notes/ai-cli/herdr-multi-agent|herdr 多 Agent 編排]]舊版曾推薦 fcc-aider 當 reviewer，已更正統一。

## lead 提示詞模板（可直接改用）

> 你是 lead，跑在 herdr 裡面。用 herdr CLI 指揮其他 Agent，不要自己發明 MCP、subagent 或 tmux。先確認 HERDR_ENV=1，不是 1 就停下來回報。再跑 herdr agent list，確認 coder 與 reviewer 在不在。角色：coder 負責寫程式、只有它能改檔案；reviewer 負責看 diff、只給意見不改檔案。任務：（寫一句總任務）。流程：叫 coder 做，做完等它 idle，再叫 reviewer 看；reviewer 有意見就叫 coder 改，改完再看一次。最後回報結果與改了哪些檔案。

## 出處與回訪

- Agent automation：https://herdr.dev/tui/docs/agent-automation/
- CLI reference：https://herdr.dev/tui/docs/cli-reference/
- Integrations：https://herdr.dev/docs/integrations
- 官方 repo：https://github.com/herdrdev/herdr

## 附錄：查證紀錄、矛盾與未裁決

### claim 對帳（主文關鍵主張）

| claim | 來源編號 | 事實等級 |
|---|---|---|
| herdr TUI 無內建 lead／orchestrator 角色、無任務佇列與自動派工 | S1、S2（S3、S4 同機構，independent: false） | F3（單一機構來源） |
| Agent 名稱格式與別名清除規則 | S2 官方 CLI 文件 | F3（單源） |
| 裝 skill／整合、HERDR_ENV=1 硬規則、lead 指令清單 | S1–S3 官方文件 | F3（單源） |
| --kind 啟動原生 CLI、繞過 FCC 代理 | S2 kind 定義＋架構推論 | F3（推論，未實測） |
| Aider 不在支援表與 kind 清單 | S3 官方文件查無 | F3（單源） |

### 查證紀錄

- 2026-12-09：查官方文件，五家 AI 顧問交叉檢查。顧問共識（無內建角色、派工靠 lead）與官方文件一致，但證據是官方文件本身；舊版寫「五家全部一致」作結論依據，違反「投票不能決定真相」，本次改寫。
- 顧問錯誤一例：曾有顧問稱官方文件查不到 `herdr integration install` 與 `npx skills add`，開原文後確認兩者皆有官方出處（integrations 頁與 agent-skill 頁）——查不到不等於不存在，須開原文。
- FCC 繞過坑的顧問意見分布：四家肯定、一家保留。保留意見提醒的辨識問題屬實，已列 FU；主文結論立基於 kind 的官方定義，不立基於票數。

### 未裁決清單（FU）

- FU：fcc-* 殼在窗格中啟動後，herdr 程序／畫面偵測的實際辨識率未實測。
- FU：桌面版（herdr-core 軌）的派工模型是否與 TUI 相同，本頁未查證；本頁結論只適用 TUI。
- FU：版號 v0.9.5 為 2026-12-15 第三方再查證之最新穩定版（見多 Agent 頁附錄）；新版若新增內建角色／佇列，本頁結論須重查，stale_after 2027-01-17。

## 相關筆記

- [[notes/ai-cli/herdr-multi-agent|herdr 多 Agent 編排]]
- [[notes/ai-cli/fcc-team-integration|FCC 免費 AI-CLI 團隊整合]]
- [[notes/cross-machine/tailscale-herdr-muse-chatgpt-antigravity]]
