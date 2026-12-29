---
title: Gemini Notebook（原 NotebookLM）與來源錨定方法（RAG 類比）
type: method
aliases: []
categories: [ai-tools, second-brain]
sources:
  - title: NotebookLM is now Gemini Notebook
    url: https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/
    accessed: 2026-12-16
    type: article
    independent: true
  - title: Add or discover new sources for your notebook
    url: https://support.google.com/gemininotebook/answer/16215270?co=GENIE.Platform%3DAndroid
    accessed: 2026-12-16
    type: other
    independent: false
  - title: Learn about Gemini Notebook's plans
    url: https://support.google.com/gemininotebook/answer/16213268
    accessed: 2026-12-16
    type: other
    independent: false
  - title: I started using NotebookLM with Evernote and I'm not going back
    url: https://www.xda-developers.com/using-notebooklm-with-evernote/
    accessed: 2026-12-16
    type: article
    independent: true
  - title: Use Gemini in Chrome
    url: https://support.google.com/gemini/answer/17117411?hl=en
    accessed: 2026-12-16
    type: other
    independent: false
  - title: Do your best research with NotebookLM（Google 官方，2026-06-08，雲端電腦與 100+ skills）
    url: https://blog.google/innovation-and-ai/products/notebooklm/better-research-notebooklm/
    accessed: 2026-12-17
    type: article
    independent: false
  - title: NIST AI 600-1 Generative AI Profile（NIST，2024-07）
    url: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf
    accessed: 2026-12-17
    type: other
    independent: true
  - title: "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al., NeurIPS 2020)"
    url: https://arxiv.org/abs/2005.11401
    accessed: 2026-12-17
    type: article
    independent: true
  - title: NotebookLM is now Gemini Notebook（獨立整理，查證改名與雲端電腦推出範圍）
    url: https://aihypedia.com/news/notebooklm-is-now-gemini-notebook
    accessed: 2026-12-17
    type: article
    independent: false
reviewed:
  by: 阿文開原文查核（2026-12-17）；待使用者人工簽核，未簽核
  at: 2026-12-17
status: draft
stale_after: 2027-01-17
lang: zh-TW
created: 2026-12-16
quality:
  level: L1
  fact_level: FU
  publishable: false
updated: 2026-12-29
---

# Gemini Notebook（原 NotebookLM）與來源錨定方法（RAG 類比）

> ⚠️ 待簽核：本篇未經維護者人工簽核，`quality.level: L1`、`publishable: false`、`status: draft`；簽核前不作定版或公開宣稱，內容以查證日期與附錄等級為準。

這頁分兩層：產品現況會變，方法不會。現況段查證日期為 2026-12-17，一個月內回訪（stale_after 2027-01-17）；方法段講的是「來源錨定」工作流，換任何工具都成立；標題的 RAG 是方法類比，指先檢索來源段落、再據此生成的近似流程，非宣稱 Google 的內部實作就是 RAG，Google 未公開其檢索實作細節。第二大腦把此工具用作查詢鏡像，整體架構見 [[notes/second-brain/how-to-build-second-brain]]，跨家 AI 分工見 [[guides/ai-team-free-record]]。

## 產品現況（2026-12-16 查證）

Google 官方部落格於 2026-07-16 宣布 NotebookLM 改名為 **Gemini Notebook**，仍是獨立產品，並擴展到 Gemini app 與 Google Search [改名公告][gem0]。舊心得文若照舊名稱與舊介面寫操作，現在已過時。

官方說明列出的來源類型包括 PDF、Google Docs／Slides／Sheets、Word、Markdown、CSV、ePub、Web URL、公開 YouTube 影片（只匯入字幕逐字稿）、音訊與圖片等；每份來源上限 500,000 字或上傳檔 200MB（[官方來源說明][r1]，查證 2026-12-16）。Web URL 匯入範圍依同一官方頁：只擷取該 HTML 網頁的文字內容，圖片、嵌入影片與巢狀網頁不匯入，付費牆網頁不支援。方案上限依[官方個人方案頁][r2] （查證 2026-12-16，官方標示使用上限可能變動）：免費每 notebook 50 份來源、Plus 100、Pro 300、Ultra 500–600。

**截至 2026-12-16 查核之官方來源清單未列 Evernote／ENEX 直接匯入**：官方來源清單未列 Evernote 或 ENEX 遷移工具；公開實作的做法是把筆記匯出 PDF 或文字再上傳，產出再貼回筆記軟體（官方清單 [官方來源說明][r1]；公開實作 S4）。這是「清單缺席＋公開實作」的結論，不是官方宣布永不支援，回訪時應再確認。

## 方法：來源錨定工作流

原理近似 RAG（先檢索相關段落、再據此生成），但這是方法類比：本頁只主張「來源錨定」工作流，不宣稱 Google 的內部實作就是 RAG。可遷移的步驟是：

1. **選來源**：一份 notebook 對一個研究問題；來源分級（原始數據、官方報告、二手整理），淘汰過期來源。
2. **限定提問**：問題點名來源、縮小範圍，要求回答附引用。
3. **逐條核對**：點開引用，確認該段落真的支持那句主張；引用只證明出處在哪，不證明主張正確。
4. **才寫入**：核對通過的結論才進報告，並登記來源與查核日期。

失敗模式要先知道：來源本身錯誤時，錨定只會忠實重述錯誤；檢索可能漏掉關鍵段落或抓到過期版本；綜合多份來源時可能把不同年份、不同定義的數字混在一起。警語一句話：**有引用只代表可回溯，不代表正確**；數字與專有名詞永遠回原文核對。

## 雲端電腦：2026 年的實質變化（現況查證）

改名不只是換招牌。Google 官方 2026-07-16 公告明言：每個 notebook 開始配備一台安全的雲端電腦（secure cloud computer），Gemini Notebook 因此能原生撰寫並執行程式碼，對來源做複雜資料分析；推出當下開放 Google AI Ultra 與具 AI Ultra Access／AI Expanded Access 的 Workspace 商業客戶，其後數週推向所有網頁版 Pro 使用者 [改名公告][gem0]。更早的 2026-06-08 官方升級文補充底層細節：系統升級至 Gemini 3.5 與 Antigravity，每個 notebook 的雲端電腦附帶 100 多個精選軟體 skills，輸出格式擴及圖表、試算表與簡報 [官方升級文][gem1]。獨立整理與官方說法一致：改名日為 2026-07-16、同產品延續、雲端電腦為主要功能變化 [獨立整理][gem2]。因此舊心得文若只談「上傳文件問答」，已漏掉程式執行這一層；但推出範圍分級開放，引用時必須標明方案與日期，不能寫成所有使用者皆已可用。

這也改變來源錨定的風險形狀：過去錯誤主要是檢索漏段或綜合混淆，現在多一層**程式產出的數字**——程式碼在來源資料上算出的統計、圖表與試算表，看起來精確，卻可能算錯欄位、單位或篩選條件。NIST AI 600-1 把這類「自信但錯誤」的生成內容稱為 confabulation，並建議驗證輸出中的來源與引用、確認檢索資料確實有依據 [NIST AI 600-1][gem3]。RAG 原始論文（Lewis 等，NeurIPS 2020）把方法定義為參數記憶加非參數文件索引的組合，價值在可更新與可溯源，不在保證正確 [Lewis 等][gem4]。實務上因此多一條檢查：凡雲端電腦產出的數字，先要求它列出所用來源欄位與計算步驟，再抽一筆回原始來源手算核對；核對不過，數字降為 F3，不進報告結論。與 [[notes/second-brain/how-to-build-second-brain]] 的分工不變：Gemini Notebook 是查詢鏡像，真相層仍是查核後寫入的頁面。

## 附錄：查證紀錄、矛盾辯論與未裁決

### claim 對帳（主文關鍵主張）

| claim | 來源編號 | 事實等級 |
|---|---|---|
| NotebookLM 2026-07-16 改名 Gemini Notebook、雲端電腦分級推出 | S1 官方公告（S9 為依官方整理，independent: false） | F1（官方原典） |
| 來源類型、單源 500,000 字／200 MB 上限、Web URL 只擷取文字 | S2 官方說明（與 S1 同機構，independent: false） | F1（官方） |
| 方案來源上限免費 50／Plus 100／Pro 300／Ultra 500–600 | S3 官方方案頁 | F1（官方標示可能變動） |
| 官方清單未列 Evernote／ENEX 直接匯入、公開實作走匯出再上傳 | S2 清單缺席＋S4 公開實作 | F3（S2 與 S1 同機構 independent: false，獨立發布者僅 S4 一家，嚴門降級） |
| 2026-06-08 升級 Gemini 3.5／Antigravity、100 多個 skills | S6 官方升級文（同機構） | F1（官方） |
| confabulation 須驗證引用；RAG 為參數加非參數索引組合 | S7 NIST、S8 Lewis 等 | F3（複合列各子主張單一機構，嚴門降級） |
| Google 內部檢索實作就是 RAG | Google 未公開 | FU（本頁只主張方法類比） |

本附錄目的：保存查證過程與未決事項；產品現況主張以查證日期為準，過期即降級。

### 查證紀錄

- 2026-12-16 原查核：AI 團隊交叉查核（ChatGPT、Gemini）。ChatGPT 顧問拆出檢索／引用／綜合三個可稽核環節；Gemini 顧問補單頁摘要替代路徑與 prompt 範本保存方式（見主文方法段與原顧問段要點）。
- 2026-12-17 補強查核（阿文開原文）：Google 官方改名公告與 2026-06-08 升級文逐字核對雲端電腦、推出範圍與 100+ skills；獨立整理互核改名日期；NIST AI 600-1 與 Lewis 等 RAG 論文登記為方法層機構／學術來源。
- 人工簽核：待使用者簽核，未簽核；status 維持 draft。

### 矛盾辯論與 F 等級

| 主張 | 一方說法（來源） | 另一方說法（來源） | F 等級與裁決 |
|---|---|---|---|
| 改名只是換名 | 通俗轉述多強調同產品延續 | 官方公告同時推出雲端電腦與程式執行 [gem0][gem1] | F1（官方原典）：同產品但功能實質擴充，主文並列 |
| 雲端電腦所有使用者可用 | 行銷式轉述常省略分級 | 官方明言 Ultra 先行、Pro 數週後推向 [gem0] | 全稱說法 F4（過時／過度概括）；分級說法 F1 |
| 有引用即正確 | 工具宣傳強調引用溯源 | NIST 指 confabulation 含錯誤引用，須驗證 [gem3] | F3（單一機構，嚴門降級）：引用只證明出處，主文已明標 |
| 內部實作就是 RAG | 類比式講法 | Google 未公開檢索實作細節 | FU：本頁只主張方法類比，不宣稱實作 |

### 未裁決清單（FU）

- FU：雲端電腦推出至免費方案的時程，官方公告未給日期；回訪時查官方方案頁。
- FU：Evernote／ENEX 直接匯入是否新增，截至 2026-12-16 官方清單未列；回訪再確認。

## 出處與回訪

- 雲端電腦與 skills（Google 官方升級文，2026-06-08）：https://blog.google/innovation-and-ai/products/notebooklm/better-research-notebooklm/
- NIST AI 600-1：https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf
- Lewis 等 RAG 論文：https://arxiv.org/abs/2005.11401
- 回訪（2027-01-17 前）：雲端電腦推出範圍、來源上限、方案分級、Evernote 匯入；方法段不隨改版重寫。

- 改名公告：Google 官方部落格（2026-07-16），見 frontmatter sources。
- 來源類型、單源上限與 Web URL 擷取範圍：[Gemini Notebook Help 官方頁][r1] （查證 2026-12-16）；方案上限：[官方個人方案頁][r2] （官方標示可能變動，查證 2026-12-16）。
- Evernote 路徑：XDA 公開實作（2025-08-03）與官方清單對照。
- 回訪（2027-01-17 前）：產品名與入口、來源上限、方案分級、Evernote 是否新增直接匯入；方法段不需隨產品改版重寫。

[gem0]: https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/
[r1]: https://support.google.com/gemininotebook/answer/16215270
[r2]: https://support.google.com/gemininotebook/answer/16213268
[r3]: https://support.google.com/gemini/answer/17117411?hl=en
[gem1]: https://blog.google/innovation-and-ai/products/notebooklm/better-research-notebooklm/
[gem2]: https://aihypedia.com/news/notebooklm-is-now-gemini-notebook
[gem3]: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf
[gem4]: https://arxiv.org/abs/2005.11401
