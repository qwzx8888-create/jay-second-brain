---
title: herdr 多 Agent 編排 — TUI 與桌面版分軌（編譯版）
type: synthesis
aliases: []
categories: [ai-cli, herdr]
sources:
  - url: https://github.com/herdrdev/herdr
    title: herdr 官方 repo（herdrdev/herdr）
    type: article
    accessed: 2026-12-17
    independent: true
  - url: https://herdr.dev/
    title: herdr 官網
    type: article
    accessed: 2026-12-17
    independent: false
  - url: https://herdr.dev/docs/tui/configuration/supported-agents
    title: herdr TUI supported agents 官方文件
    type: article
    accessed: 2026-12-08
    independent: false
  - url: https://andrew.ooo/posts/herdr-agent-multiplexer-terminal-review/
    title: Herdr Review（第三方，2026-12-15 再查證版號）
    type: article
    accessed: 2026-12-17
    independent: true
status: draft
stale_after: 2027-01-17
lang: zh-TW
quality:
  level: L1
  fact_level: FU
  publishable: false
created: 2026-12-08
updated: 2026-12-17
reviewed:
  by: 阿文（2026-12-17 依 v2.8.0 品質標準編譯查核）；人工簽核待使用者
  at: 2026-12-17
---

# herdr 多 Agent 編排 — TUI 與桌面版分軌（編譯版）

> ⚠️ 待簽核：本篇未經維護者人工簽核，`quality.level: L1`、`publishable: false`、`status: draft`；簽核前不作定版或公開宣稱，內容以查證日期與附錄等級為準。

> 主文含 F3 單機構主張（嚴門降級）；本頁 L1 draft、publishable false。顧問分歧、未核實版號與舊說在附錄。版本與支援清單變動快，安裝前以官網與 `herdr --version` 為準（stale_after 2027-01-17）。

## herdr 是什麼

herdr 是專為 AI 寫碼 Agent 設計的終端多工器，概念像 tmux，但「懂 Agent」：單一 Rust 二進位、Apache-2.0 授權，官方 repo 為 herdrdev/herdr[F3：單一機構官方 repo 與官網，嚴門降級]。它擁有的是終端與狀態，不是模型——本身沒有模型、不送 token，每個 Agent 仍跑在自己原本的 CLI 裡、真的終端窗格中。

它比一般多工器多三樣東西[F3：單一機構，嚴門降級]：

1. 狀態側邊欄：每個窗格標 working／blocked／done／idle，看得出誰卡住等許可。
2. 持久化：背景 server 持有終端，關掉用戶端或斷 SSH，Agent 繼續跑；重新 attach 回來。
3. CLI 與 socket API：一個 lead Agent 可開窗格、發提示給其他 Agent、等它做完（派工機制見 [[notes/ai-cli/herdr-roles-dispatch|herdr 角色與自動派工]]）。

組織層級是 workspaces（專案）→ tabs（任務）→ panes（終端）[F3：單一機構，嚴門降級]。支援的 Agent CLI 清單以官方 supported-agents 文件為準，變動頻繁，本頁不抄錄數量（舊版「22 種」屬快照數字，見附錄）。

## TUI 與桌面版：兩條分軌（重點）

| 面向 | TUI（終端版） | Desktop App（桌面版） |
|---|---|---|
| 執行位置 | 終端內，有自己的背景 server | 原生視窗，跑在 herdr-core 上 |
| 版號（查證時點） | v0.9.5（2026-10-14 發布，2026-12-15 第三方再查證仍為最新穩定版，另有 2026-12-05 preview） | v0.1.x 早期（舊查證 v0.1.16／v0.1.18＋herdr-core v0.1.21／v0.1.22，2026-12-17 未再核實，FU） |
| Session 恢復 | 重開機後可恢復 Agent session | 舊查證稱不行，重開是新 shell（FU，未再核實） |
| 適合 | 習慣終端、走 SSH | 原生視窗、自訂版面、手機控制 |

關鍵事實：**兩軌不共用 Agent**——TUI 開的 Agent 不出現在桌面版，反之亦然[F3：claim 對帳僅引官方文件，單一機構嚴門降級]。常見誤解是「TUI 與桌面版都跑在 herdr-core 上」，正確是只有桌面版用 herdr-core，TUI 有自己的 server[F3：單一機構，嚴門降級]。

選軌建議（編譯判斷）：先裝 TUI。理由是版號成熟度（0.9.x 對 0.1.x）、session 恢復、與既有終端工作流相合；桌面版的原生視窗與手機控制是加分項，不是取代品。不要兩個都裝又以為會同步。安裝方式以官網為準（官方 install script、Homebrew、Windows PowerShell 指令皆在官網，本頁不抄指令以免過時）。

## 與模型供給層的關係

herdr 是編排層，與 FCC、magpie、ECPA、CC-SWITCH 等模型供給／代理層不在同一層，不搶埠號、不改 CLI 設定檔：在窗格裡打 `fcc-claude`，模型來源仍由 FCC 決定[F3：架構推論＋單一機構官方文件，嚴門降級]。真正的衝突風險在別處：

- 不要再套一層 tmux：herdr 本身是多工器，預設前綴同為 ctrl+b，疊用會打架，選一個。
- 必須用 worktree 分開：herdr 不會自動防止兩個 Agent 改同一個檔案，每個 Agent 一個分支／worktree。
- 並行燒額度更快：三個 Agent 同時跑，免費額度約三倍速度消耗，備援輪替更重要。
- 跳過許可模式只用在信任的 repo，最好在 worktree 或沙箱內。

## 角色配置與 Aider 說法（與派工頁統一）

典型三窗格：lead（規劃協調）、coder（寫碼）、reviewer（看 diff）。**reviewer 不要用 fcc-aider**：Aider 不在 herdr 官方支援表與 kind 清單內，`agent start --kind` 無法啟動它，狀態偵測與 `agent prompt --wait` 不可靠，只能當一般終端操作[F3：單一機構官方支援表，嚴門降級，詳見派工頁]。舊版多 Agent 頁曾推薦 fcc-aider 當 reviewer，與派工頁矛盾，本次統一為派工頁說法，舊說記錄在附錄。Aider 本身是 git 感知的終端 pair-programming 工具（編輯直接 commit），適合單獨做小 diff，不適合當 herdr 自動派工的 reviewer。

## 出處與回訪

- 官方 repo：https://github.com/herdrdev/herdr
- 官網與文件：https://herdr.dev/
- 支援清單：https://herdr.dev/docs/tui/configuration/supported-agents
- 第三方版號再查證：https://andrew.ooo/posts/herdr-agent-multiplexer-terminal-review/ （2026-12-15 查證 v0.9.5 仍為最新穩定版）

## 附錄：查證紀錄、矛盾與未裁決

### claim 對帳（主文關鍵主張）

| claim | 來源編號 | 事實等級 |
|---|---|---|
| herdr 為 AI Agent 終端多工器、單一 Rust 二進位、Apache-2.0 | S1（S2、S3 同機構，independent: false） | F3（單一機構，嚴門降級） |
| 狀態側邊欄、持久化、CLI／socket API、workspaces→tabs→panes | S1–S3 官方文件 | F3（單一機構，嚴門降級） |
| TUI 與桌面版兩軌不共用 Agent、僅桌面版用 herdr-core | S2、S3 官方文件 | F3（單一機構，嚴門降級） |
| TUI v0.9.5 為查證時點最新穩定版 | S4 第三方再查證（2026-12-15） | F3（單一機構，嚴門降級；快變，引用標日期） |
| Aider 不在支援表、reviewer 不用 fcc-aider | S3 官方支援表 | F3（單一機構，嚴門降級） |
| 桌面版版號與 session 恢復 | 舊查證，未再核實 | FU |

### 查證紀錄

- 2026-12-08：查官方資料，五家 AI 顧問交叉檢查；提問前提（兩軌共用 herdr-core）被顧問糾正後回官方文件確認。顧問意見只作線索，結論以官方文件為準——「四家建議先裝 TUI」是意見分布，不是證據，本頁選軌理由改以版號成熟度與功能差異立論。
- 2026-12-17：搜尋再查證 TUI 版號，第三方 2026-12-15 再查證稱 v0.9.5 仍為最新穩定版、preview-2026-12-05 另行發布；桌面版版號未找到同等新查證，標 FU。

### 矛盾與舊說

- F4 舊說更正：舊版推薦 fcc-aider 當 reviewer——與官方支援表不符，已統一改為不用，理由見主文。
- F3 快照數字：「超過 5 萬 stars」「支援 22 種 Agent」為 2026-12-08 快照，變動快且非關鍵主張，移出主文；需要時查官方 repo 與支援清單現況。
- 顧問錯誤紀錄：曾有顧問稱桌面版 v1.3.0、TUI v1.0.1、herdr-core 在其他組織下，皆與官方不符——AI 回答的版號與歸屬必須回官方核對。

### 未裁決清單（FU）

- FU：桌面版與 herdr-core 目前版號、session 恢復能力，2026-12-17 未核實；舊數字（v0.1.18／v0.1.22）不可當現況引用。
- FU：TUI 對各 FCC 殼（fcc-*）的實際辨識效果未實測，裝好後需逐一跑一次確認狀態顯示。
- FU：設定檔路徑各家說法不一，以安裝時官方文件為準。

## 相關筆記

- [[notes/ai-cli/herdr-roles-dispatch|herdr 角色與自動派工]]
- [[notes/ai-cli/fcc-team-integration|FCC 免費 AI-CLI 團隊整合]]
- [[notes/cross-machine/tailscale-herdr-muse-chatgpt-antigravity|Tailscale 跨機整合]]
- [[notes/ai-tools/mcp-skill-tools-summary]]
