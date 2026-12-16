# 第二大腦 SCHEMA

- 生效：2026-12-12（v1.5.0）；2026-12-16 修訂（v2.4.0）：categories 詞彙表、sources 物件格式與留言遮名、私人佇列交接、版本一致性檢查；2026-12-16 再修訂（v2.4.1）：map_entries 詞彙表 v1、決策紀錄文字清理
- 依據：第二大腦長久架構研究（2026-12-12）與 AI 團隊諮詢（Claude、ChatGPT 獨立回答，Gemini 審查）；使用者 於 2026-12-12 拍板：不搬資料夾、加 aliases、舊頁現在分批補、內容授權 CC BY-SA 4.0、33 條 wikilinks 寫入。
- 適用對象：Muse、AI 網頁團隊、未來的 CLI 團隊與 DESKTOP APP。任何 agent 寫入第二大腦前先讀本檔與 index.md。

## 設計原則

1. **不搬家、不改資料夾**：現有 `guides/`、`notes/` 兩層 PARA 結構保留；來源交接走私人佇列，不在公開 repo 建 inbox。架構升級只加兩樣：每頁 frontmatter、wikilinks。不可逆的是格式與連結，不是資料夾名稱；搬資料夾只會斷引用、製造無謂 diff。
2. **真相層只有一個**：純 Markdown + git（本 repo）是唯一知識真相。Notion 是索引鏡像、NotebookLM 是查詢鏡像，同步方向固定 GitHub → 兩邊，不反向回寫。index.md 裡「本體仍是 NotebookLM、三邊是同一份內容」的舊說法，落實時一併改掉。
3. **欄位寧少勿多**：frontmatter 只定最小集。沒有欄位比欄位填假資料好；填不了留空或標待查，不准編。
4. **原始來源與編譯知識分開**：原文、連結、擷取日期是證據，不改寫；wiki 頁是經查核的整理，可以重建。版權全文與私人材料不進公開 repo，只登記來源與查核後的知識頁。
5. **衍生層可丟棄**：圖譜、向量、關鍵字索引（gbrain 等）是快取，永遠不回寫真相層；推論邊必須標 INFERRED，不得冒充事實邊。

## 分層與目錄對應

| 層 | 位置 | 規則 |
|---|---|---|
| L0 原始來源 | 私人佇列交接、頁內 sources 登記；大檔與版權全文在私人區 | 不可變、只登記不改寫 |
| L1 攝入轉檔 | MarkItDown 轉 Markdown、yt-dlp/ASR 轉逐字稿（既有分工） | 工具可換，產物可重轉；只用離線內建轉換，不碰付費雲端路 |
| L2 編譯知識 | `guides/`、`notes/` | 唯一真相，frontmatter + wikilinks + 來源追溯 |
| L3 索引/圖譜 | repo 外衍生區（gbrain 試點等） | 可丟棄重建，不回寫 |
| LM Agent 記憶 | Muse 記憶等，物理分離 | 只經查核晉升閘門進 L2 |
| L4 輸出產品 | 未來遊戲/教學/多媒體、Notion/NotebookLM 鏡像 | 只讀 L2，輸出標來源頁與版本 |

## 每頁 frontmatter 最小集

```yaml
---
title: 頁面標題
type: concept        # 受控詞彙：entity | concept | source | synthesis | comparison | query | method | guide
aliases: []          # 只收有來源的確認別名/書寫變體（台語異名）；AI 不得自動生成；同音異義/腔口/詞義差不放這裡
categories: [taigi, taiwan-history]   # 領域分類，受控詞彙；與資料夾（工作流程）分工，不開新資料夾
sources:             # 必填；原創/待查標 sources: [] 並在內文說明；外部來源另記授權狀態
  - title: 原文標題
    url: https://example.org/original
    accessed: 2026-12-12
    type: article   # article | book | archive | video | audio | dataset | other
reviewed:            # 非布林；未審留空，不准填假日期
  by: Muse           # Muse | 使用者 | AI 團隊交叉查核（寫明哪幾家）
  at: 2026-12-12
status: active       # active | draft | superseded | retired
stale_after: 2027-06-12   # 只給快變事實（價格、版本、額度）；timeless 知識省略，不全填
lang: zh-TW          # BCP 47：zh-TW 台灣華語 | nan-TW 台灣台語 | hak-TW 台灣客語 | en；Hanlo 是書寫策略，另在內文或 categories 註明
created: 2026-12-12  # 自動產生，不手填
updated: 2026-12-12  # 由腳本/git 更新，不手填
---
```

規則：

- 主張就近附來源連結；AI 回答列來源、開原文確認後才寫入（既有硬規則不變）。不用投票決定真相。
- 矛盾不投票、不自動調和：頁內並列矛盾與各自來源，舊說法標 `status: superseded` 並連到新頁，不直接刪。
- 快變事實只存「指標 + as-of 日期」，不寫成永恆事實。
- `reviewed.at` 是「最後一次開原文確認」的日期，不是寫作日期；沒開過原文就留空。不加 confidence 欄位（無校準的數字是假精確）。
- 檔名用穩定 slug、全庫唯一；標題放 frontmatter。POJ 聲調符號全庫統一 Unicode NFC；注意中文檔名、空白、全形與大小寫在跨 OS 的不一致。
- 台語文頁面 `lang: nan-TW`（BCP 47），Hanlo 是書寫策略，在 categories 或內文註明，走 Eng→Taigi Hanlo（POJ）規則；台灣文化等一般筆記預設台灣正體字 `lang: zh-TW`，台語文頁面才用漢羅；分析討論頁用台灣正體字，兩種模式分開，不混寫。

## categories 受控詞彙表（2026-12-16 公布）

categories 只用下表詞彙，兼具多列；與資料夾分工，不因分類拆資料夾。新詞彙先在本表登記（同一 PR 提案、維護者同意）才可使用，不自由填寫、不用近義詞。

| 群組 | 詞彙 | 說明 |
|---|---|---|
| 台灣 | `taiwan-history`、`taiwan-culture`、`taiwan-literature`、`taiwan-art` | 歷史事件人物地名考證／語言信仰當代文化／文學／藝術；筆記同放 `notes/taiwan-culture/`，兼具多列 |
| 台語 | `taigi`、`taigi-production` | 台語文與台語文生產方法 |
| AI 與工具 | `ai-tools`、`ai-tech`、`ai-cli`、`mcp`、`skills`、`github`、`guide`、`method` | AI 工具解析／AI 科技／AI-CLI 團隊／協定與技能／手冊與方法 |
| 工具個案 | `fcc`、`herdr`、`desktop-commander`、`cross-machine`、`tailscale` | 已有頁面使用的工具與跨機詞彙，保留沿用 |
| 第二大腦 | `second-brain` | 第二大腦方法論 |
| 其他領域 | `geopolitics` | 地緣政治（新領域，先登記後使用） |

## sources 格式、出處與回訪、留言遮名（2026-12-16 定）

- 新批次起 sources 一律物件格式：每筆 `title`、`url`、`accessed`、`type`（外部來源另記授權狀態）；舊頁純 URL 清單分批回補，不一次大改。原創／待查標 `sources: []` 並在內文說明，不編造。
- 正文設「出處與回訪」小節，只放能讓人回去查證的入口（原文連結、典藏單位、頁碼／時間碼），不重複 frontmatter 全部欄位：frontmatter 給機器檢查、正文給人回訪。
- 留言精華放主文附錄，與主文證據分開標示。留言者標示顧隱私：一般留言者不寫全名，用遮名格式（例：黃X士）加日期，不附個人檔案連結；只有公開人物、原作者或專家以公開身分發言、且來源可查證者才寫全名。遮名仍可能被組合識別，公開前驗證要一併檢查來源連結與上下文，高風險件改用「留言者 A」或只摘要不引述。

## map_entries 時期／區域詞彙表 v1（2026-12-16 定）

台灣歷史／文化／文學／藝術地圖條目（map_entries）的時期與區域受控詞彙，詞彙表版本 v1。收集才剛開始，時期／區塊詞彙會隨收集擴充，不能保證以後不新增；欄位先定最小集、詞彙表版本化治理（見下）。

### 時期 id 對照表

顯示名除 `postwar-roc` 保留使用者用詞外，其餘全用專業說法（使用者定案：不在那些時代、不能評論，用專業的好）。

| id | 顯示名 | 起訖 | 備註 |
|---|---|---|---|
| `prehistoric` | 史前時代 | 舊石器晚期約距今 50,000 年起 | 子層 `paleolithic`／`neolithic`／`metal-age`（舊石器／新石器／金屬器）；年代分期有爭議並陳，不自動調和 |
| `protohistoric` | 原史時代 | 約 1500–1624 | 標籤層而非政權期：文獻記載前與口傳神話銜接、漢人大量移民前文獻傳抄原住族群的階段 |
| `dutch-spanish` | 荷西時期 | 荷蘭 1624–1662、西班牙 1626–1642 | |
| `ming-zheng` | 明鄭時期 | 1661/1662–1683 | 起年兩說並陳 |
| `qing` | 清領時期 | 1683–1895 | |
| `japanese-era` | 日治時期 | 1895–1945 | id 不用 `japan`，避免與日本主題分類混淆 |
| `postwar-roc` | 中華殖民 | 1945–今 | 顯示名保留使用者用詞「中華殖民」（依台灣本土觀點）；專業對應為中華民國時期／戰後時期，爭議註明：此名非學術共識名、屬後殖民論述，規則文件並陳不調和 |

雙軸原則：政權軸＋原住民族／族群軸並行，原住民族史不隨政權切分；史前以考古文化分層，考古文化不等同現代族群；原史作標籤層。

### 區域詞彙與 region id

- region id 前綴慣例沿用現有種子條目：`pre-`（史前）、`proto-`（原史）、`ds-`（荷西）、`mz-`（明鄭）、`qing-`（清領）、`jp-`（日治）、`roc-`（戰後）。
- 區域選單只列該時期＋該年份有效區塊；「該時期全部」永遠是選項；相鄰區塊可多選；原住民族逐族群區塊（示意範圍）。
- 清代府廳、日本廳州、族群區塊、戰後縣市等詞彙隨收集逐期補齊登記，不一次定完。

### 詞彙表版本化治理

- 新增時期／區域詞彙先在本表登記（同一 PR 提案、維護者同意）才可使用，登記時詞彙表版本遞增（v1 → v2…）並在 CHANGELOG 註明。
- 舊詞彙不刪除、只標 superseded 並指向新詞彙，避免已入圖條目失效；實作遷移不直接改壞既有地圖資料。

### 欄位最小集與名稱對照

以現行一條龍欄位為最小集：`map_entry_id`、`title`、`category`（history／culture／literature／art）、`summary`、`body_ref`、`start_year`、`end_year`（負數＝西元前）、`year_precision`（exact／approx／range／disputed）、`period_ids`、`place_name`、`lat`／`lon` 或 `whole_taiwan_penghu`、`radius_km`／`range_description`、`region_ids`、`sources`、`verification_status`、`visibility`（private／public_approved）。名稱對照：name≈title、period≈period_ids、region_or_group≈region_ids、related_notes≈body_ref、source≈sources；lat/lng 可空但須寫明缺什麼，不捏造座標與年份。`visibility` 與 `verification_status` 為公開邊界必需，不得省略。

### region_ids 回補節奏

不用一次補齊舊佇列。新批次入圖時 region_ids 必填；舊條目隨批次回補、每小時健檢列管追蹤、每日補欄位批次補可判定者；判定不了標 `needs_user_decision`，不捏造。

## Wikilinks 慣例

- 格式 `[[穩定頁名]]`，頁名用台灣正體字或 Hanlo 正名；同義異名只留一個正名，其他寫成別名說明，不另開頁。
- 每頁至少連 1 個相關頁；新頁寫入時順手在被連頁面補反向連結，或至少在 PR 說明記下待補。
- 改名 = 全 repo 更新連結 + 跑 lint 查斷鏈，同一 PR 完成，不分兩次。
- 舊頁補連結分批做（見遷移計畫），不一次大改約 48 頁。
- 注意：GitHub 網頁不渲染 wikilinks，會顯示 `[[...]]` 原文；這是已知代價，換取 Obsidian/gbrain/未來 DESKTOP 的圖譜材料。33 條 wikilinks 已於 2026-12-12 經 使用者 拍板寫入公開 repo（v1.5.0）。

## 決策紀錄（2026-12-16 清理：公開 repo 現無 log 檔）

公開 repo 目前不設 `log.md`／`logs/`（未來規劃，未建立前不得引用為既有檔案）。現行紀錄分工：

- `CHANGELOG.md`：正式結構與版本變更，index 版本異動的同一 PR 必須同步。
- PR 說明：每批寫入的來源、寫入哪幾頁、查核者、決定與理由、已知缺口，寫在 PR 說明留痕。
- 重大決策（decision / supersede）：先記入 CHANGELOG 對應版本條目；未來若建立決策 log 檔，再依低頻、人工寫、只追加不改舊筆原則另行提案。

## Ingest / Query / Lint 流程

**Ingest**：來源先經私人佇列交接或 raw 摘錄 → 開原文查核 → 寫/更新 wiki 頁（frontmatter + wikilinks）→ 更新 index.md → 走 PR（決策與缺口記 PR 說明，版本變更同步 CHANGELOG）。批次寫入先預覽 diff、確認後才推；git commit 是回復點。不做無人把關的背景自動改寫。

**Query**：先讀 index.md 找頁，再讀頁；回答附來源連結；查不到就說查不到，不用記憶補。查詢產生的好綜整，經查核後可晉升為 synthesis 頁（這是記憶進知識層的唯一閘門）。

**Lint**（定期或大批寫入後跑）：斷鏈、孤兒頁、缺 sources、新頁 sources 是否物件格式、categories 是否在受控詞彙表內、stale_after 已過期、frontmatter 格式、簡體字/Hanlo 語言檢查、公開 repo 誤入私人資訊（帳號、路徑、公司資料）、版本一致性（index 版本與 CHANGELOG 最新版相同；index 版本異動的同一 PR 必須同步 CHANGELOG）。Lint 只出報告與修正 PR，不直接改 main。

## 污染防護（寫死，不可協商）

- Agent 記憶（Muse 記憶、未來 agentmemory 等）與知識庫物理分離；記憶只能經查核閘門晉升進知識層。自動 capture、自動改寫既有頁、自動調和矛盾一律不啟用。
- 版權全文、私人材料、憑證、公司資料不進公開 repo；公開的是查核後的知識頁。
- GPL/AGPL 專案只用不抄碼（nashsu、inkeep 等），不把其程式碼打包進自有 DESKTOP 或產品。
- 語言污染防線：L2 寫入必經台灣正體字/Hanlo 規則檢查；摘要品質未確認的工具不自動寫 L2。

## 遷移計畫（全部走 PR）

1. PR 1（v1.5.0，本次）：加 `SCHEMA.md` + `purpose.md` + `LICENSE`（CC BY-SA 4.0），index.md 改真相層說法，12 份主筆記加 33 條 wikilinks。
2. PR 2 起：舊頁分批補 frontmatter + wikilinks，每批 5–8 頁、一個主題；sources 補不齊的標 `sources: []` + 待查，不編造。順序建議：先 notes/second-brain/（方法論，之後所有頁的範本），再 ai-tools、ai-cli、cross-machine，guides 最後。
3. 每批跑一次 lint 清單（人工版即可），結果記 PR 說明。
4. wikilinks 累積到約 100 條或舊頁補完後，重新匯入 gbrain 驗圖譜，再決定語意搜尋。
