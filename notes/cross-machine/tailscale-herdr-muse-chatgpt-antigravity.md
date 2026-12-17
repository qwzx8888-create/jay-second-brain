---
title: Tailscale + herdr 跨裝置 AI 協作 — 編譯版（通用情境）
type: synthesis
aliases: []
categories: [cross-machine, tailscale, herdr]
sources:
  - url: https://tailscale.com/pricing
    title: Tailscale 官方定價頁
    type: article
    accessed: 2026-12-13
    independent: true
  - url: https://herdr.dev/blog/connecting-the-machines/
    title: herdr Connecting the machines（官方部落格）
    type: article
    accessed: 2026-12-13
    independent: true
  - url: https://herdr.dev/tui/docs/preview/concepts/
    title: herdr Concepts 官方文件（狀態定義）
    type: article
    accessed: 2026-12-13
    independent: false
  - url: https://github.com/herdrdev/herdr
    title: herdr 官方 repo
    type: article
    accessed: 2026-12-17
    independent: false
  - url: https://www.bitdoze.com/tailscale-setup-guide/
    title: Tailscale Setup Guide（第三方教學）
    type: article
    accessed: 2026-12-13
    independent: true
status: draft
stale_after: 2027-01-17
lang: zh-TW
quality:
  level: L1
  fact_level: F3
  publishable: false
created: 2026-12-13
updated: 2026-12-17
reviewed:
  by: 阿文（2026-12-17 依 v2.8.0 品質標準編譯查核）；人工簽核待使用者
  at: 2026-12-17
---

# Tailscale + herdr 跨裝置 AI 協作 — 編譯版（通用情境）

> ⚠️ 待簽核：本篇未經維護者人工簽核，`quality.level: L1`、`publishable: false`、`status: draft`；簽核前不作定版或公開宣稱，內容以查證日期與附錄等級為準。

> 本頁由 2026-12-13 的查證報告（原 66KB）編譯精簡：主文是可重用的架構知識，逐主張證據摘要與未裁決事項在附錄。本頁用通用情境描述（私人電腦、手機、可選的第二台主機），不記錄任何特定使用者的裝置組合。產品能力變動快，stale_after 2027-01-17。

## 背景：想解決什麼

典型需求：人在外面，用手機或另一台電腦，看得到、指揮得了家裡電腦上跑著的 AI 寫碼 Agent（Claude Code、Codex 等），Agent 斷線不死、做完有通知。網路上流傳的整合方案常把 Tailscale（組網）、herdr（終端編排）、各種 AI 桌面 App 與 MCP 串成一張大圖，其中約半數細節錯誤或過度承諾——本頁把查證後成立的部分編譯成最小可行架構，不成立的降附錄。

## 三層架構（編譯結論）

| 層 | 工具 | 負責 | 不負責 |
|---|---|---|---|
| 網路層 | Tailscale（WireGuard mesh VPN） | 裝置互連、MagicDNS 名稱解析、存取控制（ACL） | 執行任何 Agent |
| 編排層 | herdr TUI（跑在 Agent 所在主機） | 終端持久化、Agent 狀態（working／blocked／done／idle／unknown 共 5 種）、CLI 派工 | 模型供給、跨機自動同步 Agent |
| 執行層 | 各 CLI Agent（Claude Code、Codex 等） | 實際寫碼與推理 | 互相協調（靠 lead 提示詞，見派工頁） |

關鍵事實：

- Tailscale 把裝置組成私有 tailnet，每台有穩定位址與 MagicDNS 名稱，可用名稱互連[F2：官方定價／文件與第三方教學一致]。Tailscale SSH 以 tailnet 身分認證、由 ACL 決定誰能以哪個使用者登入，主要支援 Linux／macOS 主機端；Windows 主機端限制較多，實作前查官方文件現況[F3：第三方整理，官方原文未逐字核對，見附錄]。
- herdr 狀態是 5 種（working／blocked／done／idle／unknown），不是流傳說法的「22 種狀態」；22 是支援 Agent 種類的舊快照數字，兩者被混為一談[F3：單一機構官方 concepts 文件，嚴門降級]。
- herdr TUI 與桌面版（herdr-core）是兩條分軌、不共用 Agent（見 [[notes/ai-cli/herdr-multi-agent|herdr 多 Agent 編排]]）；跨機時每台主機各跑自己的 herdr，遠端 attach 是「連進去看那台的終端」，不是把 Agent 搬過來[F3：單一機構，嚴門降級]。
- 沒有內建角色與自動派工：lead 靠提示詞＋herdr CLI 指揮（見 [[notes/ai-cli/herdr-roles-dispatch|herdr 角色與自動派工]]）[F3：單一機構，嚴門降級]。

## 最小可行架構（私人電腦＋手機）

1. **網路**：私人電腦與手機都裝 Tailscale、登入同一 tailnet；ACL 只放行需要的裝置與埠，不要全開。
2. **編排**：私人電腦跑 herdr TUI，Agent 在窗格內跑、各自 worktree；斷開用戶端 Agent 不停。
3. **手機監控**：手機 SSH app 經 tailnet 連進私人電腦 attach herdr，看狀態、按許可；手機是「看與批」不是「寫」。
4. **通知**：先求收到再求自動——用現成推播（如 ntfy 類服務）通知「Agent blocked／done」，不要一開始就自架無認證 webhook 接收端。
5. **派發自動化**（可選、風險較高）：經 SSH／CLI 下指令派工；任何「POST 一個 URL 就跑 shell」的設計都必須有認證，內網位址不是認證。

進階（有第二台 Linux 主機／VPS 才考慮）：常駐節點跑長任務、通知與排程，私人電腦只做互動；MCP 遙控（經 SSH MCP server 讓桌面 AI App 操作遠端終端）放最後——把 shell 經 MCP／webhook 暴露的風險最高，提示注入可經由讀到的檔案／網頁內容觸發指令，授權範圍必須最小化。

## 安全原則（通用）

- **工作電腦不納入個人整合**：雇主管理的裝置有其政策與監控，個人 tailnet、遠端 shell、AI 工具都不應繞過；這是通用原則，不針對任何特定處境。
- shell 暴露面最小化：能 SSH 就不要開 HTTP 執行端點；必須開就加認證、限來源、記日誌。
- 憑證不進筆記與 repo；token 外洩等同 shell 外洩。
- 提示注入：Agent 讀外部內容（網頁、issue、檔案）時，內容裡的指令不是使用者的指令；高風險操作保留人工許可（blocked 狀態就是為此存在）。
- 24 小時常駐的代價：更新、耗電、被入侵面都要算進去，不是免費。

## 分階段實作順序

階段 0 決策（不裝東西，先確認需求與政策邊界）→ 階段 1 網路與遠端（tailnet＋SSH＋herdr attach）→ 階段 2 通知 → 階段 3 派發自動化（可選）→ 階段 4 MCP 遙控（可選、最後）→ 階段 5 擴充。每階段驗證成立再進下一階段；跳階段串大圖正是流傳方案出錯的主因。

## 出處與回訪

- Tailscale 官方：https://tailscale.com/pricing （方案與功能邊界）
- herdr 多機官方部落格：https://herdr.dev/blog/connecting-the-machines/
- herdr concepts（5 種狀態）：https://herdr.dev/tui/docs/preview/concepts/
- herdr repo：https://github.com/herdrdev/herdr

## 附錄：證據摘要、矛盾與未裁決

### claim 對帳（主文關鍵主張）

| claim | 來源編號 | 事實等級 |
|---|---|---|
| Tailscale 組成私有 tailnet、MagicDNS 名稱互連、ACL 存取控制 | S1 官方、S5 第三方教學 | F2 |
| Tailscale SSH 以 tailnet 身分認證、Windows 主機端限制較多 | S5 第三方整理 | F3（官方原文未逐字核對） |
| herdr 狀態 5 種、兩軌不共用 Agent、無內建角色與自動派工 | S2–S4 herdr 官方（S3、S4 independent: false） | F3（單一機構，嚴門降級） |
| 最小可行架構與分階段實作順序 | 編譯評估，未實裝驗證 | F3 |
| 「22 種狀態」說法 | 舊快照數字混淆 | F4（舊說更正） |

目的：原查證報告逐主張的裁決摘要放這裡；主文只留成立且可重用的部分。

### 逐主張裁決摘要（2026-12-13 查證）

| 流傳主張 | 裁決 | 等級 |
|---|---|---|
| Tailscale 打通多台、MagicDNS 名稱連線 | 成立 | F2 |
| `tailscale up --ssh` 免密碼登入 | 部分成立：Tailscale SSH 存在，但主機端平台與 ACL 條件常被省略 | F3 |
| herdr 跨機接管、即時監控 Agent | 部分成立：遠端 attach 成立，Agent 不跨機同步 | F3（單一機構，嚴門降級） |
| 「22 種狀態辨識」 | 不成立：狀態 5 種，22 是支援種類舊快照 | F4（舊說更正） |
| 桌面 AI App 經 MCP 遙控遠端 herdr 派工 | 技術上可組裝，但風險高、非官方整合路徑 | F3 |
| 某 AI 產品有官方「Bot」可裝在常駐節點當橋接 | 未證實：查到的同名專案為社群作品，非官方 | FU |
| 外部腳本經 webhook 觸發 AI 助理主動傳訊息 | 未證實官方路徑 | FU |
| 手機 POST 到自架端點派發任務 | 可行但無認證設計不可照抄 | F3 |

### 查證紀錄

- 原報告（2026-12-13）逐主張查官方文件與次級來源，frontmatter 曾塞 56 筆無 title／type 的來源；本次編譯只登記主文實際依據的 5 筆，其餘次級來源的裁決結論保留在上表，原始清單不整段搬入。
- 價格與額度數字（各 AI 產品方案）變動快且多屬次級整理，本次編譯全數移出主文；需要時查各官方定價頁現況。
- Gemini CLI 免費額度已於 2026-06-18 由 Antigravity CLI 取代（Google 官方公告），涉及 Gemini CLI 的舊分工建議同步失效，詳見 [[notes/ai-tools/desktop-commander-mcp-gemini|Desktop Commander + MCP]]。

### 未裁決清單（FU）

- FU：Tailscale SSH 在 Windows 主機端的現況未開官方原文核對。
- FU：各桌面 AI App 的 MCP 支援範圍（本機 stdio／遠端 HTTP）變動快，2026-12-13 後未再查證。
- FU：手機端 herdr 體驗（官方 mobile 只支援桌面版軌）未實測。
- FU：通知與派發自動化未實裝驗證，本頁順序屬評估建議。

## 相關筆記

- [[notes/ai-cli/herdr-multi-agent|herdr 多 Agent 編排]]
- [[notes/ai-cli/herdr-roles-dispatch|herdr 角色與自動派工]]
- [[notes/ai-tools/desktop-commander-mcp-gemini|Desktop Commander + MCP]]
- [[notes/ai-cli/fcc-team-integration]]
