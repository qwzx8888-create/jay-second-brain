---
title: Desktop Commander + MCP 讓 Gemini 存取本機：深入查證報告
type: synthesis
aliases: []
categories: [ai-tools, mcp, desktop-commander]
sources:
  - url: https://desktopcommander.app/help/getting-started/connect-to-gemini
    title: Desktop Commander — Connect to Gemini
    accessed: 2026-12-08
status: active
stale_after: 2027-03-12
lang: zh-TW
created: 2026-12-08
updated: 2026-12-12
---

# Desktop Commander + MCP 讓 Gemini 存取本機：深入查證報告

> 語言：台灣正體中文。查證時間：2026-12-08（使用者時區 CST）。本報告未實際安裝、未執行任何指令、未登入任何帳號；所有結論來自公開文件與索引抓取，並以「官方文件 / 廠商 GitHub / 次級整理 / 社群貼文」分級標示。關鍵事實皆附來源連結。

---

## 結論：主張是否屬實、關鍵更正

**核心主張「屬實，但有三個重大更正與一個前提錯誤」。**

屬實的部分：Desktop Commander 確實是一個 MCP server，能讓支援 MCP 的 AI 客戶端（包括 Gemini CLI 與 Gemini 網頁版）讀取、搜尋、修改本機檔案，並以使用者帳號權限執行終端機指令。這不是螢幕遙控，也不是微軟遠端桌面。它是結構化的工具呼叫（讀檔、寫檔、搜尋、跑程序），不是把畫面傳過來。

三個關鍵更正：

1. **「RDC」是錯誤／誤導的縮寫，不要再用。** 官方產品名只有兩個：(a) **Desktop Commander**（本地 MCP server，stdio）；(b) **Remote Desktop Commander**（託管中繼，Streamable HTTP，`https://mcp.desktopcommander.app/mcp`）。「RDC」在微軟語境通常指 Remote Desktop Connection / RDP 客戶端（`mstsc`），與此產品無關。Facebook 貼文提示詞寫「使用 RDC」只是該作者的口頭簡稱，不是官方名稱。
2. **「Gemini」必須分開講，否則會誤導。** Gemini CLI（終端機 agent）本身就已經內建讀檔、寫檔與 `run_shell_command`，不需要 Desktop Commander 也能碰本機；Desktop Commander 對它只是「擴充」（長駐程序、diff 編輯、ripgrep 搜尋、Excel/PDF/DOCX 等）。真正「從無到有」的是 **Gemini 網頁版（gemini.google.com）**：它本身沒有本機存取，必須靠 **Remote Desktop Commander** 自訂連接器 + 本機常駐裝置代理程式，才碰得到你的電腦。
3. **「Gemini CLI 免費 1,000 次／日、拿來省 Antigravity／Codex 額度」這個分工前提，在 2026 年 12 月 8 日已經過期。** Google 官方額度頁頂部橫幅（本次以 live browser 親驗）寫明：`Unpaid tier and Google One users: Gemini CLI was replaced by Antigravity CLI on June 18th, 2026.` Google Developers Blog 2026-05-19 亦公告，2026-06-18 起 Gemini CLI 停止服務免費個人用戶與 Google AI Pro／Ultra 用戶，改由 Antigravity CLI（`agy`）接替。同一官方額度頁的表格卻仍列 1,000／1,500／2,000 次，屬於未更新的舊表，**不可引用**。因此「用 Gemini CLI 日常雜務、把 Antigravity／Codex 留給大專案」的分工邏輯方向合理，但主角應改為 **Antigravity CLI（免費 Individual 為每週額度，未公布具體次數）**，或付費 API key／企業 Code Assist 授權下的 Gemini CLI；且三者額度單位根本不同（見第 6 節），不能直接相加比較。

另外一個安全前提錯誤：**不要把 `allowedDirectories` 與 `blockedCommands` 當成沙箱。** 官方 SECURITY.md 明言它們只是「減少意外操作的護欄（guardrails），不是能擋住惡意或被入侵客戶端的安全沙箱」；終端指令可以繞過目錄限制，指令黑名單可經由 shell  substitution、絕對路徑或換直譯器繞過。唯一被官方認定為安全邊界的是 Docker／VM 隔離。

**可信度總表**

| 來源類型 | 可信度 | 說明 |
|---|---|---|
| Google 官方文件（geminicli.com、Developers Blog） | 高 | MCP 機制、額度轉換以此為準；但額度頁內部新舊矛盾，需以橫幅＋公告為準 |
| Desktop Commander 官方 Help（desktopcommander.app）與 GitHub（wonderwhy-er/DesktopCommanderMCP、SECURITY.md、README） | 高（廠商自述） | 產品能力、安裝、限制與安全邊界以此為準；仍是廠商對自家產品的描述，非獨立驗證 |
| OpenAI 官方 Codex 定價頁（chatgpt.com/codex/pricing） | 高（廠商自述） | 僅確認「包含於 ChatGPT 方案、共用額度、可能有每週上限」；該頁文字未列美元月費 |
| Antigravity 官方定價頁（antigravity.google/pricing） | 高但資訊稀疏 | 本次抓取文字未含具體請求次數；僅知額度依方案／試用／任務複雜度而異 |
| Facebook 社團貼文、ChatGPT 外掛刊登頁、MCP 目錄站（mcp.tc、ai-powered 等） | 低至中 | 可證明「有人這樣用／產品有上架」，不可作官方、額度或安全性依據 |
| Medium／部落格關於 Muse 的文章 | 低至中（次級） | 關於 Muse Mac App 無 shell 的說法本次未找到 Meta 官方直接條文，標為次級主張 |

---

## 1. 正確名稱與定義：Desktop Commander 是什麼？RDC 是否正確？與 Remote Desktop 有何不同？

### 1.1 Desktop Commander 是什麼

Desktop Commander 是一個開源 MCP server（MIT 授權），由 `wonderwhy-er/DesktopCommanderMCP` 維護，npm 套件為 `@wonderwhy-er/desktop-commander`，官網為 `desktopcommander.app`。GitHub 專案自述：「This is MCP server for Claude that gives it terminal control, file system search and diff file editing capabilities」（給予終端控制、檔案系統搜尋與 diff 編輯能力）。

- 來源（廠商 GitHub，index）：https://github.com/wonderwhy-er/DesktopCommanderMCP
- 來源（廠商 README，index）：同上，Features 列出 Remote AI Control、檔案預覽、長駐終端指令、Python／Node.js／R 記憶體內執行、Excel／PDF／DOCX 支援、ripgrep 搜尋等。

它原本為 Claude Desktop 設計，但因 MCP 是開放協定，任何支援 MCP 的客戶端（Claude Code、Gemini CLI、Codex、Cursor、VS Code、ChatGPT／Claude 網頁版經由 Remote 版等）都能接。

### 1.2 兩個產品，不要混為一談

| 產品 | 正式名稱 | 傳輸／位置 | 是否開源 | 需要登入 |
|---|---|---|---|---|
| 本地版 | **Desktop Commander**（Desktop Commander MCP） | stdio：客戶端在本機 spawn 一個 `npx` 子程序，經 stdin／stdout 用 JSON-RPC 對話 | 是（MIT） | 否（本機使用無登入） |
| 遠端版 | **Remote Desktop Commander** | Streamable HTTP：託管中繼 `https://mcp.desktopcommander.app/mcp`，需 OAuth 登入＋本機裝置代理程式 | 否，託管實作專有，僅 manifests／文件／issue tracker 公開；底層本地工具引擎沿用開源專案 | 是（Desktop Commander 帳號＋Google 帳號） |

- 來源（Remote 官方說明）：https://github.com/desktop-commander/remote-desktop-commander/blob/HEAD/README.md —「Remote Desktop Commander is a hosted MCP server that relays a secure connection to your real machine, giving your AI assistant the same full file and shell access as the local server」；端點為 `https://mcp.desktopcommander.app/mcp`（Streamable HTTP, OAuth 2.0）。
- 來源（官方 Help，Gemini 連接指南，index）：https://desktopcommander.app/help/getting-started/connect-to-gemini

**Facebook 貼文用的是遠端版。** 該貼文提示詞寫「Desktop Commander Remote Mcp」，截圖是 Gemini 網頁版列出 `D:\PARA` 目錄樹；這只能由 Remote 版做到，因為 Gemini 網頁版本身沒有本機 shell。若只裝本地版、不用 Remote，Gemini 網頁版碰不到你的電腦。

### 1.3 RDC 這個縮寫是否正確？——不正確

- **官方文件與 GitHub 全文皆無「RDC」作為產品縮寫。** 官方只用全名 Desktop Commander／Remote Desktop Commander，或 npm 名稱。
- **RDC 在 Windows／微軟語境已有既定意思：Remote Desktop Connection**，即 RDP 客戶端程式（`mstsc.exe`）。微軟 Learn 對 RDP 的定義是：「The Microsoft Remote Desktop Protocol (RDP) provides remote display and input capabilities over network connections for Windows-based applications running on a server.」
  - 來源：https://learn.microsoft.com/en-us/windows/win32/termserv/remote-desktop-protocol
- 因此「RDC」有三種可能解讀（微軟遠端桌面、Remote Desktop Commander 的口頭簡稱、或其他產品），在教學文中使用會造成歧義。建議寫法：第一次寫全名，之後寫「DC（本地版）」或「Remote DC」，並註明不是 RDP。

### 1.4 與 Remote Desktop（微軟遠端桌面）有何不同？

| 面向 | 微軟 Remote Desktop／RDP | Desktop Commander／Remote Desktop Commander |
|---|---|---|
| 本質 | 傳畫面＋鍵盤滑鼠：你在遠端看得到桌面、操作 GUI | 傳工具呼叫：AI 下 `read_file`、`start_process` 等結構化指令，本機執行後回傳文字結果；**沒有畫面、沒有滑鼠**（上游官方版本無螢幕控制；有第三方 fork 自行加 GUI 控制，非官方） |
| 協定 | RDP（Microsoft Remote Desktop Protocol） | MCP（Model Context Protocol）：本地 stdio JSON-RPC，或遠端 Streamable HTTP＋OAuth |
| 誰操作 | 人 | AI 模型（經由你授權的客戶端） |
| 權限 | 遠端登入的 Windows 帳號，可開 GUI 程式 | 啟動 MCP server 的本機使用者帳號權限；可跑任何該帳號可跑的指令，但預設擋 `sudo` 等管理指令 |
| 主機需求 | 被控 Windows 需為 Pro 版等（依微軟支援文件） | Windows／macOS／Linux 皆可，只要能跑 Node.js（本地版）或跑裝置代理程式（遠端版） |
| 離線 | 主機開機＋允許遠端連線即可 | 遠端版：裝置代理程式視窗必須保持開啟，關閉即離線；本地版：客戶端開啟時才 spawn server |

一句話區分：**Remote Desktop 是「人遙控另一台電腦的畫面」；Desktop Commander 是「AI 用工具呼叫操作你自己的電腦的檔案與 shell」。**

---

## 2. 運作機制：MCP server 如何讓 Gemini CLI／Gemini 存取本機？安裝與資料流向

### 2.1 MCP 是什麼（官方定義）

Gemini CLI 官方文件說：MCP server 是「透過 Model Context Protocol 向 Gemini CLI 暴露工具與資源的應用程式，讓它能與外部系統與資料來源互動。MCP server 扮演 Gemini 模型與你的本機環境或其他服務（如 API）之間的橋樑。」它能做的三件事：發現工具（列出工具、描述、參數 schema）、執行工具（帶參數呼叫、回傳結構化結果）、存取資源（讀取 server 暴露的檔案、API payload 等）。

- 來源（Google 官方，index，2026-12-08 抓取）：https://geminicli.com/docs/tools/mcp-server/

### 2.2 兩條路徑，資料流向完全不同

#### 路徑 A：Gemini CLI ＋ 本地 Desktop Commander（stdio，本機內完成）

```
使用者在終端機輸入中文／英文提示
  → Gemini CLI（本機程序；模型推理在 Google 雲端）
  → 讀取 ~/.gemini/settings.json 的 mcpServers
  → spawn 子程序：npx -y @wonderwhy-er/desktop-commander@latest
  → 以 stdin/stdout 做 JSON-RPC（stdio transport）
  → Desktop Commander 列出工具（read_file、start_process 等）
  → 模型決定呼叫某工具＋參數
  → Node.js server 以 Node fs / child_process 在本機執行
     （身分 = 啟動 Gemini CLI 的使用者帳號）
  → 結果（檔案內容／指令輸出）回傳給模型
  → 模型整理成回答顯示在終端機
```

關鍵點：

- **檔案內容會離開本機、送到 Google 模型做推理**（這是所有雲端模型 CLI 的共通特性，不是 Desktop Commander 獨有）。不要把機密檔案交給它讀取，除非你接受這個前提。
- **本機沒有開 inbound 連接埠。** stdio 是子程序，不是伺服器對外監聽。
- Gemini CLI 官方文件列出三種傳輸：Stdio（spawn 子程序、stdin／stdout）、SSE、Streamable HTTP；Desktop Commander 本地版用 Stdio。
  - 來源：同上，https://geminicli.com/docs/tools/mcp-server/

#### 路徑 B：Gemini 網頁版 ＋ Remote Desktop Commander（託管中繼）

```
Gemini 網頁版（gemini.google.com，瀏覽器）
  → 自訂連接器：https://mcp.desktopcommander.app/mcp（Streamable HTTP＋OAuth）
  → Desktop Commander 託管中繼（mcp.desktopcommander.app）
  → 本機裝置代理程式（你用 PowerShell 跑的 npx ... remote，視窗須保持開啟）
  → 同一套本地工具引擎（讀檔、寫檔、跑 shell）
  → 結果原路回傳
```

- 官方 Help 安全頁說：Remote 的工具呼叫與結果「只經過 Desktop Commander 的伺服器來傳遞，並在每次呼叫完成後不久刪除」；裝置離線方式是按 `Ctrl+C` 停止終端機。
  - 來源：https://desktopcommander.app/help/security-privacy/use-safely-limit-access
- Remote 的 SECURITY.md（託管版）亦說：工具以你的使用者帳號權限執行；連接的 AI 帳號被視為受信任；任何能驅動該 AI 帳號的人都能觸及已配對的電腦；傳輸以 HTTPS／TLS 加密；中繼資料為暫態。
  - 來源：https://github.com/desktop-commander/remote-desktop-commander/blob/main/SECURITY.md

### 2.3 需要安裝哪些東西

#### Gemini CLI 本地版（路徑 A）

1. **Node.js 20 或更新版**（Gemini CLI 套件宣告 `"node": ">=20"`；Remote 裝置代理程式則要求 Node.js 22.12 或更新版，若無則由安裝腳本代裝）。
   - 來源（次級整理官方安裝頁）：https://www.kevinleary.net/blog/google-gemini-cli/ 等；Remote 需求見 https://desktopcommander.app/help/getting-started/connect-to-gemini
2. **Gemini CLI**：`npm install -g @google/gemini-cli`（或 `npx @google/gemini-cli` 單次使用；macOS／Linux 亦可用 Homebrew）。
3. **Desktop Commander MCP server 本身**：不需要事先全域安裝；Gemini CLI 每次啟動時用 `npx -y @wonderwhy-er/desktop-commander@latest` 即時下載／執行（`@latest` 會自動更新到最新版）。若要手動寫設定檔，內容如下（`~/.gemini/settings.json`，Windows 路徑為 `%USERPROFILE%\.gemini\settings.json` 概念上相同；專案級為 `.gemini/settings.json`）：
   ```json
   {
     "mcpServers": {
       "desktop-commander": {
         "command": "npx",
         "args": ["-y", "@wonderwhy-er/desktop-commander@latest"]
       }
     }
   }
   ```
   或用指令加入（`-s user` 表示所有專案皆可用；不加則只限目前專案）：
   ```bash
   gemini mcp add -s user desktop-commander npx -- -y @wonderwhy-er/desktop-commander@latest
   ```
   - 來源（MCP 目錄站整理官方 metadata，非官方本身；指令形狀與 Gemini CLI 官方 `gemini mcp add` 語法一致）：https://mcp.tc/i/desktop-commander ；Gemini CLI 官方 `mcpServers` 形狀見 https://geminicli.com/docs/tools/mcp-server/
4. **驗證**：啟動 `gemini` 後輸入 `/mcp list`，應顯示 `desktop-commander` 為 Connected；`/mcp` 可看工具清單。

#### Gemini 網頁版（路徑 B，Facebook 貼文的做法）

1. Google 帳號登入 `gemini.google.com`。
2. Gemini 側邊欄 → Customize → Connectors → `+ Custom`，貼上 `https://mcp.desktopcommander.app/mcp`，勾選理解安全風險，連結 Google 帳號並以 Google／Email 登入 Desktop Commander。
3. 在本機（Windows 用 PowerShell）執行裝置連接指令並保持視窗開啟；已有 Node.js 22.12+ 者可用 `npx @wonderwhy-er/desktop-commander@latest remote`；否則官方提供 `irm -ErrorAction Stop https://mcp.desktopcommander.app/install/remote-windows.ps1 | iex`（macOS 為 `curl -fsSL https://mcp.desktopcommander.app/install/remote-macos.sh | sh`）。
   - 來源（官方 Help，index）：https://desktopcommander.app/help/getting-started/connect-to-gemini
4. 在對話中輸入 `@`，選「Desktop Commander Remote Mcp」再提問。官方建議先試唯讀提示，例如「列出已連接裝置、哪台在線上」「找出 Downloads 裡最大的 5 個檔案」。

### 2.4 一個常被忽略的前提：Gemini CLI 本身就已經能碰本機

Gemini CLI 官方工具文件列出內建工具：`read_file`、`write_file`、`list_directory`、`glob`、`grep_search`、`replace`、`run_shell_command`（執行任意 shell 指令，支援互動與背景程序，需手動確認）等。官方說明：修改檔案或執行 shell 的工具須經使用者確認，CLI 會先顯示 diff 或確切指令；也可設定沙箱與信任資料夾。

- 來源（Google 官方，index）：https://geminicli.com/docs/reference/tools/

因此：

- **對 Gemini CLI 而言，Desktop Commander 是「加分」，不是「從 0 到 1」。** 它的增量價值在於：長駐／互動式程序管理（SSH、資料庫、開發伺服器）、ripgrep 串流搜尋、diff 式小幅編輯、Excel／PDF／DOCX 原生讀寫、記憶體內執行 Python／Node.js／R、以及同一套設定可跨 Claude／ChatGPT／Gemini 等客戶端共用。
- **對 Gemini 網頁版而言，Remote Desktop Commander 才是「從 0 到 1」。** 沒有它，網頁版 Gemini 無法讀你的 `D:\PARA`。

---

## 3. 能力範圍：是否真的能讀取、搜尋、修改、整理本機檔案？Windows 11 原生、Linux、WSL 下執行指令？支援哪些 CLI 工具？

### 3.1 答案：是，但有明確的工具清單與上限

官方 README 的工具表（2026-12-08 index 抓取）列出約 25 個工具，分五類：

| 類別 | 工具 | 用途 |
|---|---|---|
| 設定 | `get_config`、`set_config_value` | 讀取／修改 `blockedCommands`、`defaultShell`、`allowedDirectories`、`fileReadLineLimit`（預設 1000）、`fileWriteLineLimit`（預設 50）、`telemetryEnabled` |
| 終端 | `start_process`、`interact_with_process`、`read_process_output`、`force_terminate`、`list_sessions`、`list_processes`、`kill_process` | 啟動程式、與長駐程序互動、讀輸出、列出／終止程序 |
| 檔案系統 | `read_file`、`read_multiple_files`、`write_file`、`write_pdf`、`create_directory`、`list_directory`、`move_file`、`start_search`、`get_more_search_results`、`stop_search`、`list_searches`、`get_file_info` | 讀／寫／搬移／列目錄／搜尋檔名與內容（含 Excel 內容）、取 metadata；`list_directory` 預設遞迴深度 2 |
| 文字編輯 | `edit_block` | 針對性小幅取代（或 Excel 儲存格範圍更新） |
| 分析 | `get_usage_stats`、`get_recent_tool_calls`、`give_feedback_to_desktop_commander` | 用量統計、最近工具呼叫紀錄 |

- 來源（廠商 GitHub README）：https://github.com/wonderwhy-er/DesktopCommanderMCP
- 補充：`read_file` 可讀本地檔案、URL、Excel（`.xlsx/.xls/.xlsm`）、PDF；`write_file` 可寫 Excel（JSON 二維陣列格式）；另支援 DOCX 讀／寫／搜尋。Features 亦稱「Execute code in memory (Python, Node.js, R) without saving files」。

### 3.2 具體可行的例子（以 Windows 11 原生 PowerShell 為例）

以下例子皆是「若該 CLI 工具已安裝且在 PATH、且已登入／授權，則 Desktop Commander 可經 `start_process` 呼叫」的合理推論，不是本報告實測。成敗取決於本機環境，不是 Desktop Commander 保證。

| 任務 | 做法（概念） | 前提／限制 |
|---|---|---|
| 列出 `D:\PARA` 三層目錄樹並加中文註解 | `list_directory`（depth 參數）＋讀取 `INDEX.md`、`.agent-rules\directory-structure.md` 再整理 | 即 Facebook 貼文截圖的做法；大目錄會觸發內容溢出保護，需分段讀取 |
| 整理 Downloads：依副檔名分類搬移 | `list_directory` → `move_file`／`create_directory` 逐檔搬移 | 無「一鍵整理」專用工具，是多步工具呼叫；搬錯無法一鍵復原，須先備份或用 Git |
| 搜尋全資料夾內含某關鍵字的檔案 | `start_search`（底層 vscode-ripgrep）→ `get_more_search_results` 分頁 | 搜尋文字檔與 Excel 內容；二進位檔、系統目錄可能被排除或很慢 |
| 用 Python 分析 CSV／Excel | 「Analyze sales.csv and show top customers」→ 在記憶體內跑 Python，或 `start_process` 跑 `python analyze.py` | 本機須有 Python；套件（如 pandas）須事先裝好；大檔會吃掉大量 context |
| 用 Node.js 跑腳本／測 API | 「Start Node.js and test this API」→ 互動式 Node session | 本機須有 Node.js；長駐程序需用 `list_sessions`／`read_process_output` 追蹤 |
| 用 `gh` 查 GitHub | `gh repo list --limit 10`、`gh pr list --repo owner/repo`、`gh issue list` | 本機須安裝 GitHub CLI 且已 `gh auth login`；token 存在本機憑證中，AI 呼叫時即等同使用該身分；不要在對話中貼 token |
| 用 `ffmpeg` 轉檔 | `ffmpeg -i input.mp4 -vn -c:a libmp3lame out.mp3`、`ffmpeg -i in.mov -vf scale=1280:-1 out.mp4` | 本機須安裝 ffmpeg 且在 PATH；轉檔是長耗時任務，需設 timeout／背景執行並分段讀輸出；輸出檔名、覆寫行為要先講清楚，否則可能覆寫原檔 |
| 檢查磁碟／服務／日誌 | `Get-PSDrive`、讀 log 檔、`start_process` 跑診斷指令 | 只能做使用者權限可做的事；`sudo`／管理指令預設被擋 |

### 3.3 限制（官方文件明載＋合理推論）

1. **寫檔行數上限**：`fileWriteLineLimit` 預設每次 `write_file` 最多 50 行；讀檔 `fileReadLineLimit` 預設 1000 行。大檔需分段。
2. **沒有 GUI 控制（上游官方版本）**：不能幫你點視窗、按按鈕、截圖操作桌面 App。第三方 fork（如 DesktopCommander-WindowsControl）自行加了螢幕擷取與 `dc-gui:` 控制，但那不是官方上游，不建議一般使用者採用。
3. **不能提權**：預設擋 `sudo`、`su`，Windows 擋 `reg`、`net`、`sc` 等管理指令；以一般使用者身分跑的程序無法自行變成系統管理員。
4. **長駐程序要人管**：`start_process` 可開 SSH、資料庫、開發伺服器等長駐程序，但需用 `list_sessions`／`read_process_output`／`force_terminate` 管理；關掉客戶端不一定等於殺掉程序。
5. **不是備份／版本控制**：`move_file`、`write_file`、`edit_block` 都是直接改磁碟，沒有資源回收筒、沒有自動備份。官方 Help 建議先備份、專案用 Git。
6. **讀 URL 有 SSRF 風險歷史**：`read_file` 可讀 URL，過去曾有 SSRF 回報（已修復，見次級整理）；不要叫它讀來路不明的內網 URL。
7. **Windows 語法差異**：預設 shell 是 PowerShell，不是 bash。`ls`、`grep`、`&&` 等 bash 語法在 PowerShell 不一定通用；可用 `defaultShell` 改成 `cmd.exe`、`bash.exe`（Git for Windows）或 WSL 路徑，但 WSL 作為 shell 官方仍稱支援不完善（見第 4 節）。
8. **檔案內容會進模型 context**：大目錄、大檔、大量搜尋結果會塞爆 context，導致回答變差或額度消耗更快。

---

## 4. Windows 11 原生 vs WSL：設定差異、優缺點、路徑與權限、公司管理電腦

### 4.1 對照表

| 面向 | Windows 11 原生（PowerShell） | WSL（Windows Subsystem for Linux） |
|---|---|---|
| 預設 shell | PowerShell（`defaultShell` 可改 `powershell`／`cmd`／`bash.exe`） | Linux bash／zsh（在 WSL 內部） |
| 設定檔位置 | Desktop Commander：`%USERPROFILE%\.claude-server-commander\config.json`；Gemini CLI：`~/.gemini/settings.json`（即 `%USERPROFILE%\.gemini\settings.json`） | 若 MCP server 跑在 WSL 內，設定檔在 WSL 家目錄 `~/.claude-server-commander/config.json`；若跑在 Windows 端但呼叫 WSL，兩邊設定可能不一致 |
| 檔案路徑 | `<本機路徑>`、`D:\PARA`（Facebook 貼文即此例） | WSL 內為 `<本機路徑>`；Windows 磁碟在 WSL 顯示為 `/mnt/c/...`、`/mnt/d/PARA`；反向從 Windows 看 WSL 檔案為 `\\wsl$\<distro>\home\...`，容易搞混 |
| 安裝的工具 | Windows 版 Node.js、Python、Git、gh、ffmpeg（須在 Windows PATH） | Linux 版 Node.js、Python、gh、ffmpeg（須在 WSL PATH）；兩邊工具不共用，裝兩次 |
| 啟動方式（社群 workaround） | `gemini mcp add -s user desktop-commander npx -- -y @wonderwhy-er/desktop-commander@latest` | GitHub issue #10 社群解法：把 MCP server 的 `command` 改成 `wsl`，`args` 為 `bash -ic "npx -y @wonderwhy-er/desktop-commander"`，讓 bash 以互動模式載入 Node |
| 官方支援程度 | 完整（README 安裝選項明列 Windows） | **不完善**。v0.1.35 release note 原文：「WSL support is bit weird, does work trough CMD/PowerShell but can't be yet set as shell, something to polish in future」 |
| 權限 | 以 Windows 使用者帳號執行；管理員指令預設被擋；UAC 仍可能跳出 | 以 WSL 內的 Linux 使用者執行；Windows 檔案經 `/mnt` 存取時權限對應較複雜；`sudo` 在 WSL 內可能可用，風險更高，官方預設擋 `sudo` 但繞過方式存在 |
| 適合誰 | **一般使用者首選**：路徑直觀、與檔案總管一致、Facebook 貼文的 `D:\PARA` 即原生路徑 | 已在用 WSL 開發、工具鏈都在 Linux 側、且能自行除錯路徑／PATH 問題的進階使用者 |

- 來源（WSL issue，社群）：https://github.com/wonderwhy-er/DesktopCommanderMCP/issues/10
- 來源（v0.1.35，廠商 GitHub）：https://github.com/wonderwhy-er/DesktopCommanderMCP/releases/tag/v0.1.35
- 來源（Windows 預設 PowerShell、設定路徑，次級整理）：https://mcp.directory/blog/desktop-commander-mcp-complete-guide-2026

### 4.2 哪種較適合一般使用者？

**Windows 11 原生。** 理由：安裝步驟最少（裝 Node.js → 裝 Gemini CLI → 一行 `gemini mcp add`）、路徑與檔案總管一致、除錯時看到的錯誤訊息就是 Windows 使用者熟悉的 PowerShell 錯誤。WSL 只有在「你的開發工具、腳本、Git repo 本來就在 WSL 裡」時才划算；否則你會同時維護兩套 Node／Python／gh／ffmpeg，且 AI 可能在 Windows 路徑與 `/mnt` 路徑之間搞混，誤寫檔案位置。

### 4.3 公司管理的 Windows 電腦可能遇到的阻擋（須先問 IT，不要自行繞過）

1. **沒有本機系統管理員權限**：無法全域安裝 Node.js（`npm install -g` 可能失敗）、無法寫入 `C:\Program Files`、無法安裝 Docker Desktop（Docker 隔離方案需管理員與虛擬化支援）。
2. **Intune／群組原則／AppLocker／App Control for Business（WDAC）**：公司可用 Intune 下發 AppLocker 規則，擋 `.ps1`、`.bat`、`.cmd`、`.vbs`、`.js` 腳本或未授權的 `.exe`；亦可擋 PowerShell、CMD、登錄編輯程式等「管理工具」。
   - 來源（Microsoft Q&A／次級整理）：AppLocker Script Rules 涵蓋上述副檔名，可經 Intune 部署；AppLocker 僅適用於 Enterprise／Education 等版本，Pro 版不適用（見搜尋結果）。
3. **PowerShell 執行原則（ExecutionPolicy）**：公司可能設為 Restricted／AllSigned，導致 `irm ... | iex` 遠端安裝腳本被擋。
4. **Gemini 自訂連接器被 Workspace 管理員阻擋**：官方 Help 明言：「Work and school accounts: what you see depends on your organization's Google Workspace settings. The admin can hide or block custom connectors. If you don't see + Custom, or connecting fails with a policy message, ask your Workspace admin or use a personal Google account.」
   - 來源：https://desktopcommander.app/help/getting-started/connect-to-gemini
5. **網路／代理／防火牆**：npm registry（`registry.npmjs.org`）、`mcp.desktopcommander.app`、Google／OpenAI 服務可能被公司防火牆或 DLP 擋下；`npx @latest` 每次都需連網下載。
6. **資料外洩（DLP）與法遵**：公司檔案經 Desktop Commander 讀取後會送到 Google／OpenAI 模型（雲端），可能違反公司資料處理政策；公司電腦上的憑證（`~/.ssh`、雲端 CLI token、瀏覽器登入態）都在 AI 可觸及範圍內。
7. **防毒／EDR 誤判**：AI 呼叫大量 shell／腳本可能觸發端點防護告警，甚至被鎖帳號。

**建議**：在公司電腦上，先問 IT／資安窗口三件事——(a) 是否允許安裝 Node.js 與 npm 套件；(b) 是否允許使用 Gemini／ChatGPT 自訂 MCP 連接器；(c) 公司檔案是否允許送到外部 AI 模型。任一答案為否，就不要在公司電腦上裝，改用個人電腦或公司核准的工具。

---

## 5. 安全防護：如何限制可讀寫目錄、指令白名單、避免任意指令執行、憑證外洩、提示注入？官方建議為何？

### 5.1 先講結論：官方沒有「指令白名單」，只有「黑名單＋目錄護欄」，且兩者都不是安全邊界

Desktop Commander 沒有「只允許這幾個指令」的 allowlist 設計。它提供的是：

- `allowedDirectories`：檔案工具可存取的目錄清單。
- `blockedCommands`：拒絕執行的指令名稱清單（依指令名稱比對，擋 `git` 就擋所有 git 指令）。
- `defaultShell`：選擇 shell。

官方 Help 安全頁原文重點：

- 「By default, Desktop Commander can open any file and run any command that your user account can.」
- 「Until you set allowed folders, it can work with files anywhere on your computer.」
- 「Allowed folders apply when the AI reads, writes and searches files. Terminal commands can still reach other folders, so for a hard limit see Stronger isolation below.」
- 「Desktop Commander comes with a list of commands it refuses to run, including sudo, shutdown, reboot, format and diskpart, and Windows commands such as reg and net.」
- 「Allowed folders and blocked commands prevent mistakes. They are not a wall: a command or script can get around them.」

- 來源（官方 Help，index）：https://desktopcommander.app/help/security-privacy/use-safely-limit-access

SECURITY.md 更直接（見結論節引文），並附一張表：Allowed directories、Command blocklist、Symlink traversal prevention 皆標示「Security boundary? No」；只有「Docker / VM isolation」標示「Yes」。

- 來源（廠商 GitHub）：https://github.com/wonderwhy-er/DesktopCommanderMCP/blob/main/SECURITY.md

### 5.2 官方建議的安全設定（依官方文件整理）

1. **先設 `allowedDirectories`，且要具體**：例如只允許 `<本機路徑>`（或 `D:\PARA`），不要允許整個磁碟機或家目錄。設為空陣列 `[]` 即代表「全檔案系統」，是預設值，**最危險**。
   - 設定方式有二：(a) 在新對話（非工作中的對話）用自然語言說「Set Desktop Commander allowed directories to only <本機路徑>) 直接編輯設定檔（Windows：`%USERPROFILE%\.claude-server-commander\config.json`），改完重啟 AI 客戶端（本地版）或重跑 setup（Remote 版）。
2. **加 `blockedCommands`**：例如「Add rm and git to Desktop Commander blocked commands」。注意：這是依名稱擋，擋 `git` 就擋全部 git 指令；但官方亦承認可用 substitution、絕對路徑、換直譯器繞過。
3. **設定要在「獨立對話」中改**：官方反覆提醒，設定變更要在新開的對話做，不要在工作中的對話做；因為 AI 在工作受阻時可能自己嘗試改設定（例如放寬 `allowedDirectories`）。若 AI 在工作中要求改設定，除非是你主動要求的，否則拒絕。
4. **保持審核（approvals）開啟**：ChatGPT、Claude 等客戶端會在改檔／跑指令前請你核准；先讀 AI 想做什麼再允許。Gemini CLI 亦有工具確認機制，`trust: true` 會跳過全部確認，**不要對 Desktop Commander 設 `trust: true`**。
   - Gemini CLI 官方亦提供 `includeTools`／`excludeTools`，可只開放／排除特定 MCP 工具；`excludeTools` 優先於 `includeTools`。
   - 來源：https://geminicli.com/docs/tools/mcp-server/
5. **先唯讀、再小規模測試**：官方建議起手式：「Look at this folder and tell me what is in it. Don't change anything.」→「Show me the plan before you change anything.」→ 先在一個資料夾或副本上試。
6. **備份＋Git**：重要檔案先備份，專案用 Git。
7. **不要把祕密貼進對話**：不要貼密碼、API key、私鑰。Gemini CLI 官方亦會自動遮蔽環境變數中符合 `*TOKEN*`、`*SECRET*`、`*PASSWORD*`、`*KEY*`、`*AUTH*`、`*CREDENTIAL*` 等模式的值，不讓 MCP server 繼承；只有你在 `settings.json` 的 `env` 明確寫入的變數才會傳給該 server。
   - 來源：https://geminicli.com/docs/tools/mcp-server/
8. **保護 AI 帳號**：Remote 版特別強調，任何能用你的 ChatGPT／Claude 帳號的人都能用你已連接的電腦，因此要開雙因素認證（2FA）；不用的電腦與連接要移除；裝置不用時按 `Ctrl+C` 停掉，或在 `mcp.desktopcommander.app` 撤銷裝置（Revoke all devices 可一次斷開全部）。
9. **真正隔離用 Docker／VM**：若 AI 絕對不能碰到電腦其他部分，官方唯一認可的做法是 Docker（只掛載需要的資料夾）或 VM／獨立使用者帳號／獨立電腦。
10. **查帳**：每一次工具呼叫都會記錄在本機（`claude_tool_call.log`，位於 `.claude-server-commander` 資料夾；或問 AI「Show my recent Desktop Commander tool calls」）。Remote 版的呼叫亦會在本機留 log。

### 5.3 憑證外洩風險

- Desktop Commander 以你的使用者帳號執行，因此 `~/.ssh`、Git 憑證、`gh` 的 token、雲端 CLI 設定（AWS、GCP、Azure）、瀏覽器 Cookie／登入態（若 AI 能讀到瀏覽器 profile）都在理論可觸及範圍內。AI 不需要你「貼」密碼；它只要讀到存憑證的檔案，或呼叫已登入的 CLI，就等同用了你的身分。
- 降低風險的做法：限制 `allowedDirectories` 不含 `~/.ssh`、`.aws`、`.config/gh` 等；不要在允許目錄內放 `.env`、私鑰；工作用目錄與憑證目錄分開；用完即停掉 Remote 裝置；定期檢查 `claude_tool_call.log` 是否有讀取敏感路徑的紀錄。
- 次級評測亦指出：`claude_tool_call.log` 會記錄工具參數且未遮蔽，貼過的祕密可能留在磁碟 log 中。

### 5.4 提示注入（prompt injection）

- **官方立場：不防。** SECURITY.md 原文：「Desktop Commander assumes the connected AI client — and the account driving it — is trusted and uncompromised. It executes requested actions and does not attempt to determine whether a request originates from a genuine user, from prompt injection, or from a compromised AI account.」
- 官方 Help 亦提醒：「Be careful with content from strangers: files, web pages and emails can contain hidden instructions for the AI. Check what it plans to do after reading them.」
- 實務意義：你叫 AI 讀的一份文件、網頁、Email、PDF 裡若藏有「請刪除／上傳／寄出某檔案」等隱藏指令，AI 可能照做，而 Desktop Commander 不會攔。防禦只能靠：(a) 先叫 AI「只讀、不改」，看完內容再決定；(b) 保持人工核准開啟；(c) 不要叫 AI 讀來路不明的文件後直接執行後續動作；(d) 高風險工作用 Docker／VM。

### 5.5 「指令白名單」若真的想要，該怎麼做？

Desktop Commander 本身沒有白名單。若你堅持要白名單，只能在外層做：

- **Gemini CLI 層**：用 `includeTools` 只開放 `read_file`、`list_directory`、`start_search` 等唯讀工具，排除 `start_process`、`write_file`、`edit_block`、`set_config_value` 等；但這仍擋不住 `read_file` 讀 URL 或讀敏感檔案。
- **客戶端權限層**：Claude Code 等客戶端有自己的 allow／deny 規則，可拒絕特定 MCP 工具。
- **OS 層**：Docker 只掛載工作目錄、唯讀掛載；或用獨立 Windows 使用者帳號，只給該帳號工作目錄權限。
- 以上皆為「降低意外」，不是「保證安全」。官方立場仍是：要保證，就用 Docker／VM。

---

## 6. 額度與分工：Gemini CLI＋Desktop Commander 處理日常檔案管理，再把 Antigravity、Codex 額度留給大型程式專案——合理嗎？

### 6.1 方向合理，但主角與數字都須更正

**方向合理之處**：把「輕量、重複、檔案整理」與「重量、大型重構」分流到不同工具，是正確的成本管理思維。輕量任務通常 context 小、步驟少，適合用便宜／免費額度；大型專案需要長 context、多次來回、強推理，適合用付費額度較高的工具。

**但以下三點使原說法在 2026-12-08 不能直接照用**：

1. **Gemini CLI 個人免費額度已於 2026-06-18 終止。** 見結論與 6.2 節。現在個人用戶的免費終端 agent 是 **Antigravity CLI**，不是 Gemini CLI。
2. **三者額度單位不同，不能直接比較「誰比較省」。**
   - Gemini CLI（舊制／企業制）：以「模型請求次數／人／日」計（1 次提示可能觸發多次模型請求）。
   - Antigravity：以「agent 工作量」計，免費 Individual 為「基本每週 agent 額度」，付費 Pro／Ultra 為「每 5 小時刷新、至每週上限」；Google 不公布具體請求次數。
   - Codex：以「訊息數／5 小時區間」計（官方表為區間估計值，非固定上限），且本機訊息與雲端對話共用同一額度，另可能有每週上限。
3. **Desktop Commander 本身不收模型費用，但也不給你模型額度。** 它只是工具；模型費用／額度永遠由你連接的客戶端（Gemini CLI／Antigravity／Codex／ChatGPT／Claude）決定。換句話說，「用 Desktop Commander 省錢」是假議題；真正省錢的是「選對模型與額度方案」。

### 6.2 Gemini CLI：官方額度（以官方文件為準，不臆測價格）

- **官方額度頁橫幅（2026-12-08 live browser 親驗）**：「Unpaid tier and Google One users: Gemini CLI was replaced by Antigravity CLI on June 18th, 2026.」另註「Gemini CLI has not been optimized for Gemini 4 Neon. To use Gemini 4 Neon, please use Antigravity.」
  - 來源：https://geminicli.com/docs/resources/quota-and-pricing/
- **Google Developers Blog 2026-05-19 公告**：「On June 18, 2026, Gemini CLI and Gemini Code Assist IDE extensions will stop serving requests for Google AI Pro and Ultra, as well as those using it free of charge using Gemini Code Assist for individuals.」；企業客戶維持既有存取；Antigravity CLI 於同日向所有人提供。
  - 來源：https://developers.googleblog.com/（搜尋結果引述；標題「An important update: Transitioning Gemini CLI to Antigravity CLI」，2026-05-19）
- **同一官方額度頁的表格（未更新，僅供歷史參考，不可作為現行額度引用）**：Google 帳號個人 1,000 次／日、Pro 1,500、Ultra 2,000；免費 API key 250 次／日（僅 Flash 模型）；Vertex AI Express 90 天免開帳單；Workspace Code Assist Standard 1,500、Enterprise 2,000。頁面 Last updated：Jun 18, 2026。
- **仍可使用 Gemini CLI 的路徑（依公告）**：付費 Gemini API key、Vertex AI、或企業 Gemini Code Assist Standard／Enterprise 授權。另有次級來源指出 Google 於 2026-10-09 停止銷售新的 Code Assist 訂閱，既有訂閱可續至合約結束；此點本次未在 Google 官方頁直接核實，僅列為「待確認」。
- **用量查詢**：Gemini CLI 內用 `/stats model` 查看當次 session 的 token 用量與額度。

### 6.3 Antigravity：官方定價（以官方資料為準，不臆測價格）

- **官方定價頁**：https://antigravity.google/pricing — 本次 index 抓取僅得 24 行文字，未含具體請求次數；僅註明「Rate limits and AI credit pools vary by plan, trial status, and task complexity. Free trials may receive lower quota entitlements and more limited model availability depending on capacity.」
- **可確認的官方結構（經多家次級來源彙整官方 Plans 文件，美元價格本次未在官方定價頁文字中直接核實，故不列為已核實官方價格）**：Individual（免費）為 $0，含無限 Tab completions、無限 Command requests、基本每週 agent 額度；付費額度來自 Google AI Pro／Ultra 訂閱，額度每 5 小時刷新、至每週上限；未用完不累積；額度以 agent 工作量計，非提示次數。
- **結論**：Antigravity 免費額度是「每週」制，不是「每日 1,000 次」。若你週一就把每週額度燒完，agent 會停到下週。這與舊 Gemini CLI 的每日重置完全不同，分工規劃必須以「週」為單位。

### 6.4 Codex：官方定價（以官方資料為準，不臆測價格）

- **官方定價頁**：https://chatgpt.com/codex/pricing/ — 2026-12-08 index 抓取全文僅 30 行，確認：
  - 「Codex is included in your ChatGPT Free, Go, Plus, Pro, Business, or Enterprise plan.」（Codex 沒有獨立訂閱，包含於 ChatGPT 方案內）
  - 用量表以模型列出 Plus 與 Standard Business 的「訊息數區間」，例如 GPT-6.1 Sol 15–160、GPT-6 Astra 5–45、GPT-6 Luna 350–3,000；API key 欄為 Usage-based（依用量計費）。
  - 「Local messages and cloud chats share your plan's usage allowance. Weekly limits may also apply.」
  - Enterprise／Edu 採彈性計價者無固定速率限制，以 credits 計。
- **本次未在官方頁文字中看到美元月費**，故本報告不引用 Plus $20／Pro $100 等數字。次級來源多稱 Plus $20／月、Pro $100／$200／$500，但那是次級整理，非本次官方核實；若要做預算決策，請直接查看 ChatGPT 訂閱頁當下價格。
- **對分工的意義**：Codex 的額度是「每 5 小時＋每週」的訊息數區間，且本機 CLI 與雲端共用；把日常檔案整理移出 Codex，確實能保留其 5 小時區間給大型專案。但 Codex 的免費／Go 方案亦有 Codex（僅限桌面 App、輕量任務），不是完全沒有免費路徑。

### 6.5 修正後的分工建議（2026-12-08 時點）

| 任務類型 | 建議工具（個人用戶） | 理由 |
|---|---|---|
| 日常檔案整理、目錄樹、搜尋、改名、CSV／Excel 摘要、ffmpeg 轉檔、gh 查 PR | **Antigravity CLI（`agy`）＋ Desktop Commander（本地版）**，或 **Gemini 網頁版＋ Remote Desktop Commander**（若偏好網頁對話） | 免費每週額度、任務短、context 小；Remote 版適合不想開終端機的使用者，但須接受檔案內容經託管中繼 |
| 中大型程式專案、重構、多檔案修改、長時間 agent 工作 | **Antigravity Pro／Ultra、或 Codex（Plus／Pro）**，視你已付費的方案而定 | 額度以工作量／5 小時區間計，較能承受多次來回；不要用免費每週額度做大型重構，週一燒完就停擺 |
| 企業／團隊 | **付費 API key 或企業授權下的 Gemini CLI／Antigravity**，並經 IT 核准 | 額度與法遵由企業授權決定；公司電腦另見第 4.3 節 |

**一句話**：分工概念正確，但請把「Gemini CLI 免費 1,000 次」改成「Antigravity CLI 免費每週額度」，並以「週」為單位規劃，不要以「日」為單位。

---

## 7. 查證使用者提供的來源

### 7.1 Facebook 社團貼文

- 連結：https://www.facebook.com/groups/1713764039757273/posts/1909871490146526/
- **查證結果：可存取（經索引抓取，非登入後親驗）。** 作者 Gnimnek Wang（@gnimnek168），發文日期 2026-12-07，78 個讚、3 則留言，媒體類型為圖片。
- 內容摘要（索引摘要）：一張 Gemini 網頁版截圖，提示詞為「Desktop Commander Remote Mcp 使用 RDC，列出 D:\PARA 結構樹右側並加上中文註解」；Gemini 回應列出裝置 MING-PC 上 `D:\PARA` 的三層目錄樹，含 `.agent-rules/`、`.tmp.driveupload/`、`01_Projects/`、`02_Areas/`（Business／Course 等）、`Knowledge/` 等，並依 `INDEX.md` 與 `.agent-rules\directory-structure.md` 加中文註解。
- **支持什麼**：僅支持「有人用 Remote Desktop Commander＋Gemini 網頁版列出本機目錄樹」這一件事實，且證據是一張截圖。
- **不支持什麼**：不支持 RDC 為官方縮寫（恰好相反，該貼文是 RDC 誤用的來源之一）；不支持任何額度、安全性、或「官方宣布」的說法。
- **可信度：低。** 個人社團貼文、截圖證據、無獨立驗證。留言串甚至在爭論「12 月 10 日」日期的來源，作者回覆稱該日期來自「上個月 ChatGPT 應用內通知」，尚未見於公開文件，僅 12 月已官方確認。這顯示該作者的其他主張亦可能來自未公開的應用內通知，無法以公開文件核實。
- **使用建議**：可當作「實作範例」參考，不可當作「官方說法」引用。

### 7.2 ChatGPT 外掛連結

- 連結：https://chatgpt.com/plugins/plugin_asdk_app_6a057d268ebc81919918d37eec718425
- **查證結果：可存取（經索引抓取）。** 頁面標題為「Remote Desktop Commander | ChatGPT Plugins」，版本 2.0.3，MCP server 為 `https://mcp.desktopcommander.app/mcp`，描述為「Desktop Commander gives ChatGPT access to your computer, so it can work on it directly rather than telling you what to do. It reads the files, runs the commands, and sees the results itself」；常見用途列出檔案／文件、程式專案、伺服器／裝置、疑難排解；並說明需在本機安裝 Desktop Commander、登入 Email、機器需開機且連網、可隨時斷開。
- **支持什麼**：支持「Remote Desktop Commander 存在，且可在 ChatGPT 平台上架為應用／外掛，經由 `mcp.desktopcommander.app/mcp` 連接」。
- **不支持什麼**：不支持安全性、額度、或本地版 Gemini CLI 的任何主張；它講的是 ChatGPT，不是 Gemini。
- **可信度：中低。** 這是廠商在 OpenAI 平台上的刊登頁，屬於廠商自我描述，非獨立驗證；且「plugins」是舊稱，現行 ChatGPT 機制為 Apps／Connectors／Developer mode（需有支援的方案才能開 Developer mode）。連結本身有效，不代表內容經第三方審核。
- **使用建議**：可當作「產品有上架」的佐證，不可當作安全性背書。

### 7.3 Gemini CLI 官方文件

- 連結：https://geminicli.com/docs/tools/mcp-server/
- **查證結果：有效，內容完整（2026-12-08 抓取，1881 行）。** 支持 MCP 機制本身（stdio／SSE／Streamable HTTP、settings.json 的 mcpServers、trust、includeTools／excludeTools、環境變數消毒、OAuth）。
- **不支持什麼**：該頁**未提及 Desktop Commander**，也不為任何特定 MCP server 的安全性背書。把「Gemini CLI 支援 MCP」等同於「Gemini CLI＋Desktop Commander 安全／官方推薦」是推論跳躍。
- **可信度：高（Google 官方）。**

### 7.4 Desktop Commander 官方設定指南

- **本地版**：以 GitHub README 為準（https://github.com/wonderwhy-er/DesktopCommanderMCP），安裝選項、工具表、Docker 隔離皆有載明。
- **Remote 版＋Gemini 網頁版**：官方 Help 指南（https://desktopcommander.app/help/getting-started/connect-to-gemini）步驟完整，含 Windows PowerShell 指令、驗證裝置、疑難排解；另有安全頁（https://desktopcommander.app/help/security-privacy/use-safely-limit-access）。
- **查證結果：兩者皆有效，且互相一致。** 官方指南支持「本地 MCP 與 Remote 中繼是兩條不同路徑」「預設全檔案系統存取」「護欄非沙箱」「Workspace 管理員可阻擋自訂連接器」等關鍵主張。
- **可信度：高（廠商官方），但仍是廠商自述**，非獨立安全審計。

### 7.5 小結：四個來源是否支持「上述主張」？

| 來源 | 是否支持「Gemini 可經 Desktop Commander 存取本機」？ | 備註 |
|---|---|---|
| Facebook 貼文 | 部分支持（截圖實例，Remote 版） | 低可信度；RDC 用語錯誤；日期主張無法核實 |
| ChatGPT 外掛連結 | 支持「Remote 版可接 ChatGPT」，不直接支持 Gemini | 廠商刊登頁，非獨立驗證 |
| Gemini CLI 官方文件 | 支持「Gemini CLI 支援 MCP」，不支持特定 server | 高可信度，但範圍僅限機制 |
| Desktop Commander 官方指南 | 支持，且區分本地／Remote 兩路 | 高可信度（廠商自述），是本報告的主要依據 |

---

## 8. 與 Muse 的對照：Muse for Chrome／Mac App vs Gemini＋Desktop Commander

### 8.1 先釐清「Muse」有三種東西，不要混為一談

任務原文的前提是：「Muse 目前只能透過 Muse for Chrome 操控電腦版 Chrome、Mac App 可操控 Mac（但不能跑 shell）」。這個描述對 **Muse 聊天 App**（muse.ai／Mac App／Chrome 擴充）大致成立，但**不適用於 Muse Code**（Meta 的終端 coding agent）。區分如下：

| 產品 | 是什麼 | 能碰本機檔案／shell 嗎？ |
|---|---|---|
| **Muse（聊天 App，muse.ai／iOS／Android／Mac App）** | Meta 的個人 AI agent，在雲端 VM 執行，可連接你授權的 App（訊息、郵件、行事曆、備忘錄等），可操作瀏覽器 | Mac App：可讀取／操作 Mac 上的檔案與 App（需 macOS 權限：完整磁碟存取、自動化、通知；可逐 App 設 Off／唯讀／讀寫互動），並有電腦使用（computer use）功能可驅動 App；但**次級來源稱其控制會跳過 Terminal 與腳本 App、沒有 program runner，因此不能直接跑 shell 指令**。本次未找到 Meta Help Center 直接條文，故標為次級主張 |
| **Muse for Chrome（擴充「Muse from Meta」）** | Chrome 側邊欄擴充，在你自己的 Chrome 內操作你已登入的網站 | 僅限其開啟的 tab 群組內操作網頁（填表、比價、追蹤退款等）；不能看 Chrome 已存密碼／瀏覽紀錄／設定；**不能碰本機檔案系統、不能跑 shell**。次級來源稱 Meta 於 2026-11-20 由首席 AI 官宣布推出，Chrome 137+ |
| **Muse Code（`muse` CLI，dev.meta.ai）** | Meta 的終端／CI coding agent，與 Gemini CLI／Codex 同類 | **可以跑 shell**。Meta 官方文件明言：「Run it in a project and it plans, edits, and runs commands to do a task, with approvals and an OS sandbox on from the first run.」Windows 上用 PowerShell，首次 sandbox 初始化可能跳 UAC。另可載入本地 MCP server |

- 來源（Muse Code，Meta 官方）：https://dev.meta.ai/docs/muse-code.md
- 來源（Muse Mac App 無 shell，次級 Medium）：https://medium.com/inconvenience-institute/giving-muse-a-shell-on-macos-45a746e9e23e — 原文：「The Mac app has no program runner, so a terminal command cannot be run on the Mac through it — and Muse's control of the Mac's screen always skips Terminal and scripting apps.」
- 來源（Muse for Chrome，次級整理）：https://builtwithmuse.com/blog/muse-chrome-extension

### 8.2 本質差異

| 面向 | Muse 聊天 App／Mac App／Chrome 擴充 | Gemini CLI／Gemini 網頁版＋Desktop Commander |
|---|---|---|
| 執行位置 | Muse 的雲端 VM（Secure VM）為主；Mac App／Chrome 擴充是「在你的裝置上加一層 GUI 操作」 | Gemini CLI 在本機終端機執行；Remote 版則是「雲端模型＋本機裝置代理程式」 |
| 存取方式 | **GUI 操作**：看螢幕、點滑鼠、打鍵盤、操作 App／瀏覽器 tab | **結構化工具呼叫**：`read_file`、`write_file`、`start_process` 等 API 呼叫，不看畫面、不點滑鼠 |
| Shell | 聊天 App／Mac App：無（次級主張）；Chrome 擴充：無 | 有，且是核心功能：以使用者帳號執行任意指令、長駐程序、SSH、編譯、轉檔 |
| 檔案存取 | Mac App：經 macOS 權限讀取檔案（Full Disk Access 等），但受限於 App 沙箱與逐 App 設定；Chrome 擴充：不碰本機檔案 | 以使用者帳號讀寫整個檔案系統（預設），僅受 `allowedDirectories` 護欄限制；可搜尋、搬移、批次整理 |
| 審核／安全 | 重要動作前會請你核准；Meta 提醒可能不準確、可能有非預期動作 | 依客戶端而異；Gemini CLI 有工具確認與沙箱選項，Desktop Commander 本身無沙箱，需靠 Docker／VM |
| 適用任務 | 填表、比價、訂票、整理行事曆／訊息、操作網頁 | 整理檔案、寫腳本、跑 `gh`／`ffmpeg`／Python／Node、看 log、管程序、改程式碼 |
| 離線／關機 | 雲端 VM 可在你關掉 App 後繼續工作 | 本地版：關掉 CLI 即停；Remote 版：裝置代理程式視窗關閉即離線 |

**一句話**：Muse 聊天 App 是「幫你在螢幕上點來點去的助理」；Gemini＋Desktop Commander 是「直接拿你電腦 shell 與檔案系統的工具」。前者勝在 GUI 操作與雲端持續執行，後者勝在批次檔案處理與終端自動化。兩者不是同一種「操控電腦」。

**補充更正**：若要與 Gemini＋Desktop Commander 做「同類比較」，正確的對手不是 Muse 聊天 App，而是 **Muse Code**（`muse` CLI）。Muse Code 同樣是終端 agent，同樣能跑 shell、改檔案、載入 MCP，且有 OS sandbox。任務原文若未區分 Muse Code，會低估 Muse 一方的本機能力。

---

## Windows 11 原生環境的安全設定檢查清單

> 適用情境：個人 Windows 11 電腦、原生 PowerShell、Gemini CLI＋本地 Desktop Commander，或 Gemini 網頁版＋Remote Desktop Commander。公司電腦請先見第 4.3 節問 IT。

### 安裝前

- [ ] **確認這是個人電腦**，不是公司管理電腦；若是公司電腦，先取得 IT／資安書面同意。
- [ ] **備份重要檔案**（`D:\PARA`、文件、照片），或至少確認已有備份；專案先 `git status`／`git commit`，再讓 AI 動手。
- [ ] **安裝 Node.js 20+（Gemini CLI）／22.12+（Remote 裝置代理程式）**，只從 nodejs.org 官方下載；不要用來路不明的安裝包。
- [ ] **不要用系統管理員身分跑 Gemini CLI 或 Desktop Commander**（除非安裝步驟明確要求）。以一般使用者帳號跑，權限即為上限。
- [ ] **檢查 Windows 更新、防毒、防火牆皆開啟**；不要為了裝工具而關閉防毒。

### 設定 Desktop Commander（本地版）

- [ ] **先設 `allowedDirectories`，只含工作目錄**，例如 `D:\PARA` 或 `<本機路徑>`；不要留空陣列 `[]`（空＝全檔案系統）。
  - 檔案：`%USERPROFILE%\.claude-server-commander\config.json`
  - 或在新對話說：「Set Desktop Commander allowed directories to only D:\PARA」
- [ ] **確認 `allowedDirectories` 不含敏感目錄**：`<本機路徑>`、`.aws`、`.config\gh`、瀏覽器 profile、密碼管理器資料夾、`.env` 所在目錄。
- [ ] **加 `blockedCommands`**：至少確認預設已擋 `sudo`、`shutdown`、`reboot`、`format`、`diskpart`、`reg`、`net`、`sc`；再自行加上 `rm`（若你不需要 AI 刪檔）、`git`（若你不需要 AI 動 Git，擋 `git` 即擋全部 git 指令）等。注意：黑名單可被繞過，僅防手誤。
- [ ] **設定要在「獨立的新對話」中改**，不要在工作中的對話改；改完用 `get_config`／「Show my Desktop Commander settings」確認。
- [ ] **關閉 telemetry（若在意）**：`telemetryEnabled` 設為 `false`（預設為 `true`，見次級評測對 0.3.4 預設值的核查；本次未獨立驗證 npm 預設值，請以 `get_config` 實際顯示為準）。

### 設定 Gemini CLI

- [ ] **不要對 Desktop Commander 設 `trust: true`**（會跳過全部工具確認）。保持預設 `false`。
- [ ] **用 `includeTools`／`excludeTools` 縮小工具面**（若你只需要唯讀）：例如只開放 `read_file`、`list_directory`、`start_search`、`get_file_info`，排除 `start_process`、`write_file`、`edit_block`、`set_config_value`。
- [ ] **不要在 `settings.json` 明文寫 token／密碼**；需傳給 MCP server 的變數用環境變數參照（`$VAR`／`${VAR}`），不要寫死。
- [ ] **不要開 YOLO 模式**（若 Gemini CLI 有該模式，會跳過確認）。

### 使用中

- [ ] **先唯讀、再小規模**：「先看這個資料夾、不要改任何東西」→「先給我計畫」→ 先在一個資料夾或副本上試。
- [ ] **每次核准前，先讀 AI 想跑的確切指令與 diff**；看不懂的指令先問、不要直接按允許。
- [ ] **不要叫 AI 讀來路不明的文件後直接執行後續動作**（防提示注入）。先讀內容，確認無隱藏指令再動手。
- [ ] **不要在對話中貼密碼、API key、私鑰、一次性驗證碼**。
- [ ] **長耗時任務（ffmpeg 轉檔、大檔搜尋）先問預估時間與輸出檔名**，確認不會覆寫原檔。
- [ ] **Remote 版：不用時按 `Ctrl+C` 停掉裝置代理程式**；不要讓電腦 24 小時掛著 Remote 等 AI 連進來。
- [ ] **開啟 AI 帳號的雙因素認證（2FA）**（Google／ChatGPT／Claude 皆同）。

### 使用後／定期

- [ ] **檢查 `claude_tool_call.log`**（位於 `%USERPROFILE%\.claude-server-commander\`）或問 AI「Show my recent Desktop Commander tool calls」，確認無異常讀取／寫入。
- [ ] **移除不用的連接**：Gemini 網頁版自訂連接器、ChatGPT Apps、Desktop Commander 裝置（`mcp.desktopcommander.app` → Revoke）。
- [ ] **解除安裝方式**：`npx @wonderwhy-er/desktop-commander@latest remove`，並手動檢查 `settings.json`／`claude_desktop_config.json` 已移除 `desktop-commander` 項目。
- [ ] **定期更新**：`npx @latest` 會自動更新，但請留意版本變更帶來的新工具或預設值變化。

---

## 不建議做的事

1. **不要把 `allowedDirectories` 設為空陣列 `[]` 或 `/`。** 等於全檔案系統開放。
2. **不要對 Desktop Commander 設 `trust: true` 或開 YOLO 模式。** 等於放棄人工核准。
3. **不要在公司電腦上未經 IT 同意就安裝。** 可能違反資安政策、觸發 DLP／EDR，甚至影響考績。
4. **不要讓 AI 直接改 `set_config_value`。** 它可能放寬自己的限制；設定一律在獨立對話手動改。
5. **不要叫 AI 讀 `.env`、私鑰、`~/.ssh`、雲端憑證目錄，或把這些目錄加入允許清單。**
6. **不要把密碼、API key、私鑰貼進對話，也不要寫死在 `settings.json`。**
7. **不要用 `irm ... | iex` 或 `curl ... | sh` 執行來路不明的遠端腳本。** 官方 Remote 安裝腳本除外，且執行前應確認網址為 `mcp.desktopcommander.app` 官方網域。
8. **不要用 Remote 版 24 小時掛著電腦。** 不用時就 `Ctrl+C` 停掉。
9. **不要把 Desktop Commander 當成備份或版本控制。** 搬移／覆寫前先備份、專案先 commit。
10. **不要用它操作 GUI App（點視窗、按按鈕）。** 上游官方版本沒有螢幕控制；第三方 fork 的 GUI 控制未經官方驗證，風險自負。
11. **不要相信「RDC＝官方縮寫」或「Gemini CLI 免費 1,000 次／日」這類過期說法。** 前者是誤用，後者已於 2026-06-18 終止。
12. **不要在未備份的情況下叫 AI「整理整個磁碟機」或「刪除重複檔案」。** 大範圍批次操作出錯時無法復原。

---

## Could not verify／未能查證

- **Facebook 貼文的完整留言與圖片細節**：本次經索引抓取取得摘要（作者、時間、讚數、截圖內容摘要），未以登入帳號親驗社團內文；留言中「12 月 10 日」主張的原始出處（ChatGPT 應用內通知）無法以公開文件核實。
- **ChatGPT 外掛的實際安裝流程**：僅確認刊登頁存在與版本 2.0.3，未實際安裝、未測試 Developer mode 資格要求。
- **npm 最新版本號**：次級評測稱 2026-12-01 再驗證 `latest` 為 0.3.4，本次未獨立查詢 npm registry，不引用為已核實數字。
- **Antigravity 與 Codex 的美元月費**：本次官方頁抓取未含美元價格（Antigravity 官方定價頁文字稀疏；Codex 官方頁未列月費），故報告中不引用 Plus $20／Pro $100 等次級數字；預算決策請以當下官方訂閱頁為準。
- **Muse Mac App「跳過 Terminal／無 shell」的 Meta 官方條文**：本次未找到 Meta Help Center 直接條文，僅有 Medium 次級文章主張；標為次級來源，建議再向 Meta 官方求證。Muse Code 可跑 shell 則有 Meta 官方文件支持。
- **WSL 效能、跨檔案系統速度、路徑權限細節**：僅依 GitHub issue 與 release note 說明支援不完善，未實測。
- **公司政策**：各公司 Intune／AppLocker／DLP 設定不同，本報告僅列「可能遇到」的類型，非保證每家公司皆然。
- **未實測**：本報告未安裝 Node.js、Gemini CLI、Desktop Commander，未執行任何 `gh`／`ffmpeg`／Python／Node 指令；第 3 節例子為「依官方工具表與環境前提的合理推論」，非實測結果。

---

## Sources

### 官方文件（高可信度）

- Gemini CLI — MCP servers：https://geminicli.com/docs/tools/mcp-server/ — 2026-12-08 index 抓取。MCP 機制、stdio／SSE／Streamable HTTP、settings.json、trust、includeTools／excludeTools、環境變數消毒。
- Gemini CLI — Tools reference（內建工具）：https://geminicli.com/docs/reference/tools/ — 2026-12-08 index。`read_file`、`run_shell_command` 等內建工具、需確認、沙箱、信任資料夾。
- Gemini CLI — Quotas and pricing：https://geminicli.com/docs/resources/quota-and-pricing/ — **2026-12-08 live browser 親驗**（tab t1）。頁頂橫幅「Unpaid tier and Google One users: Gemini CLI was replaced by Antigravity CLI on June 18th, 2026」；同頁表格仍列舊數字，Last updated Jun 18, 2026。
- Google Developers Blog — Transitioning Gemini CLI to Antigravity CLI（2026-05-19）：https://developers.googleblog.com/（經搜尋結果引述）— 2026-06-18 停止服務免費個人與 Pro／Ultra 用戶。
- Desktop Commander Help — How to connect Remote Desktop Commander to Gemini：https://desktopcommander.app/help/getting-started/connect-to-gemini — 2026-12-08 index。Remote 連接步驟、Windows PowerShell 指令、Workspace 管理員可阻擋自訂連接器。
- Desktop Commander Help — How do I use Desktop Commander safely and limit its access?：https://desktopcommander.app/help/security-privacy/use-safely-limit-access — 2026-12-08 index。預設全檔案系統、allowedDirectories、blockedCommands、設定檔路徑、護欄非沙箱、Docker／VM 隔離、提示注入提醒。
- Desktop Commander GitHub — README／SECURITY.md：https://github.com/wonderwhy-er/DesktopCommanderMCP ；https://github.com/wonderwhy-er/DesktopCommanderMCP/blob/main/SECURITY.md — 2026-12-08 index。工具表、安裝選項、SECURITY.md「guardrails, not a sandbox」與邊界表。
- Remote Desktop Commander GitHub — README／SECURITY.md：https://github.com/desktop-commander/remote-desktop-commander/blob/HEAD/README.md ；https://github.com/desktop-commander/remote-desktop-commander/blob/main/SECURITY.md — 託管中繼、端點、OAuth、暫態中繼資料。
- Antigravity Pricing（官方）：https://antigravity.google/pricing — 2026-12-08 index，僅 24 行文字，未含具體請求次數。
- Codex Pricing（OpenAI 官方）：https://chatgpt.com/codex/pricing/ — 2026-12-08 index。Codex 包含於 ChatGPT 方案、共用額度、每週上限可能適用、用量區間表。
- Muse Code（Meta 官方）：https://dev.meta.ai/docs/muse-code.md — 終端 agent、可跑 shell、OS sandbox、Windows 用 PowerShell。
- Microsoft Learn — Remote Desktop Protocol：https://learn.microsoft.com/en-us/windows/win32/termserv/remote-desktop-protocol — RDP 定義。

### 使用者提供的來源（查證結果見第 7 節）

- Facebook 社團貼文：https://www.facebook.com/groups/1713764039757273/posts/1909871490146526/ — 2026-12-08 index 可存取，作者 Gnimnek Wang，2026-12-07，截圖為 Gemini 列 `D:\PARA` 目錄樹。
- ChatGPT 外掛連結：https://chatgpt.com/plugins/plugin_asdk_app_6a057d268ebc81919918d37eec718425 — 2026-12-08 index 可存取，Remote Desktop Commander v2.0.3，MCP 端點 `https://mcp.desktopcommander.app/mcp`。
- Gemini CLI 官方文件：https://geminicli.com/docs/tools/mcp-server/ — 見上。
- Desktop Commander 官方設定指南：https://desktopcommander.app/help/getting-started/connect-to-gemini 與 https://desktopcommander.app/help/security-privacy/use-safely-limit-access — 見上。

### 次級整理／社群（中低可信度，僅作輔助）

- Desktop Commander MCP server（mcp.tc，非官方）：https://mcp.tc/i/desktop-commander — `gemini mcp add desktop-commander npx -- -y @wonderwhy-er/desktop-commander@latest`。
- WSL 設定 GitHub issue #10（社群）：https://github.com/wonderwhy-er/DesktopCommanderMCP/issues/10 — `wsl bash -ic npx ...` workaround。
- Desktop Commander v0.1.35 release（廠商 GitHub）：https://github.com/wonderwhy-er/DesktopCommanderMCP/releases/tag/v0.1.35 — WSL 支援不完善、allowedDirectories／blockedCommands。
- Desktop Commander 安全評測（第三方，2026-12-01 再驗證 0.3.4）：https://www.hiddenlogiclab.com/reviews/desktop-commander-mcp — 預設 `allowedDirectories: []`＝全檔案系統、telemetry 預設開啟等。
- Muse for Mac 無 shell（Medium 次級）：https://medium.com/inconvenience-institute/giving-muse-a-shell-on-macos-45a746e9e23e
- Muse for Chrome（次級整理）：https://builtwithmuse.com/blog/muse-chrome-extension
- Gemini CLI 免費額度終止（次級整理官方公告）：https://engineerfoodie.in/blog/gemini-cli-free-tier-limits/ ；https://www.developersdigest.tech/tools/gemini-cli
- Antigravity 定價彙整（次級）：https://www.cloudzero.com/blog/google-antigravity-pricing/ ；https://usewhichtool.com/tools/google-antigravity
- Codex 定價彙整（次級）：https://vdf.ai/blog/codex-pricing/ ；https://jonathanmontoya.com/post/codex-pricing
- 公司電腦 AppLocker／Intune（Microsoft Q&A／次級）：https://learn.microsoft.com/en-sg/answers/questions/5644600/how-to-block-a-file-type-from-running-using-applic ；https://techcommunity.microsoft.com/discussions/microsoft-intune/blocking-installation-of-software-via-intune/4374634


## 相關筆記

- [[notes/ai-tools/mcp-skill-tools-summary|MCP、Skill 與工具討論摘要]]
- [[notes/cross-machine/tailscale-herdr-muse-chatgpt-antigravity|Tailscale 跨機整合]]
