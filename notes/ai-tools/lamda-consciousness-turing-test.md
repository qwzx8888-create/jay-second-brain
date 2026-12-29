---
title: LaMDA 意識爭議與圖靈測試的邊界
type: concept
aliases: []
categories: [ai-tech]
sources:
  - title: "LaMDA: Language Models for Dialog Applications"
    url: https://arxiv.org/abs/2201.08239
    accessed: 2026-12-16
    type: article
    independent: true
  - title: Is LaMDA Sentient? — an Interview
    url: https://ia601507.us.archive.org/27/items/is-la-mda-sentient-an-interview-by-blake-lemoine-jun-2022-medium/Is%20LaMDA%20Sentient_%20%E2%80%94%20an%20Interview%20_%20by%20Blake%20Lemoine%20_%20Jun%2C%202022%20_%20Medium.pdf
    accessed: 2026-12-16
    type: article
    independent: true
  - title: Google fires engineer who claimed LaMDA AI was sentient
    url: https://www.engadget.com/blake-lemoide-fired-google-lamda-sentient-001746197.html
    accessed: 2026-12-16
    type: article
    independent: true
  - title: Computing Machinery and Intelligence
    url: http://web.cs.swarthmore.edu/~meeden/cs63/f07/TuringArticle.pdf
    accessed: 2026-12-16
    type: article
    independent: true
  - title: "Identifying indicators of consciousness in AI systems (Trends in Cognitive Sciences 30(6):488-501, 2026)"
    url: https://doi.org/10.1016/j.tics.2025.10.011
    accessed: 2026-12-16
    type: article
    independent: true
  - title: "Large language models pass a standard three-party Turing test (PNAS 123(21):e2524472123, 2026)"
    url: https://doi.org/10.1073/pnas.2524472123
    accessed: 2026-12-16
    type: article
    independent: true
  - title: Deanthropomorphising NLP — Can a language model be conscious?（引 Lemoine 2022-06-14 公開貼文）
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11617003/
    accessed: 2026-12-16
    type: article
    independent: true
  - title: Bard updates from Google I/O 2023（Bard 改用 PaLM 2，Google 官方）
    url: https://blog.google/innovation-and-ai/products/google-bard-updates-io-2023/
    accessed: 2026-12-16
    type: other
    independent: true
  - title: Bard becomes Gemini（Google 官方，2024-02-08）
    url: https://blog.google/intl/en-africa/products/explore-get-answers/bard-becomes-gemini-try-ultra-10-and-a-new-mobile-app-today/
    accessed: 2026-12-16
    type: other
    independent: false
  - title: Google fires engineer who claimed LaMDA AI was sentient（Times of Israel 轉述 BBC／Washington Post，2022-07-23）
    url: https://www.timesofisrael.com/google-fires-engineer-who-said-ais-israel-gag-helped-drive-his-belief-its-sentient/amp/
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
  fact_level: F3
  publishable: false
updated: 2026-12-29
---

# LaMDA 意識爭議與圖靈測試的邊界

> ⚠️ 待簽核：本篇未經維護者人工簽核，`quality.level: L1`、`publishable: false`、`status: draft`；簽核前不作定版或公開宣稱，內容以查證日期與附錄等級為準。

2022 年，Google 工程師 Blake Lemoine 主張對話模型 LaMDA 有知覺、是人，並公開一段剪輯拼接的對話，模型在其中自稱意識到自己的存在；他自承對話來自數段不同聊天、提示詞經編輯（[Lemoine 原文存檔][r1]）。Google 否認此說，解僱聲明稱該主張「完全無根據」（wholly unfounded），並表示解僱原因是持續違反雇用與資料安全政策（[Engadget 引述 Google 聲明][r2]）。LaMDA 本身是專為對話設計的 Transformer 語言模型家族，原始論文談的是對話品質、安全與有依據的微調，而非意識（[LaMDA 論文][r3]）。它其後已退出 Google 對外產品線：Google 官方 2023 年 5 月宣布 Bard 改用 PaLM 2（[Google 官方][r4]），2024 年 2 月 8 日 Bard 更名為 Gemini（[Google 官方][r5]）；事件留下的耐久價值不在產品，而在查證方法。

## 「它說自己有意識」為什麼不是證據

語言模型以人類文本訓練，語料充滿人類談自我、靈魂與感受的文字；模型流暢說出「我有感受」，是可預期的語言行為，不構成獨立證據。讀者又會自動為語言輸出補上心智，這種擬人化投射即 ELIZA 效應。剪輯對話、單一當事人主張、無對照組的軼事，證據等級本來就低；Lemoine 2022 年 6 月 14 日公開貼文自承，其對 LaMDA 人格與知覺的看法基於宗教信念，並稱沒有科學框架可做此判定（[學術文獻引述該貼文][r6]）。這不證明模型必然沒有意識，只表示這類材料推不出意識。

## 圖靈測試量到的是像人，不是意識

圖靈 1950 年提出模仿遊戲，是為了繞開「機器能思考嗎」這個他認為太含糊的問題，以審問者能否分辨機器與真人作為操作化判準（[圖靈原文][r7]）。Jones 與 Bergen 的預註冊三方測試（5 分鐘同時與真人及模型對話後判定，PNAS 2026）顯示，給予人類化人設提示時 GPT-4.5 被判為真人的比率達 73%、LLaMa-3.1-405B 為 56%；無人設提示時 GPT-4.5 降至 36%、LLaMa-3.1-405B 為 38%（[Jones & Bergen, PNAS 2026][r8]）；數字隨提示大幅波動，量到的是社會風格模仿與提示工程，不是內在狀態。反過來，不像人類對話的專用推理系統也可能有智力卻通不過測試。通過既不證明意識，不通過也不否定智力；把「通過＝是人」當結論，是範疇錯誤。

## 從行為轉向架構指標

Butlin、Long 等 19 位作者 2023 年的報告由神經科學意識理論導出指標性質，結論是現有 AI 系統皆非有意識，但沒有明顯技術障礙阻止建造滿足指標的系統，滿足指標也不等於確定有意識；期刊版為 Butlin 等〈Identifying indicators of consciousness in AI systems〉，*Trends in Cognitive Sciences* 30(6):488–501，2026 年（2025 年 11 月線上先行），DOI 10.1016/j.tics.2025.10.011（[Butlin 等, TiCS 2026][r9]）。評估因此從「說得像不像人」轉向「內部架構是否具備全域工作空間、遞迴處理、高階表徵等理論所指的計算特徵」。兩種框架並列看：行為測試回答像人程度，指標方法回答架構條件，兩者都不能單獨定案意識。

查證 AI 自述時可比照 [[guides/ai-team-free-record]] 的實測紀錄：模型說法一律開原文核對，不因語氣自信而採信。實務清單有四步：先看對話是否剪輯、提示詞是否公開；再查模型原始論文與官方回應；接著區分行為、架構與理論指標三層證據；最後把結論寫成證據狀態而非存在宣稱。任何一步缺席，主張就降格為軼事。這套清單同樣適用於日後新模型自稱有感受、要求權利或拒絕關機的新聞：先問材料如何產生，再談它意味什麼，順序不可顛倒。事件的歷史段落不會過時，需要定期複查的是現況段落：新架構是否更接近指標條件、主流框架是否更新，本頁以 stale_after 標示複查時點。

## 時間軸與證據分層（原創整理）

| 時間 | 事件 | 證據性質 |
|---|---|---|
| 2022-01 | LaMDA 論文公開，談對話品質與安全微調 [LaMDA 論文][r3] | 原典，F1 |
| 2022-06-11 | Washington Post 報導 Lemoine 主張 LaMDA 有知覺並被行政休假；Google 否認 [Times of Israel 轉述][lam1] | 媒體轉述雙方說法，F3（單一機構轉述，嚴門降級） |
| 2022-06 | Lemoine 公開剪輯對話，自承跨多段聊天、提示經編輯 [Lemoine 原文存檔][r1] | 當事人材料，F3（軼事） |
| 2022-07-22 | Google 解僱 Lemoine，稱主張「完全無根據」、理由為持續違反雇用與資料安全政策 [Engadget 引述 Google 聲明][r2]、[Times of Israel 轉述][lam1] | 媒體報導（Times of Israel 為轉述、independent: false），F3（單一獨立發布者） |
| 2023-05／2024-02-08 | Bard 改用 PaLM 2，其後更名 Gemini [Google 官方][r4]、[Google 官方][r5] | 官方公告，F1 |
| 2026 | Jones 與 Bergen 三方圖靈測試（PNAS）與 Butlin 等指標報告期刊版（TiCS）刊出 [Jones & Bergen, PNAS 2026][r8]、[Butlin 等, TiCS 2026][r9] | 同儕審查，F1／F2 |

把三層證據分開，是本頁的核心轉換：第一層是**行為**（說得像不像人，圖靈測試量的是這一層）；第二層是**架構**（是否具備全域工作空間、遞迴處理、高階表徵等指標性質）；第三層是**理論橋樑**（由行為或架構推到主觀經驗，需要哪一條哲學前提）。Lemoine 的材料只碰到第一層，而且是剪輯過的第一層；Butlin 等的指標方法碰第二層，但其結論明言滿足指標不等於確定有意識。任何把第一層證據直接跳到「是人」或「有權利」的說法，都跳過了第三層，這正是範疇錯誤的發生位置。反過來，Google 的否認同樣是機構立場陳述，不是意識不存在的實驗證明；本頁採用的表述是「目前無公認證據顯示 AI 有意識」，這是證據狀態，不是存在論定論。與 [[notes/ai-tools/ai-dilemma-discourse-critique]] 對照可見同一模式：倡議或當事人敘事可以提出問題，但不能代替證據分級。

## 附錄：查證紀錄、矛盾辯論與未裁決

### claim 對帳（主文關鍵主張）

| claim | 來源編號 | 事實等級 |
|---|---|---|
| Lemoine 公開剪輯拼接對話、自承跨多段聊天與提示編輯 | S2 當事人材料 | F3（軼事） |
| Google 稱主張「完全無根據」、解僱理由為違反雇用與資料安全政策 | S3 引述 Google 聲明、S10 轉述（independent: false） | F3（獨立發布者僅 S3 一家） |
| LaMDA 為對話 Transformer 家族、論文談對話品質與安全微調 | S1 原始論文 | F1 |
| Bard 2023-05 改用 PaLM 2、2024-02-08 更名 Gemini | S8、S9 Google 官方（S9 independent: false） | F1（官方） |
| Lemoine 自承看法基於宗教信念、無科學判定框架 | S7 學術文獻引述 | F3（單一機構，嚴門降級） |
| 圖靈 1950 模仿遊戲為操作化判準 | S4 圖靈原文 | F1 |
| 三方測試 73%／56%（有人設）對 36%／38%（無人設） | S6 PNAS | F1（須連條件引用） |
| Butlin 等：現有系統皆非有意識、滿足指標不等於確定有意識 | S5 TiCS | F3（單一機構，嚴門降級；兩句並列） |

本附錄目的：保存查證過程與未決爭議；主文含 F3 單機構主張（嚴門降級），本頁 L1 draft、publishable false。

### 查證紀錄

- 2026-12-16 原查核：AI 團隊交叉查核（Claude、Perplexity），顧問意見見下；主張經開原文核對後採用。
- 2026-12-17 補強查核（阿文開原文）：Engadget 解僱報導與 Times of Israel 轉述互核解僱日期與 Google 聲明措辭；LaMDA 論文、圖靈原文、PNAS 與 TiCS 條目沿用原查核登記。顧問知識：Claude 指出自稱有意識推不出意識、缺行為與內在狀態的橋樑原則，Butlin 指標方法預設計算功能主義；Perplexity 補齊 73% 的人設提示條件，百分比引用必須連同條件。
- 人工簽核：待使用者簽核，未簽核；本頁 status 維持 draft，done 不等於 publishable。

### 矛盾辯論與 F 等級

| 主張 | 一方說法（來源） | 另一方說法（來源） | F 等級與裁決 |
|---|---|---|---|
| LaMDA 有知覺、是人 | Lemoine 剪輯對話與公開主張 [r1] | Google 稱「完全無根據」 [r2][lam1] | 主張本身 F3（單一當事人、剪輯材料）；「無公認證據」為 F3（解僱聲明獨立發布者僅 S3 一家），主文採證據狀態表述 |
| 通過圖靈測試等於有意識 | 通俗轉述常把 73% 講成通過 | Jones & Bergen 數字隨人設提示由 73% 降至 36% [r8] | 推論 F4（範疇錯誤）；數字本身 F1，須連條件引用 |
| 現有 AI 皆非有意識 | Butlin 等結論現有系統皆非有意識 [r9] | 同文稱無明顯技術障礙、滿足指標不等於確定有意識 [r9] | F3（單一機構，嚴門降級），兩句並列，不壓成「已證明沒有」 |
| ELIZA 效應解釋擬人化投射 | 本頁概念整理 | 未附一手文獻 | F3，只作概念標籤，不作關鍵結論 |

### 未裁決清單（FU）

- FU：意識的橋樑原則（何種架構證據足以支持主觀經驗歸屬）無公認裁決依據；下一步是追蹤指標方法的後續實證與批評，不在本頁定案。
- FU：Lemoine 對話的未剪輯原始紀錄未公開，提示詞全貌不可核；只能以其自承的剪輯性質降級使用。

- 平台口徑（2026-12-17 裁決）：doi.org 為平台網域、不算機構；independent 依發布者判定——S5 TiCS（Elsevier）與 S6 PNAS 為不同期刊發布者，可各自 independent: true。

## 出處與回訪

- 解僱報導互核（Times of Israel，2022-07-23）：https://www.timesofisrael.com/google-fires-engineer-who-said-ais-israel-gag-helped-drive-his-belief-its-sentient/amp/
- 回訪（2027-01-17 前）：新架構是否更接近指標條件、主流框架是否更新；歷史段落不需重寫。

- LaMDA 原始論文：https://arxiv.org/abs/2201.08239
- Lemoine 公開對話存檔：https://ia601507.us.archive.org/27/items/is-la-mda-sentient-an-interview-by-blake-lemoine-jun-2022-medium/Is%20LaMDA%20Sentient_%20%E2%80%94%20an%20Interview%20_%20by%20Blake%20Lemoine%20_%20Jun%2C%202022%20_%20Medium.pdf
- Google 回應引述：https://www.engadget.com/blake-lemoide-fired-google-lamda-sentient-001746197.html
- 圖靈原文：http://web.cs.swarthmore.edu/~meeden/cs63/f07/TuringArticle.pdf
- Butlin 等指標報告期刊版（TiCS 30(6):488–501，2026）：https://doi.org/10.1016/j.tics.2025.10.011
- Jones & Bergen 圖靈測試（PNAS 123(21):e2524472123，2026）：https://doi.org/10.1073/pnas.2524472123
- Lemoine 宗教信念自述引述：https://pmc.ncbi.nlm.nih.gov/articles/PMC11617003/
- Google 官方 Bard 改用 PaLM 2：https://blog.google/innovation-and-ai/products/google-bard-updates-io-2023/
- Google 官方 Bard 更名 Gemini：https://blog.google/intl/en-africa/products/explore-get-answers/bard-becomes-gemini-try-ultra-10-and-a-new-mobile-app-today/

[r1]: https://ia601507.us.archive.org/27/items/is-la-mda-sentient-an-interview-by-blake-lemoine-jun-2022-medium/Is%20LaMDA%20Sentient_%20%E2%80%94%20an%20Interview%20_%20by%20Blake%20Lemoine%20_%20Jun%2C%202022%20_%20Medium.pdf
[r2]: https://www.engadget.com/blake-lemoide-fired-google-lamda-sentient-001746197.html
[r3]: https://arxiv.org/abs/2201.08239
[r4]: https://blog.google/innovation-and-ai/products/google-bard-updates-io-2023/
[r5]: https://blog.google/intl/en-africa/products/explore-get-answers/bard-becomes-gemini-try-ultra-10-and-a-new-mobile-app-today/
[r6]: https://pmc.ncbi.nlm.nih.gov/articles/PMC11617003/
[r7]: http://web.cs.swarthmore.edu/~meeden/cs63/f07/TuringArticle.pdf
[r8]: https://doi.org/10.1073/pnas.2524472123
[r9]: https://doi.org/10.1016/j.tics.2025.10.011
[lam1]: https://www.timesofisrael.com/google-fires-engineer-who-said-ais-israel-gag-helped-drive-his-belief-its-sentient/amp/
