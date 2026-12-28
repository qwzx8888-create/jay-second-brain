---
title: 缺失的三份證據來源檔 — 補齊追蹤報告
type: synthesis
aliases: []
categories: [taigi, taigi-production]
sources:
  - title: "S1 私人封存文件盤點回收（原創文件，2026-12-28 公開；帳號、路徑與裝置敘述已泛化）"
    url: null
    url_status: withheld-private
    private_queue_id: salvage-2026-12-28
    public_scope: unverified
    accessed: 2026-12-28
    type: other
    independent: false
reviewed:
  by: 麻糬開原文編譯查核（2026-12-28，逐項 scrub 後公開）
  at: 2026-12-28
  signoff: pending cross-sign（待阿文交叉審核，未簽核）
status: draft
stale_after: 2027-06-26
lang: zh-TW
quality:
  level: L1
  fact_level: FU
  publishable: false
  signoff: pending cross-sign（待阿文交叉審核，未簽核）
created: 2026-12-09
updated: 2026-12-28
---

# 缺失的三份證據來源檔 — 補齊追蹤報告

> 分級：L1×FU，status draft、publishable false，待交叉審核。本頁是 2026-12-09 的歷史追蹤紀錄：當日晚間三份原件已收到並核對完畢，核對結果與三筆待確認決議見 [[guides/taigi-production/verification-3-pending|三份證據核對佮三筆待確認決議]]。本頁的「皆無」僅指補齊前的搜尋結果，不代表現況仍缺失。三份原件未公開，本文僅轉述私人核對紀錄，公開讀者無法由公開材料獨立驗證原件內容；數字皆為原報告歸屬主張，非本頁獨立查證。

## 主文

### 歸屬主張（原報告主張，附定位）

原報告（S1，§1）主張：Canonical 術語表 62 筆核准術語中，有 51 筆的證據欄指向三份當時不在手邊的檔案，只有 11 筆不受影響。原報告（S1，§3）主張：生產本身不受阻，缺的是「結論從哪來」的原始出處；真正受影響的是三筆待確認術語 FUNC-002、CONV-008、CONV-016。以上為原報告的歸屬主張，保留其意義，不寫成已獨立查證的事實句。

### 1. 缺失檔案清單（補齊前狀態，2026-12-09）

| # | 檔案名稱 | 在 Canonical 術語表的引用次數 | 影響的術語 |
|---|---|---|---|
| 1 | `enhanced-taigi-translator-hanlo.md` | 43 筆 | TECH-009、REG-002（交叉引用）、FUNC-001～012（全部 12 筆）、CONV-001～024（全部 24 筆）、NATIVE-001～005（全部 5 筆） |
| 2 | `補充prompt_2026-2-26.md` | 9 筆 | REG-001～009（全部 9 筆） |
| 3 | `Taigi_Hanji-to-POJ_Converter_2026_3_12.md` | 1 筆 | CONV-008（交叉引用，與檔案 1 並列） |

合計 51 筆（REG-002 同時引用檔案 1 與 2，只計一次）。不受影響的 11 筆：AI-001、AI-002、TECH-001～008（證據是 `taigi_ai_vocabulary_2026` 的儲存格＋Spec Rule 4.4），以及 BIO-001（證據是 QC 事故紀錄＋ChhoeTaigi 大辭典）。

各檔被引用的章節（從證據欄逐筆整理，S1 §1）：

**檔案 1：`enhanced-taigi-translator-hanlo.md`**
- §3 MANDATORY RULES / §3 強制表：TECH-009、FUNC-001、FUNC-003、FUNC-004、CONV-001～024（其中 CONV-010～015、CONV-024 另註 §2.5 或 §2.8）
- §2.5：REG-002（目前→現此時）、CONV-010～015（會使、著愛、若是、m̄-koh、紲--落來、所致）
- §2.8：CONV-024（真／誠）、NATIVE-001～005（鬥相共、歡喜、媠、想講、知影）
- Hanlo Word Preferences 表：FUNC-001～012 全部；並與 §3 表衝突的兩處——FUNC-002（`kap` 是否可寫漢字「佮」）、CONV-008（`why` 是混寫 `是 án-chóaⁿ` 還是純漢字 `是按怎`）、CONV-016（`ài` 是否可寫漢字「愛」）

**檔案 2：`補充prompt_2026-2-26.md`**
- 無章節編號，9 筆 REG 術語只寫檔名：尾期、現此時、kap、bē-tàng、ē-kha、顛倒、內容內底、無相同、koh。檔名日期為 2026-02-26，推測是 2026 年 2 月 26 日的補充提示檔（原報告推測，未證實）。

**檔案 3：`Taigi_Hanji-to-POJ_Converter_2026_3_12.md`**
- 只在 CONV-008 被引用一次：§2.3，支持 `是按怎`／`sī-án-chóaⁿ`。檔名日期為 2026-03-12。

### 2. 搜尋紀錄（補齊前，結果都是「無」）

搜尋範圍已泛化為類別，不記帳號、路徑與裝置細節（S1 §2）：

| 地方（類別） | 方法 | 結果 |
|---|---|---|
| 本機工作區與家目錄 | 以檔名樣式搜尋（含 `*enhanced-taigi*`、`*補充prompt*`、`*Taigi_Hanji-to-POJ*`、`*taigi*translator*`） | 無任何命中 |
| 上傳附件區 | 列出全部附件 | 只有少數附件，沒有這三份 |
| 雲端硬碟（已連接帳號） | 以檔名與全文關鍵字搜尋，另列出全部檔案 | 全部 0 筆，沒有任何台語檔案 |
| 電子郵件（兩個信箱） | 搜尋 `Taigi`、`enhanced-taigi-translator-hanlo` 等關鍵字 | 0 封（其中一次查詢曾遇網路錯誤，重試後確認為 0） |
| 筆記服務工作區 | 搜尋 `Taigi` | 0 筆 |
| 版本控制遠端 repo | 列出根目錄 | 只有目錄與文件資料夾，沒有這三份 |

**未搜尋、也搜不到的地方**（S1 §2）：其他 AI 服務的專案檔案區、自訂助手檔案區、以及未上傳的本機資料夾。原報告推測這三份原本是 Taigi Production 在其他 AI 服務時期的提示檔，後來做成 Spec v2.0.0 與詞彙庫時只把結論搬過來，原文檔沒有一起帶來——此為推測，未證實。

### 3. 影響評估（原報告，S1 §3）

- **生產本身不受阻**：62 筆術語的「結論」都完整寫在 `02_CANONICAL_TERMS` 裡，照表生產沒問題。缺的是原始出處，無法獨立驗證。
- **真正受影響的是三筆待確認術語**：FUNC-002、CONV-008、CONV-016 的衝突都發生在檔案 1 的內部（§3 表 vs Hanlo Word Preferences 表），沒有原文檔就無法確認哪一邊是後來的修正、哪一邊是筆誤。
- **稽核與交接會受影響**：之後若有人問「為什麼 `現在` 要寫 `現此時` 而不是 `hiān-chāi`」，當時只能回答「Canonical 表這樣寫，原始檔案不在附件裡」，不能出示原文。

### 4. 當時提出的補齊方法（二選一，歷史紀錄）

**方法 A：上傳原件（最完整，原報告建議優先）**——收到後逐筆核對 51 筆術語的證據欄與原文是否一致；確認 FUNC-002、CONV-008、CONV-016 三處衝突的原始寫法；把核對結果寫進報告並更新解析頁的缺口清單。檔名不同也沒關係，認內容不認檔名。

**方法 B：授權重建版取代**——若原件找不到，把 51 筆證據欄改寫為工作簿內可驗證的來源（辭典驗證取代），三筆待確認術語直接定案，重建版明確標示「證據已重建，原始提示檔未附」，不假裝原件存在。好處是系統自給自足，缺點是原始提示檔的脈絡找不回來。

實際結果走的是方法 A：三份原件當日晚間收到，核對與決議見 [[guides/taigi-production/verification-3-pending|三份證據核對佮三筆待確認決議]]，方法 B 未採用。

## 編者思考（推論明標，不入 claim 事實列）

推論：這份追蹤報告的價值不在「缺失」本身，而在示範證據欄指向不存在檔案時的處置順序——先量化影響（51/62）、分清生產是否受阻、再給補齊與重建兩條路。此推論為編者整理，未經查證，不作事實主張。

## 出處與回訪

- S1 原創追蹤報告（2026-12-09，私人封存，連結不入公開版，withheld 登記見 frontmatter sources）；本頁公開版已泛化帳號、路徑與裝置敘述。
- 後續核對頁：[[guides/taigi-production/verification-3-pending|三份證據核對佮三筆待確認決議]]（三份原件核對結果與三筆決議），公開連結 https://github.com/ychuang1980517-bit/jay-second-brain/blob/main/guides/taigi-production/verification-3-pending.md
- 總覽入口：[[guides/taigi-production/README|Taigi Production 總覽]]。

## 附錄：claim 對帳、留言與未解項

留言：無留言（本頁為原創報告，無留言系統，免做留言節）。

| # | claim | sources | F 等級 | 裁決 |
|---|---|---|---|---|
| 1 | 62 筆術語中 51 筆證據欄指向三份檔案（43＋9＋1，REG-002 只計一次） | S1（§1） | FU（歸屬主張，未獨立查證） | 主文歸屬層 |
| 2 | 補齊前各類別搜尋結果皆無命中 | S1（§2） | FU（歸屬主張） | 主文歸屬層 |
| 3 | 三份檔案原為其他 AI 服務時期的提示檔 | S1（§2 推測） | FU（推測） | 主文明標推測 |
| 4 | 三份原件 2026-12-09 晚間已收到並核對完畢 | S1（更新註）＋後續核對頁 | F3（單源轉述） | 主文，連核對頁 |
| 5 | 生產不受阻、受影響的是三筆待確認術語 | S1（§3） | FU（歸屬主張） | 主文歸屬層 |

未解項：檔案 2 檔名日期的推測（2026-02-26）未證實；三份原件本身不在公開庫，公開讀者只能經後續核對頁的轉述核對，無法直接開原文。

## 相關

- [[guides/taigi-production/README|Taigi Production 總覽]]
- [[guides/taigi-production/verification-3-pending|三份證據核對佮三筆待確認決議]]
- [[guides/taigi-production/analysis|Taigi Production 解析]]
