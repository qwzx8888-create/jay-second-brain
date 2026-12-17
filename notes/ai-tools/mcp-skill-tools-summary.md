---
title: MCP、Skill 與工具討論摘要 — 方法萃取（2026-12-12 快照，draft）
type: synthesis
aliases: []
categories: [ai-tools, mcp, skills]
sources:
  - url: https://github.com/wonderwhy-er/DesktopCommanderMCP
    title: Desktop Commander MCP 官方 repo
    type: article
    accessed: 2026-12-17
    independent: true
  - url: https://github.com/AllanYiin/skills/tree/main/skills/
    title: AllanYiin/skills（SkillOps 三技能原始 repo）
    type: article
    accessed: 2026-12-11
    independent: true
  - url: https://github.com/herdrdev/herdr
    title: herdr 官方 repo
    type: article
    accessed: 2026-12-17
    independent: true
  - url: https://github.com/Alishahryar1/free-claude-code
    title: free-claude-code 官方 repo
    type: article
    accessed: 2026-12-17
    independent: true
  - url: https://www.microsoft.com/en-us/research/blog/skillopt-agent-skills-as-trainable-parameters/
    title: SkillOpt — Microsoft Research 官方部落格（skill 優化方法依據）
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
created: 2026-12-12
updated: 2026-12-17
reviewed:
  by: 阿文（2026-12-17 依 v2.8.0 品質標準編譯查核）；人工簽核待使用者
  at: 2026-12-17
---

# MCP、Skill 與工具討論摘要 — 方法萃取（2026-12-12 快照，draft）

> ⚠️ 待簽核：本篇未經維護者人工簽核，`quality.level: L1`、`publishable: false`、`status: draft`；簽核前不作定版或公開宣稱，內容以查證日期與附錄等級為準。

> **狀態說明（維持 draft）**：本頁是 2026-12-10 至 2026-12-12 討論與實測的方法萃取快照，不是工具現況清單。原頁曾列個人環境盤點（已連服務、裝置與遠端控制細節），組合起來構成私人環境地圖，2026-12-17 止血已全數移除，本版只保留通用方法。維持 draft 的理由：內容是時間點快照、工具現況變動快，且逐項主張的原始實測紀錄在私人區、公開版無法逐條對帳——方法可重用，現況結論不可引用。工具現況以各官方文件與當下實測為準。

## 背景

MCP（Model Context Protocol）讓 AI 客戶端以標準方式連接外部工具與資料：server 暴露 tools／resources／prompts，host 內的 client 與之對話，傳輸分本機 stdio 與遠端 Streamable HTTP[F2]。Skill 則是把可重複工作流程寫成觸發式文件（SKILL.md），讓 agent 在正確時機穩定執行。兩者一管「能連什麼」、一管「何時怎麼做」，本頁萃取的是同時經營兩者的方法。

## 萃取知識（方法層，可重用）

### Skill 經營

- 方法只做成筆記不夠：沒有可觸發的 skill，agent 不會穩定在正確時機執行，等於白做。`description` 就是觸發器：一句話講結果與何時用，含使用者語言的觸發詞，尾加 Do-not-use 排除。
- 第三方 skill 不要整包搬：輕量改寫成目標格式，本地腳本、專屬寫法、API key 方法不搬，工具對應到目標環境的真實能力。
- 上架前兩道門檻：promise 稽核查承諾有沒有兌現，security 稽核掃機密、外洩、遠端執行、隱藏字元。靜態掃描乾淨不代表絕對安全，執行行為要另外觀察。
- skill 生命週期分工（見 [[notes/ai-tools/skillops-suite-comparison|SkillOps 三技能對照表]]）：creator 建立、evolution 從失敗學、optimizer 有評分資料才決定採納或回退；沒有配對 held-out 證據，不宣稱改進。

### 工具評估

- 已有官方連接器的平台優先用官方連接器；第三方擷取／搜尋工具的價值在官方到不了的地方（本機字幕、站內搜尋），評估時先問「官方路徑缺什麼」。
- 連接器限制不是藉口：某條路被權限擋下，就換一條真實的路；工具不行就換路，查不到就如實標示，不拿舊盤點數字冒充現況。
- 盤點方法：清點能力時區分「已連接／可連接未連接／地區受限」三態；個別帳號已連哪些服務屬私人環境資訊，不寫入公開頁——這正是本頁止血移除的內容類型。
- 本機環境先盤點再安裝：先確認既有 runtime 與執行原則限制，缺的用免管理員方式補；已裝工具不搬位（venv 搬位路徑會壞）；共用基礎（瀏覽器／語言 runtime 與快取）先檢查已裝的、不要重裝；位置與容量細節只記私人區。

### 遠端與擷取工具的授權原則

- 遠端控制類 MCP 連接器：接入前確認傳輸方式、授權範圍與工具清單，高風險工具在用戶端擋下不給呼叫；檔案、終端、程序、設定層級控制不是遠端桌面 GUI。
- 寫入、刪除、安裝、改設定要在授權範圍內，高風險操作先列計畫等確認；長指令等結果、不要重試同一領指令。
- 擷取類工具只用於公開頁面，不用於需登入頁面或大量爬取；固定流程自動化保留截圖與動作記錄作證據，不用於登入或付款流程。
- 驗證規則：AI 網頁回答要列來源連結，開原文確認後才寫入知識庫；投票不能決定真相。

## 快照紀錄（2026-12-12，僅供追溯）

以下為快照時點的完成事項類型，數字與清單已過時、不可作現況引用（F3）：雲端能力盤點方法建立、六個 repo 與五個 skill 的研究評估、一批雲端自訂 skill 輕量改寫上架並過兩道稽核門檻、遠端本機工具與擷取試驗的通用結論。未完事項的通用型態：未決定的工具試點不自行安裝或登入；付費與帳號問題先決定再試；未授權連接器需帳號持有者授權、可能耗點數者先確認成本；新 skill 實戰驗證未完前不宣稱效果。

## 出處與回訪

本頁方法主張的公開依據（逐項實測紀錄在私人區，公開版以相關條目對帳）：

- Desktop Commander 官方 repo：https://github.com/wonderwhy-er/DesktopCommanderMCP （遠端／本地 MCP 授權原則，詳見 [[notes/ai-tools/desktop-commander-mcp-gemini|Desktop Commander + MCP]]）
- SkillOps 原始 repo：https://github.com/AllanYiin/skills/tree/main/skills/ （skill 生命週期分工；2026-12-17 查核回 404，快照缺口與降級見 [[notes/ai-tools/skillops-suite-comparison|SkillOps 三技能對照表]]）
- herdr 官方 repo：https://github.com/herdrdev/herdr （編排層，詳見 [[notes/ai-cli/herdr-multi-agent|herdr 多 Agent 編排]]）
- FCC 官方 repo：https://github.com/Alishahryar1/free-claude-code （模型供給層，詳見 [[notes/ai-cli/fcc-team-integration|FCC 免費 AI-CLI 團隊整合]]）

## 附錄：查證紀錄、矛盾與未裁決

### claim 對帳（主文關鍵主張）

| claim | 來源編號 | 事實等級 |
|---|---|---|
| MCP server 暴露 tools／resources／prompts、stdio 與 Streamable HTTP 傳輸 | S1、S3、S4 官方 repo（詳見相關條目） | F2 |
| Skill description 即觸發器、上架前 promise／security 兩道稽核 | 本頁方法萃取（實測紀錄在私人區） | F3（公開版無法逐條對帳） |
| skill 生命週期 creator／evolution／optimizer 分工 | S2（2026-12-17 查核 404，快照缺口） | F3 |
| 工具評估、盤點三態、遠端授權原則 | 本頁方法萃取 | F3 |
| 2026-12-12 快照完成事項類型 | 快照紀錄 | F3（過時，不作現況） |

### 查證與止血紀錄

- 2026-12-12：原頁建立，sources 為空、宣稱「都經過實測或開原文核對」超出公開證據可對帳範圍。
- 2026-12-17：P0 止血移除個人環境盤點（已連服務清單、私人電腦環境、遠端控制能力細節），status 改 draft；本次編譯補 sources 物件格式、明標快照日期與 draft 理由，方法層與快照層分開。
- 組合暴露教訓：單一細節無害，清單組合起來就是環境地圖；公開頁只寫方法，不寫「我連了什麼、我有什麼裝置」。

### 未裁決清單（FU）

- FU：快照中各工具的現況（版本、支援平台、額度）未逐項再查證，引用前查官方現況。
- FU：本頁升 active 的條件未定：需逐項主張補公開可對帳來源，或改寫為純方法頁並移除快照層；待人工簽核時決定。

- 平台口徑（2026-12-17 裁決）：github.com 為平台網域、不算機構；independent 依發布者判定——S1 wonderwhy-er、S2 AllanYiin、S3 herdrdev、S4 Alishahryar1 為不同發布者，可各自 independent: true；同一發布者多 repo 不獨立。

## 相關筆記

- [[notes/ai-tools/skillops-suite-comparison|SkillOps 三技能對照表]]
- [[notes/ai-tools/desktop-commander-mcp-gemini|Desktop Commander + MCP]]
- [[notes/second-brain/how-to-build-second-brain|如何建立個人第二大腦]]
- [[notes/ai-tools/gradient-descent-to-mingpt]]
- [[notes/ai-tools/programming-as-foreign-language]]
