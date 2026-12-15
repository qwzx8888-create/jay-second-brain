---
title: MCP、Skill 與工具討論摘要：已完成、未完待續與萃取知識
type: synthesis
aliases: []
categories: [ai-tools, mcp, skills]
sources: []
status: active
stale_after: 2027-03-12
lang: zh-TW
created: 2026-12-12
updated: 2026-12-12
---

> 來源說明：原創討論摘要；工具來源連結見內文各節，未逐條登記，待補。
# MCP、Skill 與工具討論摘要：已完成、未完待續與萃取知識

日期：2026-12-12。來源是 MCP、Skill 與工具專門副聊天室 2026-12-10 到 2026-12-12 的討論與實測。所有結論都經過實測或開原文核對，未實測的明確標示。

## 已完成

### 雲端能力盤點，2026-12-11

- 系統 SKILL 57 個、連接器 343 個、skills.yaml 內 324 個（已連接 18 個、可連接未連接 306 個）、/opt/hatch/bin 內 387 個工具。
- 已連接 18 個：Gmail、Google Drive、Docs、Sheets、Slides、Forms、Calendar、Tasks、Notion、GitHub、Spotify、Facebook、Instagram、Instagram 訊息、Messenger、Meta 廣告、Threads、Threads 訊息。
- 名稱含 mcp 的 8 個連接器已實測：doordash_mcp、grab_mcp、rappi_mcp、shopback_mcp 地區受限、台灣不能用；gumroad_mcp、readwise_mcp、runway_mcp、vidiq_mcp 未連接、需授權，Runway 與 vidIQ 可能耗點數。

### 六個 repo 與五個 skill 的研究，2026-12-11

- Agent-Reach：對 Muse 雲端一般搜尋幫助有限，價值在私人電腦的 YouTube 字幕、Reddit、X 站內搜尋。評估重點放在 YouTube 字幕、Reddit、Twitter/X、Facebook、Instagram 站內搜尋，排序是 YouTube 字幕大於 Reddit 大於 Twitter/X，Facebook 與 Instagram 已有官方連接器。
- muse-grok-x-search：原版用 Grok Build CLI，需要付費 SuperGrok 或 X Premium，Grok Build 2.x 會弄壞 X 搜尋、必須鎖 1.x。網頁版變體已實測成功，見下。
- Scrapling：Python 擷取框架，Fetcher、StealthyFetcher、Spider，MCP 17 工具。私人電腦實測成功，見下。
- github-mcp-server：GitHub 官方，Muse 已經在用同一個伺服器，不用另外裝。create_repository 上游存在，但 Muse 連接器因 App 權限回 403，開新 repo 要用私人電腦 Chrome。
- CUAWright：Microsoft Research，code is action，Playwright 腳本。私人電腦實測成功，見下。
- gbrain：Markdown 加 typed graph 的共享記憶層，需要 macOS 或 Linux 加 Bun，Windows 未列，Muse 原生 MCP 未確認，列為之後候選。
- gskills：174 領 SKILL.md 工作流程目錄加路由器，本地安裝會改 harness 設定，Muse 雲端不能直接裝，定位是參考書，挑自包含的範例輕量改寫。
- Allan Yiin SkillOps 三件套加兩個 web skill：creator 做、evolution 學失敗、optimizer 有評分資料才決定採納或回退。精簡對照表已寫入第二大腦第 9 項，公開 repo v1.3.1。

### 26 領雲端自訂 SKILL，2026-12-11 到 2026-12-12

- 第一批五領：skill_creator_advanced、skill_evolution、skill_optimizer、web_search_strategy、web_access_advanced。
- 第六領 grok_x_search_web：私人電腦 Chrome 用 Grok 網頁版免費帳號搜 X，實測找到 @zm8bm 貼文、無付費牆，再回 x.com 核對原文。
- gskills 第一批六領：skill_author、skill_promise_audit、skill_security_audit、fact_check、citation_gate、report_quality_gate。
- gskills 第二批十二領：cross_modal_eval、research_compendium、academic_verify、live_state_check、tool_loop_breaker、tweet_media_analysis、last30days_pulse、automate_workflow、cronify、cron_doctor、code_pr、readme_craft。
- 私人電腦實測後新增兩領：scrapling_private_fetch、cuawright_web_task。
- 全部輕量改寫成 Muse 格式，include_in_prompt true，觸發搜尋驗證排頭前，skill_promise_audit 與 skill_security_audit 驗過，帳本在 custom-skills 的 skill-promise-audit-ledger.md。修過三處散文問題：skill_author 的 composes 欄位、last30days_pulse 把 skill 寫成工具、cross_modal_eval 付費與免費詞含糊。
- SKILL 相關六領是一循環：skill_creator_advanced 做、skill_author 拆、skill_promise_audit 與 skill_security_audit 驗門檻、skill_evolution 學失敗、skill_optimizer 有評分資料才決定採納或回退，再回到 creator。

### Desktop Commander Remote 與私人電腦試驗，2026-12-12

- 新增自訂連接器 custom.desktop-commander-remote，Streamable HTTP，OAuth mcp:tools，每次請求送 User-Agent MuseAgent。實測 list-tools 36 領、who_am_i 與 list_devices 攏有回應，本機裝置 Online。三領工具在用戶端擋下不給呼叫。
- 私人電腦環境：無真正的 Python（python 只是 WindowsApps 佔位程式）、無 py、無 git。node v22.23.5、winget v1.30.320、uv 0.13.13 可用，uv 能自己下載 CPython 3.12.16 起 venv、免管理員。npm.ps1 被執行原則擋、要用 npm.cmd，Expand-Archive 無法自動載入、解壓 zip 用 tar -xf。
- Scrapling 0.5.3 裝在 <本機路徑> MB。基準頁面 Fetcher 狀態 200、10 條名言。Cloudflare 挑戰頁面 Fetcher 被擋 403，StealthyFetcher 狀態 200、34.8 秒過關。
- CUAWright 0.2.0 裝在 <本機路徑> MB。用 cuawright-web skill 路、免 API key，Wikipedia 搜尋 Taiwan 固定流程 run_3 成功，截圖、動作記錄、final_script.py 齊全，腳本可重跑。
- 共用基礎先不搬位、只記錄：Playwright 瀏覽器在 <本機路徑> MB。uv Python 在 <本機路徑> MB。uv 快取在 <本機路徑> MB，可能含先前 uv 用過的物件。遠端額度由 100% 用到剩 99%。

## 未完待續

- Agent-Reach 試點未決定：YouTube 字幕加 Reddit 試點、或只試 YouTube，使用者還沒回答，不要自行安裝或登入。
- muse-grok-x-search CLI 版未試：要先決定付費與 X 帳號，網頁版變體已夠用，CLI 付費與鎖 1.x 限制仍在。
- gbrain 試點未決定：要先解決 Windows 缺口（WSL、Linux、Mac 或 gbrain.io），驗證 Muse 持久路徑與原生 MCP，先用公開第二大腦 Markdown 副本試。
- gskills 第三批未做：documents、hardware、legal、comedy、video、events、需要 GBrain 的、付費 API 的，排序時列為只參考，沒有新指示不要做。
- 未連接的 MCP 連接器未授權：gumroad_mcp、readwise_mcp、runway_mcp、vidiq_mcp，需要使用者授權，Runway 與 vidIQ 可能耗點數。
- 五家 AI 免費版精通指南 Level 4 四項缺口與 Level 5，在專門副聊天室進行，不在這裡處理。
- 新 SKILL 的實戰驗證未完：skill_creator_advanced 下一領新 skill 時實測、skill_evolution 等失敗證據、skill_optimizer 等評分與 held-out 資料。沒有配對 held-out 證據，不要宣稱改進。

## 萃取知識

- 方法只做成筆記不夠。沒有雲端自訂 SKILL，Muse 不會穩定在正確時機觸發，等於白做工。description 就是觸發器：一句話講結果與何時用，含使用者語言的觸發詞，尾加 Do not use 排除。
- 第三方 skill 不要整包搬。輕量改寫成 Muse 格式，本地腳本、GBrain 寫法、API key 方法都不搬，工具對應到 Muse 的 browser.search、browser.open、browser.browse、subagent.spawn 與連接器。
- 上架前兩道門檻：skill_promise_audit 查承諾有沒有兌現，skill_security_audit 掃機密、外洩、遠端執行、隱藏字元。靜態掃描乾淨不代表絕對安全，執行行為要另外觀察。
- 驗證規則不變：AI 網頁回答要列來源連結，Muse 開原文確認後才寫入第二大腦。投票不能決定真相，免費版會胡說。
- 私人電腦是 Muse 的手：Desktop Commander Remote 做檔案、終端機、程序、設定層級控制，不是遠端桌面 GUI。寫入、刪除、安裝、改設定要在使用者授權範圍內，長指令用 call_id 或 PID 等結果、不要重試同一領指令。
- 共用基礎要記錄位置、不要搬位：uv 與 Playwright 是之後所有私人電腦工具的共用基礎，venv 搬位路徑會壞，新工具先檢查已裝的、不要重裝。
- 連接器限制不是藉口：GitHub 連接器不能建 repo，就用私人電腦 Chrome 建。工具不行就換一條真實的路，查不到就如實標示。


## 相關筆記

- [[notes/ai-tools/skillops-suite-comparison|SkillOps 三技能對照表]]
- [[notes/ai-tools/desktop-commander-mcp-gemini|Desktop Commander + MCP]]
- [[guides/ai-github-handbook|AI 與人協作 GitHub 指導手冊]]
- [[guides/taigi-production/analysis|Taigi Production 解析]]
