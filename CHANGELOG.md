# Changelog

## v2.8.0 — 2026-12-17

- 知識品質制度上線（2026-12-17 台灣文化 43 篇全面品質檢討：達標 0、堪用待補 13、不及格 30）：`SCHEMA.md` 新增「知識品質分級與條目完成定義」——雙軸分級（流程 L0 攝入卡／L1 查核備忘／L2 編譯知識 × 事實 F1–F4／FU，主文只收 L2×F1／F2）、條目結構主文（查證知識）＋附錄（查證紀錄／矛盾辯論／未裁決，事實等級分開寫明目的，矛盾點可作思考分支）、歷史異說保留原則、硬門檻四項（claim 覆蓋 100%、≥2 獨立來源、原創轉換 ≥1、人工簽核）、深度／追溯／重用三查、每批上限 3 篇、done 與 publishable 拆狀態、授權清理／來源封存快照／台語改寫閘門／讀者糾錯入口四項補漏閘門。
- `index.md` 版本升 v2.8.0，與本檔一致；台灣文化不及格 30 篇狀態標「待重寫」、堪用 13 篇標「待補」，加品質檢討說明段。30 篇待重寫正文頂加警示「本篇為查證摘要，待擴寫為知識條目（2026-12-17品質檢討）」。
- `scripts/check_docs.py` 新增品質機械檢查警告（warn-only，不硬擋、不入私人 pattern）：主文字數下限、sources 筆數 <2、Facebook-only 來源、缺出處與回訪／附錄小節、`type: synthesis` 但主文 <300 字；原硬擋邏輯（受控詞彙、版本一致、斷鏈、密鑰形狀）不變。

## v2.7.0 — 2026-12-16

- AI 與工具批次 1 七頁入 `notes/ai-tools/`（LaMDA 意識與圖靈測試、Gemini Notebook 來源錨定、The A.I. Dilemma 論述分級、梯度下降到 minGPT、蘇格拉底式 AI 家教、Johansson 聲音爭議、程式當外文學），index 第 57–63 項。逐件 AI 團隊顧問查證、公開原文定稿、顧問知識入附錄；publish_gate 兩關完成，第二關 P0 全修（缺席推論改查核範圍表述、預測判定三態、數字核對原文、內部工作紀錄移除），修訂稿 grep 私人 pattern 零命中。軟體現況頁設 stale_after（2027-03-16 至 2027-12-16），由健檢列管複查。
- `index.md` 版本升 v2.7.0，與本檔一致。

## v2.6.0 — 2026-12-16

- PR #10 merge：台灣文化批次 4 十篇入 `notes/taiwan-culture/`（普通話語言政策、三月八日援軍、母語權利、台灣棒球原住民、吳聰敏經濟四百年、古地名地圖、三月大屠殺口述、吳聰敏課程頻道、國籍命令平埔、客人不是客家人），index 第 47–56 項。照 v2.4.1：sources 物件格式、四類 categories、留言遮名、出處與回訪 10/10，publish_gate 第一關 grep 私人 pattern 零命中；首審事實三項與來源標準修正後再審 merge。已知 P2：古地名地圖公開機構來源待補、棒球篇主題互連待補。
- `index.md` 版本升 v2.6.0，與本檔一致。

## v2.5.0 — 2026-12-16

- PR #9 merge：台灣文化批次 3 九篇入 `notes/taiwan-culture/`（黑熊學院、林宅血案、東本願寺、二二八前夕、張超英、陳澄波遺書、228 民俗、楊逵二二七、台灣民主歌曲），index 第 38–46 項；在世個人抗爭自述一篇依維護者決定只留私人、未入公開。照 v2.4.1：sources 物件格式、四類 categories、留言遮名、出處與回訪 9/9，publish_gate 第一關 grep 私人 pattern 零命中，事實抽查修正後 merge。
- `index.md` 版本升 v2.5.0，與本檔一致。

## v2.4.1 — 2026-12-16

- PR #7 merge：`notes/taiwan-culture/` 24 篇 sources 全轉物件格式（33 筆，原 31 筆 URL 全保留、總覽補登 2 筆）、categories 四類重標、新 9 篇補 type／aliases／reviewed、wikilinks 全雙向、留言遮名修正、出處與回訪 24/24；已知缺口列 P2 追蹤。
- `SCHEMA.md` 新增 map_entries 時期／區域詞彙表 v1：時期 id 對照（`prehistoric` 子層、`protohistoric` 原史標籤層、`dutch-spanish`、`ming-zheng`、`qing`、`japanese-era`、`postwar-roc` 顯示名保留使用者用詞並註明專業對應與爭議）、政權軸＋族群軸雙軸、region id 前綴慣例、詞彙表版本化治理、欄位最小集與名稱對照、region_ids 隨批次回補健檢列管。
- `SCHEMA.md` 清除 log.md 文字殘留：公開 repo 現無 log 檔，決策紀錄改記 CHANGELOG 與 PR 說明，log 檔標明未來規劃。
- `index.md` 版本升 v2.4.1，與本檔一致。

## v2.4.0 — 2026-12-16

規則修正（依 repo 規則盤點與維護者同意事項）：

- `SCHEMA.md` 公布 categories 受控詞彙表：台灣四類 `taiwan-history`／`taiwan-culture`／`taiwan-literature`／`taiwan-art`（兼具多列、資料夾不拆），並納入現有其他領域詞彙與新詞彙新增流程。
- `SCHEMA.md` 定 sources 物件格式（title／url／accessed／type）為新批次標準，正文設「出處與回訪」小節；留言精華採遮名規則，不寫一般留言者全名。
- `SCHEMA.md` 來源交接改為「來源先經私人佇列交接」，不重建公開 inbox；Lint 新增版本一致性檢查（index 版本異動的同一 PR 必須同步 CHANGELOG）。
- `README.md` 結構清單補 `notes/taiwan-culture/`；貢獻規則補 fork 先 sync、公開 index 由上游維護、推公開必經 publish_gate 兩關。
- `guides/ai-team-free-record.md` 補註五家用法依任務調整、不寫死，內容查核與公開守門分工不同。

## v2.3.0 — 2026-12-16（補登）

- 新增 `guides/ai-team-free-record.md`「五家 AI 免費版實測紀錄與分工建議」，index 第 37 項。
- `notes/taiwan-culture/` 台灣歷史文化筆記共 24 篇入 index（第 13–36 項），categories 依內容分 taiwan-history／taiwan-culture、兼具雙類。

## v2.0.0–v2.2.0 — 2026-12-15～16（補登）

- 公開版重建為乾淨公開 repo，內容經公開前驗證後分批加入；index 版本逐步升至 v2.3.0，期間 CHANGELOG 未同步，本次一併補登對齊。

## v1.5.0 — 2026-12-12（補登）

- 新增 `SCHEMA.md`：frontmatter 最小集、wikilinks、來源追溯與 Lint 規則生效。

## v1.1.0 — 2026-12-09（進行中）

第二大腦其他內容分類並推入。

- 新增 `index.md`：第二大腦總目錄，分類與全部 7 項內容對照表。
- 新增 `notes/second-brain/how-to-build-second-brain.md` 精華版、 `notes/ai-cli/fcc-team-integration.md`、`notes/ai-cli/herdr-multi-agent.md`、`notes/ai-cli/herdr-roles-dispatch.md` 精華版。
- 新增 `notes/cross-machine/tailscale-herdr-muse-chatgpt-antigravity.md` 全文、`notes/ai-tools/desktop-commander-mcp-gemini.md` 全文。
- 更新 `README.md`：結構改為分類版。

2026-12-09 M5 已完成：手冊已寫入 Notion（已整理）並加入 NotebookLM 當第 7 個來源，兩題驗證通過，Notion NotebookLM 已打勾，index.md 第 7 項已改為三邊已同步。

2026-12-09 M2、M3 已完成：4 篇 Notion 全文照原文搬入 GitHub，index.md 第 1-4 項已改為全文已推。

待做：無，M1 至 M5 皆已完成；下一則新知識走 M6。

## v1.0.0 — 2026-12-09

第一版，第二大腦公開 repo 正式開始。

- 新增 `guides/ai-github-handbook.md`：AI 與人協作 GitHub 指導手冊，含 6 支影片、GitHub Actions、Codespaces、iThome 鐵人賽 2024 年 30 篇與 2021 年 30 篇的整理與交叉檢查。
- 更新 `README.md`：說明第二大腦用途、結構與版本規則。
- Level 0 已破關：公開 repo 建立、README、讀取與寫入驗證通過。

### 已知限制

- 影片無完整逐字稿，摘要以標題、描述、章節為準。
- 部分數字與價格為自述或第三方整理，未獨立證實。
- 2021 年與 2024 年鐵人賽部分內容已過時，內文已標示，須以現行官方文件為準。
