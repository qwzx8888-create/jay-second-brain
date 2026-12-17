---
title: MCP、Skill 與工具討論摘要：已完成、未完待續與萃取知識
type: synthesis
aliases: []
categories: [ai-tools, mcp, skills]
sources: []
status: draft
stale_after: 2027-03-12
lang: zh-TW
created: 2026-12-12
updated: 2026-12-17
---

> 來源說明：原創討論摘要；工具來源連結見內文各節，未逐條登記，待補。
# MCP、Skill 與工具討論摘要：已完成、未完待續與萃取知識

> ⚠️ 待重寫（2026-12-17 P0 止血，status 改 draft）：本頁原為個人環境盤點摘要，含已連服務清單、私人電腦環境與遠端控制能力細節，組合起來會暴露私人環境地圖。止血版已移除該等細節、改為通用說明；重寫完成前不作現況依據，工具現況以各官方文件與當下實測為準。

日期：2026-12-12。來源是 MCP、Skill 與工具專門副聊天室 2026-12-10 到 2026-12-12 的討論與實測。所有結論都經過實測或開原文核對，未實測的明確標示。

## 已完成

### 雲端能力盤點（方法，2026-12-11）

- 盤點方法：分別清點系統 SKILL、可用連接器與本機工具數量，並區分「已連接／可連接未連接／地區受限」三態；個別帳號已連哪些服務屬私人環境資訊，不在本頁列清單。
- 名稱含 mcp 的連接器逐一實測的結論類型：部分地區受限不可用、部分未連接需授權、部分可能耗點數；使用前查當下連接狀態與地區支援，不引用舊盤點數字。

### 六個 repo 與五個 skill 的研究，2026-12-11

- Agent-Reach：對雲端一般搜尋幫助有限，價值在本機端的影音字幕與社群站內搜尋。評估排序是影音字幕大於論壇搜尋大於社群搜尋；已有官方連接器的平台優先用官方連接器。
- muse-grok-x-search：原版用 Grok Build CLI，需要付費 SuperGrok 或 X Premium，Grok Build 2.x 會弄壞 X 搜尋、必須鎖 1.x。網頁版變體已實測成功，見下。
- Scrapling：Python 擷取框架，Fetcher、StealthyFetcher、Spider，並提供 MCP 工具。本機實測成功，見下。
- github-mcp-server：GitHub 官方。若環境已內建同一個伺服器，不用另外裝；注意連接器的 App 權限可能比上游工具集窄（例如建 repo 可能回 403），缺的功能改走其他真實路徑。
- CUAWright：Microsoft Research，code is action，Playwright 腳本。本機實測成功，見下。
- gbrain：Markdown 加 typed graph 的共享記憶層，平台支援以官方文件為準（原評估時 Windows 未列），原生 MCP 支援未確認，列為之後候選。
- gskills：SKILL.md 工作流程目錄加路由器，本地安裝會改 harness 設定，雲端環境不能直接裝，定位是參考書，挑自包含的範例輕量改寫。
- SkillOps 三件套加兩個 web skill：creator 做、evolution 學失敗、optimizer 有評分資料才決定採納或回退。

### 26 領雲端自訂 SKILL，2026-12-11 到 2026-12-12

- 第一批五領：skill_creator_advanced、skill_evolution、skill_optimizer、web_search_strategy、web_access_advanced。
- 第六領 grok_x_search_web：用 Grok 網頁版搜 X，實測可找到目標貼文，再回 x.com 核對原文。
- gskills 第一批六領：skill_author、skill_promise_audit、skill_security_audit、fact_check、citation_gate、report_quality_gate。
- gskills 第二批十二領：cross_modal_eval、research_compendium、academic_verify、live_state_check、tool_loop_breaker、tweet_media_analysis、last30days_pulse、automate_workflow、cronify、cron_doctor、code_pr、readme_craft。
- 本機實測後新增兩領：scrapling_private_fetch、cuawright_web_task。
- 全部輕量改寫成目標格式，觸發搜尋驗證排頭前，並以 skill_promise_audit 與 skill_security_audit 兩道門檻驗過。
- SKILL 相關六領是一循環：skill_creator_advanced 做、skill_author 拆、skill_promise_audit 與 skill_security_audit 驗門檻、skill_evolution 學失敗、skill_optimizer 有評分資料才決定採納或回退，再回到 creator。

### 遠端本機工具與擷取試驗（通用結論，2026-12-12）

- 遠端控制類 MCP 連接器：接入前先確認傳輸方式、授權範圍與工具清單，高風險工具應在用戶端擋下不給呼叫；個別裝置、帳號與工具數量屬私人環境資訊，不在本頁記錄。
- 本機環境先盤點再安裝：先確認既有 runtime（Python／Node／套件管理器）與執行原則限制，缺的用免管理員方式補；已裝工具不搬位，venv 搬位路徑會壞。
- Scrapling 類擷取：一般 Fetcher 可能被 Cloudflare 等挑戰擋下（403），stealth 模式可過關但耗時較長；只用於公開頁面，不用於需登入頁面或大量爬取。
- CUAWright 類固定流程：以 Playwright 腳本重跑固定多步流程，保留截圖、動作記錄與 final script 作證據；不用於登入或付款流程。
- 共用基礎（瀏覽器 runtime、語言 runtime 與快取）先檢查已裝的、不要重裝；位置與容量屬私人環境細節，不公開記錄。

## 未完待續（通用化）

- 若干工具試點（社群搜尋、共享記憶層等）未決定前不要自行安裝或登入；付費與帳號問題先決定再試。
- 目錄型 skill 集合的後續批次只列參考，沒有新指示不要做。
- 未授權的 MCP 連接器需要帳號持有者授權，可能耗點數者先確認成本。
- 新 SKILL 的實戰驗證未完：evolution 等失敗證據、optimizer 等評分與 held-out 資料。沒有配對 held-out 證據，不要宣稱改進。

## 萃取知識

- 方法只做成筆記不夠。沒有雲端自訂 SKILL，Muse 不會穩定在正確時機觸發，等於白做工。description 就是觸發器：一句話講結果與何時用，含使用者語言的觸發詞，尾加 Do not use 排除。
- 第三方 skill 不要整包搬。輕量改寫成 Muse 格式，本地腳本、GBrain 寫法、API key 方法都不搬，工具對應到 Muse 的 browser.search、browser.open、browser.browse、subagent.spawn 與連接器。
- 上架前兩道門檻：skill_promise_audit 查承諾有沒有兌現，skill_security_audit 掃機密、外洩、遠端執行、隱藏字元。靜態掃描乾淨不代表絕對安全，執行行為要另外觀察。
- 驗證規則不變：AI 網頁回答要列來源連結，Muse 開原文確認後才寫入第二大腦。投票不能決定真相，免費版會胡說。
- 遠端本機工具的授權原則：檔案、終端機、程序、設定層級控制不是遠端桌面 GUI；寫入、刪除、安裝、改設定要在授權範圍內，高風險操作先列計畫等確認，長指令等結果、不要重試同一領指令。
- 共用基礎不要搬位：語言 runtime 與瀏覽器 runtime 是之後所有本機工具的共用基礎，venv 搬位路徑會壞，新工具先檢查已裝的、不要重裝；位置細節只記私人區。
- 連接器限制不是藉口：某條路被權限擋下，就換一條真實的路。工具不行就換路，查不到就如實標示。


## 相關筆記

- [[notes/ai-tools/skillops-suite-comparison|SkillOps 三技能對照表]]
- [[notes/ai-tools/desktop-commander-mcp-gemini|Desktop Commander + MCP]]
- [[guides/ai-github-handbook|AI 與人協作 GitHub 指導手冊]]
- [[guides/taigi-production/analysis|Taigi Production 解析]]
