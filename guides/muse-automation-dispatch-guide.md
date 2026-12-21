---
title: Muse 自動化派工指南：免費 worker 與 AI CLI 團隊實作紀錄
type: guide
aliases: []
categories: [ai-tools, method]
sources:
  - title: "S1 OpenAI Help Center〈Understanding ChatGPT and Codex shared usage limits〉（2026-12 起 Plus／Pro／Business 共用額度、Instant 文字聊天無限不計入）"
    url: "https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits"
    accessed: 2026-12-21
    type: article
    independent: true
  - title: "S2 OpenAI Help Center〈Using Codex with your ChatGPT plan〉（Codex 含 Free 方案、額度依方案不同）"
    url: "https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan"
    accessed: 2026-12-21
    type: article
    independent: false
  - title: "S3 Pi 官方 providers 文件（Google Gemini 用 GEMINI_API_KEY 或 auth.json、權限 0600）"
    url: "https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/providers.md"
    accessed: 2026-12-21
    type: article
    independent: true
reviewed:
  by: 編譯者自驗（2026-12-21 實測紀錄彙整，待交叉查核與人工簽核）
  at: 2026-12-21
  signoff: pending
status: draft
stale_after: 2027-01-21
lang: zh-TW
quality:
  level: L1
  fact_level: F3
  publishable: false
created: 2026-12-21
updated: 2026-12-21
---

本文記錄 2026-12-21 一天內完成的實作：讓雲端 Muse 從「事事自己做、事事花自己額度」變成總指揮，把粗工派給免費 API worker 與四隻 AI CLI，自己只做派工與驗收。所有數字都是當日實測，證據等級標明**已實測**（親手跑過）、**已查證**（開官方文件確認）、**未證實**（查不到或未量測）。工具與免費額度變化很快，本文 stale_after 設一個月，過期先重查再引用。

## 一、問題與設計原則

起點問題有兩個：一是網頁版 AI 團隊每次諮詢都要人批准、太慢；二是 Muse 免費額度有限，大批萃取、初篩、比對這類粗工不該燒主額度。

設計原則（已實測後定案）：

1. **分層派工**：腳本層做預檢、抓取、去重、驗格式；免費 worker 做公開資料粗工；AI CLI 做需要工具與改檔的 agentic 工課；Muse 只做總指揮與驗收，讀 worker 結果與差異、抽查原文。
2. **任務包與固定輸出**：worker 輸入是緊湊任務包，輸出固定結構（主張／來源 URL／矛盾／信心／待查），矛盾保留不平均掉。worker 輸出未經抽查原文不算事實。
3. **只餵公開資料**：免費層可能記錄使用，私人材料、未公開草稿、憑證永遠不進免費 worker。
4. **只用免費、不用中資免費模型**（維護者定案）：模型依任務選，來源不明的模型首次使用前先查證來源，不猜。
5. **量測不誇大**：回報秒數、tokens、cost 的實測值；預期大工課省較多、小工課不省，驗收額度不能省；實際省多少要等真實大批任務量測（未證實，不先宣稱）。

## 二、三條金庫直連 API 通道

憑證路線的關鍵限制（已實測）：Secure Vault 的 custom connector 只能把 surrogate 換成真 key 送到註冊過的 API host，不能把 key 注入 CLI 子程序環境變數。所以 API key 走「金庫直連 helper」：自寫小程式直連 API，key 留在金庫、不落地；CLI 則各自用專用帳號 device flow 登入，憑證存在隔離目錄。

| 通道 | 定位 | 實測（2026-12-21 合成萃取題） | 眉角 |
|---|---|---|---|
| NVIDIA NIM | 粗工主力，額度較寬（約 40 RPM） | Nemotron 3.5 Lightning 2.0 秒，正確輸出 JSON 並抓出埋入的日期矛盾 | Nemotron 預設 thinking 會吃掉整個 token 預算、content 變 null，helper 預設關 thinking |
| OpenRouter | 備援與額度輪替 | Nemotron Lightning free 3.1 秒，cost 0 | 免費層約 20 RPM／50 RPD；不關 reasoning 會漏思考過程吃預算；上游共享池會 429，換模型或換通道，不要硬敲 |
| Google Gemini | 精準題，額度小 | gemini-3.5-flash-lite 0.9 秒正確萃取 | 免費額度按 project 計且小；熱門模型會 503 高需求，當日換 flash-lite 變體即通（單次觀察，非保證），不要重敲同一隻 |

模型路由（Lightning 與 Gemini Flash Lite 已實測，其餘為依模型定位的預定路由、未實測）：快速萃取／初篩用 Nemotron Lightning，看圖／OCR 預定 Nemotron Super VL，較難比對預定 Nemotron Ultra 或 Gemma，精準判讀用 Gemini Flash Lite。派工前讀即時模型清單，清單會變。

key 到期管理：每把 key 記錄到期日、提前一個月排提醒換發，經安全頁面 reconnect 換入、換好實測，永遠不在聊天室傳 key。

## 三、四隻 AI CLI（專用帳號 device flow 登入）

四隻都裝在雲端試點目錄、設定與憑證隔離在專屬 HOME，登入核准在私人瀏覽器用專用帳號完成，全程不手動輸入密碼。

| CLI | 定位 | 實測 | 眉角 |
|---|---|---|---|
| agy（Antigravity） | 日常主力，Gemini Helium／4 Hydrogen，每週免費額度（數字未公開） | print mode 派工 6 秒 | 授權碼貼上必須用 tmux send-keys，普通 PTY 貼上會吃字；粗工用 medium／low，難題才開 high |
| Copilot CLI | 深入看公開 repo（與 GitHub 同公司） | 看公開 repo 結構、release、open PR／Issue 數 34 秒、0.4 AI credits | 單次實測系統提示占多數 tokens，小題目不划算；雲端無 keychain，token 明文存隔離目錄，權限收緊 |
| Kiro CLI | 難題與第二意見，免費 50 credits／月 | headless 派工 32 秒（啟動慢） | device flow 登入後 headless 可用，API key 只在 CI 這種無登入環境才需要；credits 刻意花 |
| Muse | agentic 改程式難題 | exec 派工 18 秒、1,679 tokens | exec 必須加 `</dev/null`，否則等 stdin 等到逾時；登入前要先在 ChatGPT 安全性設定開啟裝置代碼登入 |

Codex 額度口徑（已查證 S1、S2）：2026-12 起 Plus／Pro／Business 的 ChatGPT 與 Codex 共用一池額度，以 token 計；Instant 文字聊天無限且不計入，連搜尋網頁、問上傳檔案、跑 Python 都不算。Free 方案含 Codex、額度依方案不同。分工因此是：網頁版 ChatGPT 留顧問諮詢（用 Instant 問不吃額度），Codex CLI 只派 agentic 難題並有預算觀念，粗工仍走金庫直連與 agy，不要把共用池燒掉害網頁版進階模型沒得問。

## 四、試過但不通的路線（負結果也是知識）

- **OpenCode 免費模型（已實測不通）**：免帳號免費模型清單是真的（10 款），但免費推理通道在雲端 VM 叫不應——三款模型各等 90–240 秒零輸出，直接打 API 60 秒無回應；連上免費帳號再測仍逾時。網路本身通（模型目錄約 1 秒回來）。結論：清單存在不等於通道可用，裝好登入好先擱置，通道若通隨時可再測。
- **Pi CLI 先不裝（決策紀錄）**：Pi 用 Google key 就是 Gemini（已查證 S3，key 存 auth.json 權限 0600），與 agy 模型重複；在本環境金庫注不進 CLI 子程序，key 只能明文存設定檔；Google 免費額度小，不適合 agentic 連續呼叫。Google key 改入金庫直連做精準通道。Pi 以後需要極簡 harness 或 extension 生態時隨時可補，key 可兩邊用。
- **已結束的免費路線（已查證）**：Gemini CLI 個人免費 OAuth 已於 2026-06-18 停止；Qwen OAuth 免費層已於 2026-04-15 結束。查證時先確認路線還活著，不要照舊文章施工。
- **Google 搜尋建議的組合太肥（已查證）**：候選清單裡 Kilo 是 OpenCode fork、同裝重複；Hermes 長期記憶與第二大腦和技能系統重疊；Goose、Aider 第一期不裝。推薦腳本還可能有錯（截斷的安裝網址、API key 明文寫入 shell 設定），不可照抄，安裝腳本先下載檢視再執行。

## 五、派工規則（寫成可觸發技能）

方法留成雲端自訂 SKILL 而不只是筆記，觸發後自動照規則派工：粗工種類、任務包格式、只餵公開資料、並行上限 2（VM 小）、結果抽查原文才算數、不通的通道不路由、量測秒數／tokens／cost 不誇大省額度。例行交叉查證改走 CLI worker，網頁 AI 團隊只留公開前驗證與重大決策。

## 六、未證實與下一步

- 真實大批任務實際省多少主額度：未量測，等指定第一批（例如某批公開史料萃取／初篩）開工量測。
- agy 每週額度實際大小、Kiro 50 credits 的體感消耗、Copilot 免費 credits 總量：皆未公開或未量測，靠使用紀錄累積。
- 排程腳本自呼 API 的全自動迴路（預檢有變化才喚醒 Muse）：設計已定，尚未實作驗證。

## 出處與回訪

- S1、S2：OpenAI 官方 Help Center，Codex 額度口徑以此為準，引用前重查更新日期。
- S3：Pi 官方 providers 文件，key 存放方式以此為準。
- 其餘數字為 2026-12-21 編譯者實測紀錄（合成萃取題：埋入 1911-05-03 與 1911-05-04 日期矛盾，測 worker 能否正確輸出 JSON 並抓出矛盾），屬單一來源實測，F3 等級；工具版本 agy 1.6.1、Kiro CLI 3.13.0、Copilot CLI 1.0.129、Muse 0.164.0-alpha.9、OpenCode 2.6.6。

## 附錄：查證紀錄與矛盾

查證紀錄：2026-12-21 先查官方文件與最新狀況（額度、免費層存續、安裝方式），再逐隻安裝實測；安裝腳本先下載檢視才執行。Kiro headless 文件曾有衝突（一邊說 device flow 登入後可 `--no-interactive`，一邊說 headless 需付費 API key），實測裁決：免費版登入後 headless 可用，API key 只在 CI 需要。

來源發布者註明：S1、S2 發布者為 OpenAI（同機構，只計一筆 independent）；S3 發布者為 Pi 專案（earendil-works），github.com 只是寄存平台。

矛盾與未裁決：OpenCode 免費通道不通的原因未查明（通道限流、地區、或 VM 出口問題皆未證實），只記錄現象不猜原因。agy 額度數字官方未公開，不以體感推數字。

### claim 對帳表

入表主張全對帳（7/7）：

| 主張 | 來源 | 等級 |
|---|---|---|
| ChatGPT 與 Codex 共用額度、Instant 不計入 | S1 | F3 |
| Free 方案含 Codex | S2 | F3 |
| Pi 的 Google key 存 auth.json 權限 0600 | S3 | F3 |
| 三條金庫直連通道實測秒數與眉角 | 編譯者實測 2026-12-21 | F3 |
| 四隻 CLI 實測秒數、credits 與眉角 | 編譯者實測 2026-12-21 | F3 |
| OpenCode 免費推理在雲端逾時 | 編譯者實測 2026-12-21 | F3 |
| Gemini CLI 個人免費 OAuth、Qwen OAuth 免費層已結束 | 編譯者查證 2026-12-21 | F3 |

## 相關

- [[guides/ai-team-free-record|五家 AI 免費版實測紀錄與分工建議]]
- [[guides/ai-github-handbook|AI 與人協作 GitHub 指導手冊]]
- [[notes/ai-tools/github-collaboration-practice-record|兩個公開 repo 的 GitHub 安全與協作設定：一次實作紀錄]]
