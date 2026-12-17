---
title: FCC 免費 AI-CLI 團隊整合 — 紙上評估與安全警告（draft）
type: synthesis
aliases: []
categories: [ai-cli, fcc]
sources:
  - url: https://github.com/Alishahryar1/free-claude-code
    title: free-claude-code（FCC）官方 repo
    type: article
    accessed: 2026-12-17
    independent: true
  - url: https://pypi.org/project/free-claude-code/
    title: free-claude-code PyPI 套件頁
    type: article
    accessed: 2026-12-17
    independent: false
  - url: https://github.com/farion1231/cc-switch
    title: CC-SWITCH 官方 repo
    type: article
    accessed: 2026-12-17
    independent: true
  - url: https://github.com/yetone/magpie
    title: magpie 官方 repo
    type: article
    accessed: 2026-12-17
    independent: true
  - url: https://github.com/router-for-me/EasyCLIProxyAPI
    title: EasyCLIProxyAPI 官方 repo
    type: article
    accessed: 2026-12-17
    independent: true
status: draft
stale_after: 2027-01-17
lang: zh-TW
quality:
  level: L1
  fact_level: F3
  publishable: false
created: 2026-12-08
updated: 2026-12-17
reviewed:
  by: 阿文（2026-12-17 依 v2.8.0 品質標準編譯查核）；人工簽核待使用者
  at: 2026-12-17
---

# FCC 免費 AI-CLI 團隊整合 — 紙上評估與安全警告（draft）

> ⚠️ 待簽核：本篇未經維護者人工簽核，`quality.level: L1`、`publishable: false`、`status: draft`；簽核前不作定版或公開宣稱，內容以查證日期與附錄等級為準。

> **狀態說明**：本頁維持 `draft`。理由有二：一、本頁整合架構屬紙上評估——四套工具的定位與埠號查過官方文件，但推薦架構（FCC 唯一入口＋上游池＋CC-SWITCH 備援）未經完整實裝驗證，不得當已驗證的部署指南；二、FCC 安全設定（見下節）完成並複核前，不應照「常駐」建議部署。四套工具各自定位為單一發布者來源，主文標 F3（單機構，嚴門降級）；行銷數字與顧問分歧在附錄標 F3／FU。本頁 L1 draft、publishable false。

## ⚠️ 安全警告（先讀，2026-12-09 原始碼核對）

2026-12-09 經原始碼核對，當時版本 FCC 預設值有暴露風險：預設 `HOST=0.0.0.0`（監聽所有網路介面）、預設驗證關閉（Require API Authentication 未開啟）、預設 token 為公開值。三者疊加時，服務經區網／VPN 網段可被無認證讀取（例如模型清單端點）。不要把「用戶端連 127.0.0.1」誤讀為「伺服器只聽本機」——連線位址與監聽範圍是兩回事[F1：原始碼核對紀錄]。

啟用／常駐前必須完成：

1. 在管理介面把 Server Host 改成 `127.0.0.1`，只聽本機迴路。
2. 開啟 Require API Authentication。
3. 把預設 token 換成自訂強隨機值（不要沿用公開預設，不要把新 token 寫進公開筆記或 repo）。
4. 重啟 `fcc-server`，從另一台同網段裝置驗證：未帶憑證應被拒，本機用戶端應正常。
5. 每次升級後複查三項，預設值可能被新版重置。

2026-12-17 搜尋上游 README 顯示，新版文件宣稱預設已改為 `HOST=127.0.0.1`、萬用監聽需驗證且拒絕預設 token[F3：搜尋摘要，未開原文逐字核對、未確認本機安裝版本]。在確認實際安裝版本與設定前，警告不撤銷——見附錄未裁決。

## 背景：四套工具在搶同一件事

FCC（free-claude-code）、CC-SWITCH、magpie、EasyCLIProxyAPI（ECPA）功能高度重疊：都在決定「Claude Code 等 CLI 殼要連哪個模型、走哪個帳號」。四套全開會互相覆寫設定（例如同時指向同一份 `~/.claude/settings.json`）。編譯結論是三層式、一次只開一個閘道——這是評估建議，非實裝結論。

## 四套定位對照（原創轉換表）

| 工具 | 層級 | 做什麼 | 本地埠號（官方文件，2026-12-08 核對） | 證據 |
|---|---|---|---|---|
| FCC | 模型供給＋統一入口 | 把多家供應商模型路由給多種 CLI 殼（Claude Code、Codex、Aider 等） | 8082（OpenAI 相容端點 `/v1`） | F3（單一發布者，嚴門降級）官方 repo＋PyPI |
| magpie | 多帳號模型閘道 | 本地閘道服務全部 Agent，額度用完自動切帳號／模型，路由群組與用量追蹤 | 3425 | F3（單一發布者，嚴門降級）官方 repo／官網 |
| EasyCLIProxyAPI | 多帳號聚合＋OAuth 集中授權 | 多家帳號瀏覽器授權聚合，一鍵設定多種寫碼工具 | 8317（以本機首頁顯示為準） | F3（單一發布者，嚴門降級）官方 repo |
| CC-SWITCH | 設定切換器 | 管理各 CLI 的供應商設定；直接模式只改設定檔不跑代理，路由模式才跑本地閘道 | 路由模式 15721；直接模式無埠 | F3（單一發布者，嚴門降級）官方 repo |

埠號查證教訓：2026-12-08 五家 AI 顧問交叉檢查時，magpie 與 CC-SWITCH 埠號多數答錯（8787、11434 等），少數答對——投票投不出真相，埠號以官方 README 為準[F1：查證紀錄]。11434 是 Ollama 預設埠，與 CC-SWITCH 無關。

## 推薦架構（紙上評估，未實裝）

- 主力：FCC 當唯一入口，`fcc-server` 常駐——前提是安全警告五步完成並驗證；未完成前不要常駐、不要對區網暴露。
- 備援上游池：magpie 或 ECPA 擇一，不要兩個都開。免費額度由各供應商控制、隨時會變，不要把全部工作押在單一免費供應商。
- 手動開關：CC-SWITCH 留直接模式（只改設定檔），需要切付費或特殊供應商時一鍵切換；不要開路由模式與 FCC 打架。
- 啟動順序：一次只開一個閘道，逐套確認能跑再決定日常主力。

CLI 分工（評估建議）：主力殼做規劃與重構，快速殼做小改與測試，git 感知殼（如 Aider）做小 diff 精準修改，輕量殼做補全與文件。原則是小事用小模型、大事用大模型；同一專案只開一個主要 agent，平行時分開模型池避免打爆同一免費帳號。注意：Aider 在 herdr 編排下的限制見 [[notes/ai-cli/herdr-roles-dispatch|herdr 角色與自動派工]]，兩頁說法已統一（Aider 不在 herdr 支援表，reviewer 角色不用 fcc-aider）。

## 出處與回訪

- FCC：https://github.com/Alishahryar1/free-claude-code ；PyPI：https://pypi.org/project/free-claude-code/
- CC-SWITCH：https://github.com/farion1231/cc-switch
- magpie：https://github.com/yetone/magpie
- EasyCLIProxyAPI：https://github.com/router-for-me/EasyCLIProxyAPI

## 附錄：查證紀錄、矛盾與未裁決

### claim 對帳（主文關鍵主張）

| claim | 來源編號 | 事實等級 |
|---|---|---|
| FCC 當時版本預設 HOST=0.0.0.0、驗證關閉、預設 token 公開（2026-12-09 原始碼核對） | S1（S2 為同一專案 PyPI 頁，independent: false） | F3（單源＋版本時點，現況未複核） |
| 四套工具定位與埠號 8082／3425／8317／15721 | S1、S3、S4、S5 各官方 repo | F2 |
| 推薦三層架構（FCC 唯一入口＋上游池＋CC-SWITCH 直接模式） | 編譯評估，無實裝紀錄 | F3（紙上評估） |
| 供應商數／免費 token 等行銷數字 | S1 README 自述 | F3（廠商自述，不入主文作事實） |

目的：行銷宣稱、顧問分歧與未實裝事項放這裡，不冒充主文事實。

### 行銷數字（F3，廠商自述）

- 「61 個供應商、每月 13 億以上免費 token、12 種殼」是 FCC README 自述（2026-12-17 搜尋摘要顯示 61 供應商／1.3B+／12 殼；其他 fork 摘要顯示 50–56 供應商／10–11 殼，數字隨版本與 fork 浮動）。免費額度由各供應商控制，README 自己也註明可能變動。此類數字只證明「廠商這樣宣稱」，不證明使用者實際拿得到，降 F3，不入主文作事實。
- ECPA「16 種以上工具」、magpie 功能清單同屬廠商自述，未逐項實測，F3。

### 查證紀錄

- 2026-12-08：查四套官方 README／PyPI，五家 AI 顧問交叉檢查後回原始來源核對埠號；顧問分歧（埠號、是否代理、fork 歸屬、供應商數）已逐項裁決，埠號結論入主文。
- 2026-12-09：原始碼核對 FCC 安全預設值（HOST、驗證、token），警告入主文。
- 2026-12-17：搜尋上游現況，發現新版文件宣稱安全預設已改善，未開原文、未核本機版本，列 FU。

### 未裁決清單（FU）

- FU：本機實際安裝的 FCC 版本與三項安全設定現況未複核；上游「預設改 127.0.0.1」宣稱未開原文核對。複核完成前維持 draft 與警告。
- FU：推薦三層架構未完整實裝（failover、額度輪替、快取行為皆紙上推論），實裝後才可升 active。
- FU：各供應商免費額度實際可用量未量測，行銷數字不可作容量規劃依據。

- 平台口徑（2026-12-17 裁決）：github.com 為平台網域、不算機構；independent 依發布者判定——S1 Alishahryar1、S3 farion1231、S4 yetone、S5 router-for-me 為不同發布者，可各自 independent: true；同一發布者多 repo 不獨立。

## 相關筆記

- [[notes/ai-cli/herdr-multi-agent|herdr 多 Agent 編排]]
- [[notes/ai-cli/herdr-roles-dispatch|herdr 角色與自動派工]]
- [[notes/cross-machine/tailscale-herdr-muse-chatgpt-antigravity|Tailscale 跨機整合]]
- [[notes/ai-tools/mcp-skill-tools-summary]]
