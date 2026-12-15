---
title: Taigi Production 台語文專業產品
type: guide
aliases: []
categories: [taigi, taigi-production]
sources: []
status: active
lang: zh-TW
created: 2026-12-10
updated: 2026-12-13
---

> 來源說明：原創方法文件，無外部來源；辭典查證來源見內文 ChhoeTaigi 與教育部《臺灣台語常用詞辭典》。
# Taigi Production 台語文專業產品

這是 Taigi Production 的規則、解析與校對報告，2026-12-10 推入第二大腦。
目標：產出忠實、自然、可直接使用的台語文（Hanlo，漢字為主），讓其他 AI 也能照同一套規則輸出台語文。

## 輸出規則摘要

- **輸出用台語文 Hanlo，漢字為主**；功能詞、助詞、語法標記用 POJ 白話字，**不用台羅**。
- **只做 Eng → Taigi**，不直接做 Mandarin → Taigi。華文直轉容易帶華語思維，產生華式台語文。
- 華文原文：簡單的先在內部轉英文意思再翻台語，並加註是華文來源；較難的先用 Claude、ChatGPT、Gemini 翻英文，Muse 再統整萃取後翻台語。
- 優先順序：意思 → 語用適切 → 自然台語表達 → 文法 → 術語證據 → 正字法 → 格式。
- 術語以詞彙庫 `02_CANONICAL_TERMS` 為準（62 筆全 Approved，見本目錄外的本地詞彙庫說明）。
- 查證優先本地詞彙庫，再走 ChhoeTaigi → 教育部《臺灣台語常用詞辭典》。不編造漢字、不憑聲音猜漢字。
- 蟑螂的正確台語是虼蚻 `ka-choa̍h`，不可直讀華文音。

## 檔案清單

| 檔案 | 說明 |
| --- | --- |
| `Taigi_Production_Specification_v2.0.0_Stable.md` | 產品規範 v2.0.0 Stable，11 章 48 條，最高權威 |
| `Taigi_Production_Runtime_instructions.md` | 執行期指令 10 節 |

