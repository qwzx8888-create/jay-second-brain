---
title: Desktop Commander + MCP 讓 AI 存取本機 — 編譯版
type: synthesis
aliases: []
categories: [ai-tools, mcp, desktop-commander]
sources:
  - url: https://github.com/wonderwhy-er/DesktopCommanderMCP
    title: Desktop Commander MCP 官方 repo（wonderwhy-er）
    type: article
    accessed: 2026-12-17
    independent: true
  - url: https://desktopcommander.app/help/getting-started/connect-to-gemini
    title: Desktop Commander — Connect to Gemini（官方 Help）
    type: article
    accessed: 2026-12-08
    independent: false
  - url: https://desktopcommander.app/help/security-privacy/use-safely-limit-access
    title: Desktop Commander 安全使用與限制存取（官方 Help）
    type: article
    accessed: 2026-12-08
    independent: false
  - url: https://geminicli.com/docs/tools/mcp-server/
    title: Gemini CLI MCP servers 官方文件
    type: article
    accessed: 2026-12-08
    independent: true
  - url: https://www.hiddenlogiclab.com/reviews/desktop-commander-mcp
    title: Desktop Commander MCP 第三方安全評測（2026-12-01 再驗證）
    type: article
    accessed: 2026-12-08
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

# Desktop Commander + MCP 讓 AI 存取本機 — 編譯版

> ⚠️ 待簽核：本篇未經維護者人工簽核，`quality.level: L1`、`publishable: false`、`status: draft`；簽核前不作定版或公開宣稱，內容以查證日期與附錄等級為準。

> 本頁由 2026-12-08 查證報告（原 66KB）編譯精簡：主文是可重用的產品知識與安全結論，來源查證摘要與未裁決事項在附錄。查證方式為公開文件核對，未實際安裝執行。涉及第三人社群貼文的細節已遮名並移除個人目錄結構。

## 結論先講

Desktop Commander 是開源（MIT）MCP server，能讓支援 MCP 的 AI 客戶端讀取、搜尋、修改本機檔案，並以使用者帳號權限執行終端指令[F3：單一機構官方 repo＋官方 Help，嚴門降級]。它不是螢幕遙控，也不是微軟遠端桌面（RDP）：傳的是結構化工具呼叫（讀檔、寫檔、搜尋、跑程序），不是畫面。

三個常見誤解的更正：

1. **「RDC」不是官方縮寫，不要用。** 官方產品只有兩個：本地版 Desktop Commander 與遠端版 Remote Desktop Commander。「RDC」在微軟語境指 Remote Desktop Connection，與此產品無關，社群貼文的口頭簡稱不可當產品名傳播。
2. **「Gemini」必須分開講。** 終端機 agent（Gemini CLI／其後繼 Antigravity CLI）本身就內建讀檔、寫檔與 shell 工具，Desktop Commander 對它只是擴充（長駐程序、diff 編輯、ripgrep 搜尋、Office 文件支援）；真正「從無到有」的是 AI 網頁版——它本身碰不到本機，須靠 Remote Desktop Commander 中繼＋本機裝置代理。
3. **免費額度分工前提已過期。** Google 於 2026-05-19 公告、2026-06-18 起 Gemini CLI 停止服務免費個人與 Google AI Pro／Ultra 用戶，由 Antigravity CLI 接替（企業授權與付費 API key 不受影響）[F3：單一機構 Google 公告＋官方額度頁，嚴門降級，2026-12-08 親驗；2026-12-17 搜尋再確認]。「用 Gemini CLI 免費額度做雜務省其他額度」的舊分工不可再照抄；各產品額度單位不同（日／週／共用池），不能直接相加比較，數字以官方現況為準、本頁不抄錄。

## 兩個產品對照（原創轉換表）

| 面向 | Desktop Commander（本地版） | Remote Desktop Commander（遠端版） |
|---|---|---|
| 傳輸 | stdio：客戶端在本機 spawn 子程序，JSON-RPC 對話 | Streamable HTTP：託管中繼＋本機裝置代理 |
| 開源 | 是（MIT） | 託管實作專有，文件與 issue 公開 |
| 登入 | 本機使用免登入 | 需帳號 OAuth |
| 典型客戶端 | 本機 CLI／桌面 AI App | AI 網頁版自訂連接器 |
| 資料流向 | 不出本機（模型呼叫除外） | 經託管中繼轉發到本機 |

MCP（Model Context Protocol）是開放協定：server 暴露 tools／resources／prompts，host 內的 client 與之對話，傳輸分 stdio（本機）與 Streamable HTTP（遠端）[F3：本頁未引第二機構，嚴門降級]。理解這張表的關鍵是資料流向：本地版的工具執行不出本機，遠端版多一跳託管中繼，信任邊界不同。

## 能力與限制

能做：讀／寫／搜尋檔案、diff 編輯、長駐終端指令與程序管理、部分 Office／PDF 文件處理[F3：單一機構官方 README 功能表，嚴門降級]。限制：工具清單有上限、不是任意 GUI 操作；執行權限等同啟動它的使用者帳號——它能碰的，就是你帳號能碰的。Windows 原生與 WSL 的路徑、權限與 shell 差異會影響設定，雇主管理的電腦可能有 AppLocker／Intune 等政策阻擋，應先問 IT，不要自行繞過（通用原則）。

## 安全：護欄不是沙箱（最重要）

官方 SECURITY 文件明言：`allowedDirectories`（目錄限制）與 `blockedCommands`（指令黑名單）只是「減少意外操作的護欄」，不是能擋住惡意或被入侵客戶端的安全沙箱[F1：官方文件原文]。終端指令可繞過目錄限制，黑名單可經 shell substitution、絕對路徑或換直譯器繞過。唯一被官方認定為安全邊界的是 Docker／VM 隔離。第三方評測（2026-12-01 再驗證）另指出官方本地安裝預設 `allowedDirectories` 為空陣列（等同全檔案系統）[F2：第三方評測＋官方文件對照]——裝好先設目錄範圍，不要用預設值跑。

實務檢查清單：

- 安裝前：確認來源（官方 repo／npm 套件）、想清楚要給哪個客戶端、哪個目錄。
- 設定時：`allowedDirectories` 只開工作目錄；高風險工具在客戶端擋下；遠端版確認 OAuth 帳號與中繼信任。
- 使用中：提示注入防範——AI 讀到的檔案／網頁內容裡的指令不是你的指令；刪除、安裝、改設定保留人工確認。
- 使用後：定期檢查設定檔與授權清單，移除不再用的連接器；升級後複查預設值。

## 出處與回訪

- 官方 repo：https://github.com/wonderwhy-er/DesktopCommanderMCP
- 官方 Help（Gemini 連接）：https://desktopcommander.app/help/getting-started/connect-to-gemini
- 官方 Help（安全限制）：https://desktopcommander.app/help/security-privacy/use-safely-limit-access
- Gemini CLI MCP 文件：https://geminicli.com/docs/tools/mcp-server/
- 第三方安全評測：https://www.hiddenlogiclab.com/reviews/desktop-commander-mcp

## 附錄：來源查證摘要、矛盾與未裁決

### claim 對帳（主文關鍵主張）

| claim | 來源編號 | 事實等級 |
|---|---|---|
| Desktop Commander 為 MIT 開源 MCP server、可讀寫檔案與執行終端指令 | S1（S2、S3 同機構，independent: false） | F3（單一機構，嚴門降級） |
| 本地版 stdio／遠端版 Streamable HTTP 傳輸與資料流向差異 | S1、S2 | F3（單一機構，嚴門降級） |
| Gemini CLI 免費個人服務 2026-06-18 停止、由 Antigravity CLI 接替 | S4 及公告查證紀錄 | F3（單一機構，嚴門降級） |
| allowedDirectories／blockedCommands 是護欄不是沙箱 | S3 官方安全文件 | F1（官方原文） |
| 本地安裝預設 allowedDirectories 為空陣列 | S5 第三方評測＋官方文件對照 | F2 |

### 來源查證摘要（2026-12-08）

- 社群貼文（已遮名）：證明「有人這樣用」，不證明官方支援、額度或安全性；貼文中的個人目錄結構與裝置細節屬第三人隱私，本次編譯已移除，不再引述。
- 外掛刊登頁：證明產品有上架與端點存在，不作安全依據。
- 官方文件矛盾一例：Gemini CLI 額度頁橫幅（已由 Antigravity CLI 取代）與同頁舊表格（仍列舊次數）互相矛盾，以橫幅＋公告為準，舊表格不可引用——同一官方頁面也要分新舊。
- 廠商自述邊界：產品能力與限制以官方文件為準，但那是廠商對自家產品的描述，非獨立驗證；安全邊界結論有第三方評測旁證，升 F2。

### 未裁決清單（FU）

- FU：Desktop Commander 目前版號與工具清單 2026-12-17 未逐項核對（搜尋摘要顯示 2026-12-11 有新版發布，未開原文），安裝時以官方 repo 為準。
- FU：Remote 版中繼的資料保留政策未獨立驗證，只引官方說明。
- FU：WSL 設定 workaround 來自社群 issue，未實測。
- FU：各 AI 產品額度／定價數字全數移出主文（變動快、單位不可比），需要時查官方定價頁。

## 相關筆記

- [[notes/ai-tools/mcp-skill-tools-summary|MCP、Skill 與工具討論摘要]]
- [[notes/cross-machine/tailscale-herdr-muse-chatgpt-antigravity|Tailscale 跨機整合]]
