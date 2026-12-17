---
title: 蘇格拉底式 AI 家教：從 GPT-4o 示範到家教協定
type: method
aliases: []
categories: [ai-tools, method]
sources:
  - title: Should Chatbots Tutor? Dissecting That Viral AI Demo With Sal Khan and His Son
    url: https://www.edsurge.com/news/2024-06-04-should-chatbots-tutor-dissecting-that-viral-ai-demo-with-sal-khan-and-his-son
    accessed: 2026-12-16
    type: article
    independent: true
  - title: Retiring GPT-4o and other ChatGPT models
    url: https://help.openai.com/en/articles/20001051-retiring-gpt-4o-and-other-chatgpt-models
    accessed: 2026-12-16
    type: other
    independent: true
  - title: Introducing study mode in ChatGPT
    url: https://openai.com/index/chatgpt-study-mode/
    accessed: 2026-12-16
    type: article
    independent: false
  - title: OpenAI API Deprecations（官方，GPT-4o API 2027-01-14 shutdown）
    url: https://developers.openai.com/api/docs/deprecations
    accessed: 2026-12-17
    type: other
    independent: false
  - title: "AI tutoring outperforms in-class active learning (Kestin et al., Scientific Reports 2025)"
    url: https://www.nature.com/articles/s41598-025-97652-6
    accessed: 2026-12-17
    type: article
    independent: true
  - title: "Generative AI without guardrails can harm learning (Bastani et al., PNAS 2025)"
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/
    accessed: 2026-12-17
    type: article
    independent: true
  - title: GPT-4o and GPT-4.1 API shutdown on January 14, 2027（獨立整理，交叉核對官方日期）
    url: https://www.evalshift.dev/blog/gpt-4o-gpt-4-1-deprecation
    accessed: 2026-12-17
    type: article
    independent: true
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
updated: 2026-12-17
---

# 蘇格拉底式 AI 家教：從 GPT-4o 示範到家教協定

> ⚠️ 待簽核：本篇未經維護者人工簽核，`quality.level: L1`、`publishable: false`、`status: draft`；簽核前不作定版或公開宣稱，內容以查證日期與附錄等級為準。

2024 年廣傳的示範影片裡，Khan Academy 創辦人 Sal Khan 讓兒子用語音 AI 學三角函數，父親先下指令：不要給答案，用提問引導。這頁把示範當歷史案例，萃取可遷移的家教方法；產品現況段查證日期 2026-12-17，一個月內回訪（stale_after 2027-01-17）。AI 工具分工背景見 [[guides/ai-team-free-record]]。

## 先講清三件事

**GPT-4o 已自 ChatGPT 退役，範圍要講精確。** [OpenAI Help 官方頁][r1] （查證 2026-12-16）載明：GPT-4o 於 2026-02-13 自 ChatGPT 退役；當時官方稱 API 不在此退役範圍，但 API 其後已另行排定 2027-01-14 shutdown，詳見下方現況更新段；Custom GPTs 僅 ChatGPT Business、Enterprise 與 Edu 客戶保留 GPT-4o 至 2026-04-03，其後在所有方案全面退役（指 ChatGPT 內）。Voice 使用的是相近但不同的模型，不受此次退役影響。原示範無法以同一模型在 ChatGPT 原樣重現，只能用現行語音與學習模式執行同樣的引導流程。

**示範情境要連同自述一起看。** [EdSurge 報導][r2] 訪談中 Sal Khan 自述：兒子七年級已修過微積分、知道斜邊是什麼，並說讓他表現得像不知道斜邊，會讓示範更好，因為 AI 因此有機會糾正他；EdSurge 亦註明當時該功能層級尚未開放一般使用者。批評者指出示範題是單一圖形、單一數值的操作型問題，概念型問題與低動機學生才是難題。

**成效證據要分級。** 示範影片證明「介面能這樣互動」，不證明學習成效；產品宣稱次之；同儕審查的隨機對照研究才是成效證據，且結論通常附條件（題型、學生程度、是否有教師在場）。引用任何「AI 家教有效」說法前，先問它屬於哪一級。

## 方法：蘇格拉底式家教協定

耐久原則不綁模型：不直接給答案、一次問一個問題、答錯時指出哪一步錯並給最小提示、最後由學生自己說出結論。可直接用的開場指令是：「你不要給我答案；一次問我一個問題；我答錯時指出哪一步錯、給提示就好；最後要我自己講出結論，並出一題同型題讓我獨立做。」

家長／教師檢查清單（以下五步是本頁建議，非來源結論）：

1. 開始前確認題型適合引導（操作型與概念型分開；概念型先給教材段落再提問）。
2. AI 給錯提示時，要求它引用教材或逐步驗算，不接受「相信我」。
3. AI 直接洩答案時，重下指令並換一題同型題，不讓學生抄結論交差。
4. 結束時學生口頭複述解法；複述不出來，視為未學會。
5. 動機與專注由人在場負責，AI 是助教不是替代教師。

風險邊界放在主文先講：蘇格拉底式連續提問對有基礎、願意回答的學生較合適；對概念全然陌生（零基礎）或低動機學生，連續被反問可能變成挫折來源，應先講解、給範例，再進入引導提問，動機與專注仍需人在場負責。

OpenAI 的 Study Mode 把同一原則產品化：蘇格拉底式提問、鷹架式回應、依程度個人化，官方同時承認行為可能不一致、會犯錯 [OpenAI Study Mode][soc5]。入口名稱與方案範圍會變，寫操作前查官方現行頁；協定本身換任何模型都成立。

## 現況更新：GPT-4o API 也已排定退役（2026-12-17 查證）

原頁寫「API 不在此退役範圍」是 2026-12-16 查核當下的官方說法，現已過時，須更正。OpenAI 官方 API deprecations 頁（2026-12-17 開原文核對）明列：`gpt-4o`、`gpt-4o-2024-08-06`、`gpt-4o-2024-11-20` 於 **2027-01-14** shutdown，建議替代為 `gpt-6-luna`，通知日為 2026-10-14；`gpt-4o-mini`、`gpt-4.1`、`gpt-4.1-mini` 同日退役，微調版跟隨基礎模型時程 [OpenAI API Deprecations][soc1]。獨立整理與官方日期一致，並指出 92 天通知短於官方政策對一般可用模型承諾的至少六個月 [獨立整理][soc2]；官方頁同時保留安全或合規需要時可縮短的例外條款，兩說並列，不推論動機。與 ChatGPT 端的 2026-02-13 退役 [OpenAI Help][r1] 分開看：示範所用模型先離開 ChatGPT、再排定離開 API，家教協定因此必須寫成不綁模型 ID 的流程，任何把 `gpt-4o` 寫死在教材或程式裡的做法，都要在 2027-01-14 前遷移並以同一組題目回歸測試替代模型。

## 成效證據：設計決定方向（原創對照）

| 研究 | 設計 | 結果 | 對協定的含意 |
|---|---|---|---|
| Kestin 等（Scientific Reports 2025） | Harvard 物理課隨機交叉試驗，194 名學生，AI 家教對主動學習課堂 [Kestin 等][soc3] | AI 家教組學習增益較大且用時較少（中位數後測 4.5 對 3.5） | 結構化引導、逐步提問可以有效，但族群為大學生、題型為物理概念 |
| Bastani 等（PNAS 2025） | 土耳其高中近千名學生，GPT Base（無護欄）對 GPT Tutor（給提示不給答案）對對照組 [Bastani 等][soc4] | 練習時兩 AI 組都較好；撤除 AI 後 Base 組成績較對照組低約 17%，Tutor 組大致避免此傷害 | 無護欄給答案會傷學習；「不給答案、給最小提示」是護欄本身 |

兩項研究方向相反、並不矛盾：差別在設計——有無答案鍵依據、是否逐步引導、是否禁止直接給答案。本頁協定的五步檢查清單正是把 Bastani 的護欄條件寫成家長／教師可執行的動作；引用成效時必須連同設計與族群一起寫，不可只引「AI 家教有效」一句。與 [[notes/ai-tools/johansson-voice-dispute]] 同屬 GPT-4o 產品線的治理問題：模型會退役、聲音會爭議，耐久的是流程與同意原則。

## 附錄：查證紀錄、矛盾辯論與未裁決

### claim 對帳（主文關鍵主張）

| claim | 來源編號 | 事實等級 |
|---|---|---|
| 示範情境與 Khan 自述（兒子已修微積分、功能未開放一般使用者） | S1 EdSurge | F3（軼事） |
| GPT-4o 2026-02-13 自 ChatGPT 退役、Custom GPTs 保留至 2026-04-03 | S2 OpenAI Help | F1（官方） |
| Study Mode 蘇格拉底式提問與鷹架式回應 | S3 OpenAI 官方（與 S2 同機構，independent: false） | F1（官方） |
| gpt-4o 系列 API 2027-01-14 shutdown、替代 gpt-6-luna | S4 官方 deprecations（同機構） | F1（官方）；92 天通知落差 S7 為 F3（單一機構，嚴門降級）、是否違反政策 FU |
| Kestin 等 194 名學生、AI 家教組增益較大（中位數後測 4.5 對 3.5） | S5 Scientific Reports | F3（單一機構，嚴門降級） |
| Bastani 等無護欄組撤除 AI 後低約 17%、Tutor 組大致避免 | S6 PNAS | F3（單一機構，嚴門降級） |

本附錄目的：保存更正紀錄與證據分級；過時說法保留更正痕跡，不直接刪除。

### 查證紀錄

- 2026-12-16 原查核：AI 團隊交叉查核（Claude、ChatGPT）；當時官方 Help 頁稱 API 不在 ChatGPT 退役範圍。
- 2026-12-17 補強查核（阿文開原文）：OpenAI API deprecations 官方頁逐列核對 2027-01-14 shutdown、替代模型與通知日；獨立整理互核 92 天與六個月政策的落差；Kestin 等與 Bastani 等登記為成效證據的正反兩面。原頁「API 繼續提供」說法已更正為排定退役，舊說屬 F4（已過時）。
- 人工簽核：待使用者簽核，未簽核；status 維持 draft。

### 矛盾辯論與 F 等級

| 主張 | 一方說法（來源） | 另一方說法（來源） | F 等級與裁決 |
|---|---|---|---|
| GPT-4o API 繼續提供、未來另行預告 | OpenAI Help 頁（2026-12-16 查核）[r1] | API deprecations 頁明列 2027-01-14 shutdown [soc1] | 舊說 F4（已過時）；新說 F1（官方原典），主文已更正 |
| 通知期符合官方政策 | 官方政策：一般可用模型至少六個月，安全／合規例外 [soc1] | 獨立整理指實際 92 天、未見例外說明 [soc2] | 日期 F1；是否違反政策 FU，不推論動機 |
| AI 家教有效 | Kestin 等增益較大 [soc3] | Bastani 等無護欄組撤除後低約 17% [soc4] | 兩者皆 F3（各自單一機構，嚴門降級），設計條件不同，並列不調和 |
| 示範證明學習成效 | 影片廣傳印象 | EdSurge 揭露學生背景與功能未開放 [r2] | 示範屬 F3（軼事），成效須看隨機試驗 |

### 未裁決清單（FU）

- FU：替代模型 `gpt-6-luna` 在蘇格拉底式引導上的行為一致性未實測；遷移前以同一組題目回歸測試。
- FU：Study Mode 入口與方案範圍易變，回訪查官方現行頁。

## 出處與回訪

- OpenAI API Deprecations（官方，2027-01-14 shutdown）：https://developers.openai.com/api/docs/deprecations
- Kestin 等（Scientific Reports 2025）：https://www.nature.com/articles/s41598-025-97652-6
- Bastani 等（PNAS 2025）：https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/
- 回訪（2027-01-17 前）：2027-01-14 shutdown 是否如期、替代模型行為、Study Mode 入口。

- 示範身分、Khan 訪談自述與批評：[EdSurge 報導][r2] （2024-06-04）。
- GPT-4o 退役日期與範圍（ChatGPT、API 例外、Custom GPTs 工作區範圍）：[OpenAI Help Center 官方頁][r1] （查證 2026-12-16）。
- Study Mode 設計原則：[OpenAI 官方介紹][soc5]。
- 回訪（2027-01-17 前）：現行語音與學習模式入口、方案範圍、模型名稱；家教協定不需隨產品改版重寫。

[r1]: https://help.openai.com/en/articles/20001051-retiring-gpt-4o-and-other-chatgpt-models
[r2]: https://www.edsurge.com/news/2024-06-04-should-chatbots-tutor-dissecting-that-viral-ai-demo-with-sal-khan-and-his-son
[soc1]: https://developers.openai.com/api/docs/deprecations
[soc2]: https://www.evalshift.dev/blog/gpt-4o-gpt-4-1-deprecation
[soc3]: https://www.nature.com/articles/s41598-025-97652-6
[soc4]: https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/
[soc5]: https://openai.com/index/chatgpt-study-mode/
