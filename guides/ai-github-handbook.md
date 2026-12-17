---
title: AI 與人協作 GitHub 指導手冊
type: guide
aliases: []
categories: [github, guide]
sources:
  - title: GitHub Flow（GitHub Docs）
    url: https://docs.github.com/en/get-started/using-github/github-flow
    accessed: 2026-12-12
    type: article
    independent: true
  - title: Managing a branch protection rule（GitHub Docs）
    url: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule
    accessed: 2026-12-12
    type: article
    independent: false
  - title: Managing security and analysis settings（GitHub Docs）
    url: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository
    accessed: 2026-12-12
    type: article
    independent: false
  - title: Contributing to open source（GitHub Docs）
    url: https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-open-source
    accessed: 2026-12-12
    type: article
    independent: false
  - title: GitHub Codespaces 功能頁
    url: https://github.com/features/codespaces
    accessed: 2026-12-12
    type: article
    independent: false
  - title: 給非技術人員的 Github 教學（Gary Chen，YouTube）
    url: https://www.youtube.com/watch?v=atqcAb7MFAM
    accessed: 2026-12-12
    type: video
    independent: true
  - title: What CI/CD do you need to know to write programs using AI?（Gary Chen，YouTube）
    url: https://www.youtube.com/watch?v=aCvEYczBVSY
    accessed: 2026-12-12
    type: video
    independent: false
  - title: 使用 GitHub Actions 實作 CI/CD、網路爬蟲（kucw.io）
    url: https://kucw.io/blog/github-actions-intro/
    accessed: 2026-12-12
    type: article
    independent: true
reviewed:
  by: Muse（阿文，2026-12-17 依 2026-12-12 研究紀錄編譯；維護者人工簽核待補）
  at: 2026-12-17
status: draft
stale_after: 2027-01-17
lang: zh-TW
quality:
  level: L1
  fact_level: F3
  publishable: false
created: 2026-12-09
updated: 2026-12-17
---

# AI 與人協作 GitHub 指導手冊

> ⚠️ 待簽核：本篇未經維護者人工簽核，`quality.level: L1`、`publishable: false`、`status: draft`；簽核前不作定版或公開宣稱，內容以查證日期與附錄等級為準。

> 本版是編譯版手冊（2026-12-17）：主文只留照做步驟與對照表，研究過程、未核實數字與矛盾移入附錄。舊版 81KB 研究報告堆積已退場，不再以研究紀錄冒充手冊。快變事實（額度、價格、產品名稱）以 as-of 2026-12-12 標示，使用前查官方文件。

## 主文：照做步驟

### 第一步：先分清四個詞

- **commit**：一次存檔點，訊息寫「改了什麼、為什麼」。
- **branch**：從 `main` 切出的獨立工作線，一組不相關變更一個分支。
- **push**：把本地 commit 送上 GitHub。
- **Pull Request（PR）**：請人（或未來的自己）審查這條分支，審過、檢查綠了才合併回 `main`。

非技術背景先建立這組心智模型再動手，順序見附錄研究摘要 [6]。

### 第二步：開 repo 時一次放好

1. `README.md`：用途、怎麼讀、怎麼貢獻。
2. `LICENSE`：授權寫明，不留猜測。
3. `.gitignore`：先擋掉金鑰、`.env`、本機產物，再開始 commit。
4. 視需要加 `CONTRIBUTING.md`、issue／PR 範本、`SECURITY.md`、`CODEOWNERS`。官方開源指南要求貢獻前先讀這些指引 [4]。

### 第三步：日常協作走 GitHub Flow

預設工作流：`main` 永遠保持可發布狀態；每項工作開短命分支；在分支上 commit；開 PR；等 CI（Lint／Typecheck／Test／Build 依專案而定）全綠；至少一人審查；合併後刪分支 [1][7]。Git Flow 只留給排程發布、多版本並行的團隊；Trunk-based 需要更成熟的 CI 與 feature flag，一般小團隊不預設採用（證據與取捨見附錄）。

AI 協作時多加三條：

- **任務先寫成 issue 或明確交代**：範圍、不要動什麼、驗收方式。AI 產出以 PR 形式回來，不直接改 `main`。
- **小 PR**：一個 PR 只做一件事，diff 人看得完。AI 寫得多不是價值，驗證得住才是。
- **人把關不可外包的清單**：公開範圍、權限與金鑰、`.github/workflows` 變更、刪除與 force push、對外發布。這些步驟 AI 可以準備，人必須核准。

### 第四步：CI 是底線，不是品質保證

在 `.github/workflows/` 放 workflow，讓 push／PR 自動跑檢查 [8]。CI 綠只證明機械檢查通過；內容正確性仍靠審查與原文核對。把每次修正盡量變成確定性檢查（lint 規則、測試、文件檢查），同一個錯不要靠人記性擋第二次。

### 第五步：保護 main

對 `main` 設 branch protection／ruleset：要求 PR 才能合併、要求狀態檢查通過、禁止 force push 與刪除 [2]。設定後實測一次「直接推 main 應被擋」，不要只看設定畫面就宣稱完成。fork 的 `main` 若是同步鏡像，不要設會擋 sync 的保護，規則只設在上游。

### 第六步：安全四件套與帳號

公開 repo 至少開啟：Dependabot alerts、Secret scanning、Push protection；程式 repo 再加 Code scanning [3]。帳號開啟 2FA 並保存 recovery codes。secret 一旦外洩：先輪換（rotate）再清歷史，只刪 commit 不夠。fork PR 預設不給 secret；agent 只給最小權限。

### 第七步：版本與發布

每次合併是 commit；打 tag 加寫 Release 才算一個版本。版號規則：加新主題升 minor、只修錯字升 patch、大改結構升 major。`index` 類入口檔的版本異動，同一 PR 同步 CHANGELOG，避免版本對不上。

### 第八步：環境與工具（需要才用）

Codespaces 是雲端託管開發環境，以 dev container 檔案做 configuration-as-code，適合 onboarding 與重現 PR 環境 [5]。額度與價格是快變事實（as-of 2026-12-12 研究紀錄），本手冊不寫死數字，使用前查官方 billing 文件。AI coding 工具同理：先確認它在哪裡執行、拿到什麼權限、產出如何審查，再談模型強弱。

## 原創轉換：QUEST 對照表

下表把本 repo 已走過的闖關步驟對照手冊章節，讀者可照順序自檢。狀態以本 repo CHANGELOG 與 index 為準（as-of 2026-12-17），其他 repo 請自行核對。

| 關卡 | 做什麼 | 手冊對應 | 本 repo 狀態（2026-12-17） |
|---|---|---|---|
| 開局 | 建公開 repo、README、讀寫驗證 | 第二步 | 已完成（v1.0.0） |
| CI | PR 自動跑文件／品質檢查，硬擋與警告分開 | 第四步 | 已上線（v2.8.0 起含品質警告） |
| 分支保護 | ruleset 要求 PR 與檢查、擋 force push | 第五步 | 已啟用並實測直接推被擋 |
| 安全 | Secret scanning、Push protection、Dependabot；帳號 2FA 為通用建議 | 第六步 | repo 三項已開 |
| 版本 | tag＋Release、CHANGELOG 同步 | 第七步 | 已補打 tag 與 Release |
| 品質閘門 | 主文＋附錄、done 與 publishable 拆狀態 | 第三步人把關 | v2.8.0 入 SCHEMA，本批自寫補強中 |

## 主張與來源對照（claim 覆蓋）

| 主文主張 | 來源 | F 等級 |
|---|---|---|
| GitHub Flow 步驟 | [1] GitHub Docs | F1 |
| 分支保護可要求 PR／檢查、擋 force push | [2] GitHub Docs | F1 |
| 安全四件套名稱與用途 | [3] GitHub Docs | F1 |
| 貢獻前先讀指引檔 | [4] GitHub Docs | F1 |
| Codespaces 為雲端環境、dev container 設定 | [5] GitHub 官方頁 | F1 |
| 新手先學 commit／branch／PR 心智模型 | [6] 教學影片（僅標題／描述／章節核對） | F3，僅作學習路徑建議 |
| CI 關卡組成與「CI 是底線」 | [7] 教學影片＋[8] 實作文章 | F2 |
| Actions workflow 放 `.github/workflows/` | [8] 實作文章 | F3（單一機構，嚴門降級） |

## 出處與回訪

[1] https://docs.github.com/en/get-started/using-github/github-flow
[2] https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule
[3] https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository
[4] https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-open-source
[5] https://github.com/features/codespaces
[6] https://www.youtube.com/watch?v=atqcAb7MFAM
[7] https://www.youtube.com/watch?v=aCvEYczBVSY
[8] https://kucw.io/blog/github-actions-intro/

## 附錄：研究證據摘要與未裁決（查證紀錄，事實等級低於主文）

### claim 對帳（主文關鍵主張）

| claim | 來源編號 | 事實等級 |
|---|---|---|
| GitHub Flow：短命分支、PR、檢查綠了才合併 | S1 | F1 |
| 分支保護可要求 PR／狀態檢查、擋 force push 與刪除 | S2 | F1 |
| 安全設定含 Dependabot alerts、Secret scanning、Push protection | S3 | F1 |
| 貢獻前先讀 README／CONTRIBUTING 等指引 | S4 | F1 |
| Codespaces 為雲端託管開發環境、dev container 設定 | S5 | F1 |
| 新手先建立 commit／branch／PR 心智模型（學習路徑建議） | S6 | F3（僅標題／描述／章節核對） |
| CI 是底線而非品質保證、workflow 放 .github/workflows/ | S7、S8 | F2 |
| 本 repo QUEST 狀態（CI／ruleset／安全三項／tag） | 本 repo CHANGELOG／index（非外部來源） | F3（自家紀錄，引用前查 repo 現況） |

目的：保留 2026-12-12 研究的證據與矛盾，不讓研究過程冒充手冊知識。附錄主張未經主文等級查證者標 F3／FU。

- **影片證據限制（F3）**：原研究 6 支 YouTube 影片只核對頻道、時長、標題、描述與章節，未取得完整逐字稿；凡描述未列的細節不編造。主文因此只引用其學習路徑與概念順序，不引用片中未核實數字。
- **產量自述（FU）**：研究中「每月合併逾 10,000 PRs」「個人 2,500 PRs／月」等為團隊／個人自述，第三方口徑不一（約 2,000、2,462 並存），不可當可複製保證，已移出主文。
- **額度與價格（FU，快變）**：Codespaces／Actions 免費額度在原研究不同來源寫法不一且計費方式已變，主文改為不寫死、查官方 billing。
- **舊系列時效（F3）**：iThome 鐵人賽 2021／2024 兩系列的觀念（Actions、Codespaces、安全）仍可參考，但產品名稱、方案與定價已變動，主文不逐日複述，查現行官方文件。
- **AI 產品區分（FU）**：原研究對各家 AI coding 產品的版本與價格多來自第三方指南站，未逐一開官方頁核對，主文只留「先確認執行位置、權限、審查方式」的通用原則。
- **權限風險（F3）**：PR／issue 隱藏指令劫持 CI agent 的案例來自 2026 年第三方研究整理，主文只採其防禦原則（最小權限、workflow 變更逐行審、fork 不給 secret），案例細節待開原文再入主文。
- **未裁決清單**：①各 AI coding 工具現行版本／價格官方核對；②Codespaces／Actions 現行額度；③維護者人工簽核（硬門檻第 4 項）待補，簽核前本篇分級為 L1（內容成熟度評估為 L2 候選）、publishable: false、status: draft，非定版宣稱。

相關頁面：[[guides/ai-team-free-record]]

## 相關

- [[notes/ai-tools/gradient-descent-to-mingpt]]
- [[guides/ai-team-free-record]]
