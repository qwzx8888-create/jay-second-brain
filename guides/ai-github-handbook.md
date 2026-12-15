---
title: AI 與人協作 GitHub 指導手冊
type: guide
aliases: []
categories: [github, guide]
sources:
  - url: https://www.youtube.com/watch?v=NtNOk1o6ru8
    accessed: 2026-12-12
  - url: https://www.youtube.com/watch?v=bWUUHBVg-7E
    accessed: 2026-12-12
  - url: https://www.youtube.com/watch?v=OPAdcgNb4ts
    accessed: 2026-12-12
  - url: https://www.youtube.com/watch?v=aCvEYczBVSY
    accessed: 2026-12-12
  - url: https://www.skool.com/gary-chen
    accessed: 2026-12-12
  - url: https://www.youtube.com/watch?v=l_xDqUm0MDQ
    accessed: 2026-12-12
  - url: https://developer.tenten.co/pstack-verification-agent-merge
    accessed: 2026-12-12
  - url: https://skip.watch/en/6puKyBbZEGY
    accessed: 2026-12-12
  - url: https://www.bundle.app/en/technology/bir-muhendis-dogrulamayla-ayda-2-bin-pryi-uretime-aldi-7e689761-f057-401a-8ba8-23b29e5c7dc1
    accessed: 2026-12-12
  - url: https://www.youtube.com/watch?v=atqcAb7MFAM
    accessed: 2026-12-12
  - url: https://kucw.io/blog/github-actions-intro/
    accessed: 2026-12-12
  - url: https://github.com/features/codespaces
    accessed: 2026-12-12
  - url: https://docs.github.com/en/billing
    accessed: 2026-12-12
  - url: https://ithelp.ithome.com.tw/users/20091494/ironman/7995
    accessed: 2026-12-12
  - url: https://ithelp.ithome.com.tw/users/20091494/ironman/4464
    accessed: 2026-12-12
  - url: https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-open-source
    accessed: 2026-12-12
  - url: https://docs.github.com/en/get-started/using-github/github-flow
    accessed: 2026-12-12
  - url: https://dev.to/mathiaspaulenko/git-branching-strategies-compared-gitflow-github-trunk-7bj
    accessed: 2026-12-12
  - url: https://blog.amsayed.dev/blog/git-part-4
    accessed: 2026-12-12
  - url: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule
    accessed: 2026-12-12
  - url: https://dev.to/kalemi/is-github-actions-free-9g0
    accessed: 2026-12-12
  - url: https://www.runners.io/blog/is-github-actions-free
    accessed: 2026-12-12
  - url: https://codeant.ai/blogs/github-copilot-code-review
    accessed: 2026-12-12
  - url: https://www.erol.ca/github-copilot-code-review/
    accessed: 2026-12-12
  - url: https://prlens.dev/guides/how-to-review-copilot-coding-agent-pull-requests
    accessed: 2026-12-12
  - url: https://dev.to/attilaalbert/put-an-ai-coding-assistant-in-your-pull-requests-claude-code-github-actions-set-up-safely-3n0p
    accessed: 2026-12-12
  - url: https://omniscio.com/guides/claude-code-action-pr-review
    accessed: 2026-12-12
  - url: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository
    accessed: 2026-12-12
  - url: https://github.com/github/docs/blob/main/content/search-github/github-code-search/understanding-github-code-search-syntax.md
    accessed: 2026-12-12
  - url: https://linuxize.com/cheatsheet/github-cli
    accessed: 2026-12-12
  - url: https://devhints.io/gh-cli
    accessed: 2026-12-12
  - url: https://cli.github.com/manual/
    accessed: 2026-12-12
  - url: https://musecodes.io/（第三方指南站
    accessed: 2026-12-12
  - url: https://musecodes.io/
    accessed: 2026-12-12
  - url: https://github.com/meta-models/meta-model-cookbook
    accessed: 2026-12-12
  - url: https://dev.meta.ai/install.sh
    accessed: 2026-12-12
  - url: https://hackernoon.com/why-ai-agent-security-starts-with-permissions-not-prompts
    accessed: 2026-12-12
  - url: https://dev.to/anna_danilec/how-llms-are-creating-new-security-risks-in-cicd-pipelines-103b
    accessed: 2026-12-12
  - url: https://dev.to/anas_issath/your-ai-coding-agent-is-your-new-attack-surface-43bb
    accessed: 2026-12-12
  - url: https://musecodes.io/（非
    accessed: 2026-12-12
  - url: https://dev.meta.ai
    accessed: 2026-12-12
  - url: https://ithelp.ithome.com.tw/rss/series/4464
    accessed: 2026-12-12
  - url: https://www.sysseder.com/2026/05/github-deep-dive-part-1-repositories_01698207151.html
    accessed: 2026-12-12
status: active
stale_after: 2027-03-12
lang: zh-TW
created: 2026-12-09
updated: 2026-12-12
---

# AI 與人協作 GitHub 指導手冊

> 版本：v1.0.0（2026-12-09）｜狀態：第一版，邊做邊實驗、邊驗證邊修正
> 來源：6 支 YouTube、kucw.io GitHub Actions、GitHub Codespaces 官方頁、iThome 鐵人賽 2024 年 30 篇與 2021 年 30 篇，另經 Claude、ChatGPT、Gemini、Grok、Perplexity 五家 AI 交叉檢查。
> 注意：影片無完整逐字稿，摘要以標題、描述、章節為準；部分數字與價格為自述或第三方整理，未獨立證實，不可當成保證；過時內容已在內文明確標示，須以現行官方文件為準。
> 網頁版手冊：見 Muse 內的「AI與人協作GitHub指導手冊」空間；本檔為同一份內容的 Markdown 版，方便其他 AI 直接讀取。

# AI（Muse + 其他 AI）與人協作 GitHub 指導手冊 — 研究報告

> 語言：繁體中文｜研究日期：2026-12-09（使用者時區 CST）｜閱讀方式：`index` = 以搜尋/文字擷取讀取；`verified live` = 研究瀏覽器實際開啟頁面核對
> 重要方法說明：6 支 YouTube 影片皆已實際開啟核對頻道、時長與觀看數，但**未取得完整逐字稿/字幕**（載入時多支播放器顯示 Subtitles/closed captions unavailable），因此影片摘要只以**標題、描述、章節標題**為準；凡描述中未列出的細節（如第一支影片「6 種玩法」的具體名稱）一律不編造，標為「未在文字中列出」。

## Summary（結論先行）

- **最適合的預設工作流是 GitHub Flow + 強 CI 關卡**：`main` 永遠可部署、短命分支、每組不相關變更獨立分支、開 PR、Lint/Typecheck/Test/Build 全綠、至少一人審查、合併後部署。Git Flow 只留給排程發布/多版本並行的團隊；Trunk-based 則要求更成熟的 CI 與 feature flag。依據：GitHub 官方 GitHub Flow 文件與分支策略比較來源。
- **AI 的價值不在「寫得多」，而在「驗證得住」**：Lauren Tan / pstack 與 Gary Chen 的 CI/CD 影片指向同一結論——把每次修正變成確定性檢查（架構 → Lint/測試 → Skill/規則 → 人工審查，越下面越可靠），CI 只是品質底線，另需 Playwright、LLM-as-a-judge、人工驗收等第二道防線。Tan 團隊自述每月合併逾 10,000 PRs、revert 率 0.98%→0.47%，個人 2,500 PRs/月則為**自述數字且第三方口徑不一（約 2,000、2,462 並存），不可當成可複製的保證**。
- **Muse 要分清楚兩個產品**：Meta Muse 是消費者個人助理（辦雜事），**寫程式要用 Muse Code**（終端 coding agent、Muse Spark 1.3、多 agent 平行、各據獨立 git worktree、完整 event log 可審計）。價格與版本資訊來自第三方指南站，須到 `dev.meta.ai` 再驗證。
- **AI 協作的最大風險是權限，不是提示詞**：2026 年研究顯示，PR 標題/issue 內的隱藏指令可劫持在 GitHub Actions 內跑、有憑證的 agent，導致命令執行與 API key 外洩。因此：agent 只能拿最小權限、`.github/workflows` 的變更要人類逐行審、fork PR 預設不給 secret、secret 外洩先輪換再清歷史。
- **新手路徑建議**：先看 Gary Chen 給非技術人員的影片（19:15）建立 commit/push/branch/PR/worktree 心智模型 → 再看 TechShrimp 42:49 實戰建立 Git 觀念 → 照本報告 §4 的新手 SOP 跑一次「開 issue → 小分支 → 小 PR → 等 CI → 人審 → 合併」。

---

## 1. 使用者指定來源逐一摘要

### 1.1 YouTube — 松小鼠呀《这个地表最强的网站，普通人如何玩转 Github？》

- 連結：https://www.youtube.com/watch?v=NtNOk1o6ru8
- 實況核對（verified live）：頻道「松小鼠呀」（12.2K 訂閱）、時長 12:17、480K 觀看、約 1 個月前、6.4K 讚。
- 重點（描述，index）：GitHub 是全球最大開源社群、AI 時代的萬能寶庫；免費 AI 工具、自動化工作流、軟體平替、英語/考研/求職學習資料、免費電子書/PPT/履歷模板；影片帶觀眾從零玩轉 GitHub，掌握 **6 種寶藏玩法**，並介紹下載與使用、借助 AI 最大化利用海量資源；**即使完全不懂程式也能上手**。
- 章節：00:00 10 分鐘玩轉萬能網站｜01:00 什麼是 GitHub｜01:30/01:54/02:56/03:49/04:27/05:15 玩法一至六｜06:36 如何看懂專案倉庫、下載安裝｜08:25 AI 時代如何最大化利用 GitHub｜10:26 GitHub 的靈魂。
- 適用情境：完全新手、想把 GitHub 當「免費資源庫/AI 工具箱」用的非工程師；作為建立興趣的第一支片。
- 注意事項：**6 種玩法的具體名稱未出現在標題/描述/章節文字中**，本報告不臆測；片中推薦的個別專案是否仍維護、是否安全，需逐一檢查星數、最近更新、issue 活躍度與授權。另描述附有商業推廣（財富自由小程式、AudioAI），與教學內容無關。

### 1.2 YouTube — 技术爬爬虾 TechShrimp《Git+Github核心概念大串讲，从零到一全攻略，详细实战教程》

- 連結：https://www.youtube.com/watch?v=bWUUHBVg-7E
- 實況核對（verified live）：頻道「技术爬爬虾 TechShrimp」（136K 訂閱）、時長 42:49、77K 觀看、6 個月前、1.9K 讚。
- 重點（描述，index）：動畫講解 + 實戰演示，一次講清所有核心概念。先從**本地 Git 倉庫**講提交、分支、分區，再引入**遠端倉庫**，詳解 GitHub 網站基礎用法、**多人協作**與**在開源專案貢獻程式碼**。另有會員頻道自製課程《小白玩转Git/Github，全功能精讲》。
- 章節：00:00 引言｜00:50 Git 與 GitHub 是什麼｜03:57 實戰準備｜08:29 Commit 提交｜14:17 Branch 分支｜17:50 Worktree｜20:51 Git 分區｜23:25 遠端倉庫實戰｜27:32 GitHub 入門｜32:29 GitHub 多人協作。
- 適用情境：想一次建立正確心智模型的新手/轉職者；已會一點 Git 但分不清本地/遠端、worktree 用途者。42 分鐘適合當「週末一次看完」的基礎課。
- 注意事項：片長較長，建議搭配實作（邊看邊開一個練習 repo）；worktree 一節對 Vibe Coding / 多 AI 平行開發特別有用（見 §3）。

### 1.3 YouTube — Agent 煉金術士《SpaceXSI Principal Engineer: How to Make AI Write Less Slop》

- 連結：https://www.youtube.com/watch?v=OPAdcgNb4ts
- 實況核對（verified live）：頻道「Agent 煉金術士」（12.6K 訂閱）、時長 9:32、1.1M 觀看、3 週前、8.5K 讚。
- 重點（描述，index）：轉述 SpaceXSI Principal Engineer **Lauren Tan（@poteto）**在 **AI Engineer Code Summit 2026** 的演講 **"All Code Is Slop (Except Mine)"**；中文旁白，描述稱可開 CC 看英文字幕。核心論點：大家抱怨 AI 寫的程式是 slop，但 **slop 從來不只由 AI 寫；AI 只是放大你程式碼庫既有的環境**。她團隊每月合併 **逾 10,000 PRs，revert 率從 0.98% 降到 0.47%**。方法四步：**把每次修正變成確定性檢查、禁掉容易誤用的東西、把驗證做對、最後才建 software factory**。
- 章節：0:00 誰覺得別人的程式是 slop｜0:36 Slop 從不只由 AI 寫｜1:19 AI 會複製你的程式碼庫｜1:49 產出 100 倍時品質會怎樣｜2:37 183 個 timer 的教訓｜3:05 糾正 agent 的倒金字塔｜4:17 直接禁掉易誤用的東西｜5:06 驗證是最重要的一步｜6:38 成果：10,000 PRs，revert 率減半｜7:44 別急著建 software factory｜8:37 "Except mine" 變成 "except yours"。
- 適用情境：團隊負責人、想從「逐行審 PR」升級為「建驗證系統」的中階以上工程師；與 1.5 的 pstack 影片對讀。
- 注意事項：這是**轉述/解說影片**，非演講原片；10,000 PRs 與 revert 率為描述中的團隊自述數字，未在本研究中取得原始演講投影片逐項核對；描述稱有英文字幕，但實況載入時播放器顯示 CC unavailable——字幕可用性**需再驗證**。

### 1.4 YouTube — Gary Chen《What CI/CD do you need to know to write programs using AI?》

- 連結：https://www.youtube.com/watch?v=aCvEYczBVSY
- 實況核對（verified live）：頻道「Gary Chen」（117K 訂閱）、時長 13:51、114K 觀看、2 週前、1K 讚；標題在頁面顯示為截斷的英文標題，中文大意為「用 AI 寫程式要懂哪些 CI/CD？新手一支片看懂」。
- 重點（描述，index）：AI 寫完功能常說「等 CI 通過再合併」，但 CI 到底檢查什麼？影片以作者的記帳軟體走過**分支 → 開 PR → CI 檢查 → 合併 → CD 部署**五步；拆解三道基本關卡 **Lint、Typecheck、Test、Build**（描述寫「三個基本關卡」卻列四項，原文如此）；再以真實 GitHub 畫面示範；進階關卡談 **Playwright 與 LLM as a judge**；結論是 **CI 只是品質控管的底線**。
- 章節：0:00 AI 說要等 CI｜0:44 開發流程五步｜3:44 CI 檢查清單｜7:36 GitHub Actions｜10:20 進階關卡｜12:12 兩道防線。
- 適用情境：Vibe Coding 新手第一次聽到「CI 沒過不能合併」時；要為自己的 repo 設第一條 Actions workflow 之前。
- 注意事項：完整文章與提示詞模板放在作者 Skool 社群（描述連結 https://www.skool.com/gary-chen），本研究未加入/核對該付費社群內容；「三 vs 四道關卡」的數字出入以影片實際口播為準，本報告僅照錄描述。

### 1.5 YouTube — Gary Chen《A Deep Dive into pstack! How to Let AI Fully Automate Your Work》

- 連結：https://www.youtube.com/watch?v=l_xDqUm0MDQ
- 實況核對（verified live）：頻道「Gary Chen」（117K 訂閱）、時長 26:39、117K 觀看、1 個月前、2K 讚。
- 重點（描述，index）：SpaceX AI 工程師 Lauren Tan 自述**一個月自己合併 2,500 個 PRs**；拆解其開源 **pstack**：在**規劃、實作、驗收**三階段如何讓 AI 第一次就做對、如何讓 AI 在她睡覺時自動合併、錯誤如何變成系統可預防的規則；最後對比 **Matt Pocock 的 skills**，總結**一般人可跟的六步驟**。
- 章節：0:00 一個月 2,500 PRs｜1:01 Lauren 是誰｜1:56 pstack 安裝與設定｜3:44 Planning: how, why, sharpen｜6:28 Implementation: architect, arena, tdd｜8:06 Verification: 三個檢查點｜11:31 睡覺時自動合併｜13:28 強化環境｜15:53 平行派發與自動下單｜18:11 信任曲線｜20:24 pstack vs. Matt｜22:48 一般人的六步檢查清單。
- 補充核對（index，第三方整理）：pstack 是開源 Cursor plugin；修正層級為倒金字塔——**架構（讓錯誤寫不出來）> Lint/測試（CI 攔截）> Agent skill/規則 > 人工 code review（最弱）**；關鍵是 **verification skill**（agent 能啟動 app、像使用者一樣實際操作、拉 trace/heap snapshot 來除錯），以及由「沒寫程式的 verifier agent」組成的驗證群；寫 PR 的 agent 不憑自己的判斷合併，須獨立驗證 + CI 在 rebase 後通過。來源：https://developer.tenten.co/pstack-verification-agent-merge ；https://skip.watch/en/6puKyBbZEGY
- 適用情境：已有 CI、想把 AI 從「幫寫程式」升級為「自動化交付」的中階/團隊；不適合第一天就照搬——沒有 verification skill 與可快速重建的環境，自動合併等於自動出包。
- 注意事項：**2,500 PRs/月是自述數字，且第三方整理的口徑不一**（另有約 2,000/月、2,462 之說，見 https://www.bundle.app/en/technology/bir-muhendis-dogrulamayla-ayda-2-bin-pryi-uretime-aldi-7e689761-f057-401a-8ba8-23b29e5c7dc1 ），多為維護型小 PR；不可當成一般團隊可複製的產量保證。pstack 版本與技能數量（某版本 0.15.9：26 workflow skills、24 principle skills、23 playbooks、2 subagents）出自第三方，須以 pstack 官方 repo 再驗證。

### 1.6 YouTube — Gary Chen《給非技術人員的 Github 教學，Vibe Coding 必學的基礎技能》

- 連結：https://www.youtube.com/watch?v=atqcAb7MFAM
- 實況核對（verified live）：頻道「Gary Chen」（117K 訂閱）、時長 19:15、296K 觀看、4 個月前、9.3K 讚。
- 重點（描述，index）：給**沒有程式背景、卻迷上用 AI 寫程式**的人。當 Claude 或 Cursor 一直問要不要 **commit、開 branch、發 PR**，卻不知道那是什麼時看這支。白話 + 實際案例一次搞懂 Git 和 GitHub：從**存檔、上傳、分支**，到**讓多個 AI 平行開發**，還有**程式被改壞時該怎麼救**，看完就能聽懂 AI 在說什麼，用 AI 開發更踏實。
- 章節：0:00 AI 問的術語是什麼｜1:02 GitHub 和 Git 的差別｜3:21 commit 與 push｜6:11 clone、pull 與 branch｜10:42 worktree 與 PR 合併｜15:53 改壞怎麼救、總結。
- 適用情境：**所有非技術背景的 Vibe Coding 使用者第一支必看片**；團隊裡 PM/設計/營運要跟工程師協作 GitHub 時的共同語言課。
- 注意事項：「改壞怎麼救」一節是關鍵——新手最常做的錯事是直接在 `main` 上改、或把壞掉的 commit 推上去；正確習慣是：壞掉先別慌，用分支隔離、看 PR diff、必要時 revert（詳見 §2 與 §3 SOP）。

### 1.7 kucw.io《免費仔萬歲！使用 GitHub Actions 實作 CI/CD、網路爬蟲》

- 連結：https://kucw.io/blog/github-actions-intro/
- 重點（index，全文已讀）：GitHub Actions 是 GitHub 的自動化整合服務——可自由指定「當 commit 被 push 到某 repo 時，GitHub 要做什麼事」；最初目的就是 **CI/CD（持續整合/持續部署）**。常見用法：push 後自動跑單元測試、ESLint/SonarCube 檢查、部署到 dev 環境。
- 實作要點：repo 內建 `.github/workflows/`，放一個 `demo-github-action.yml`（檔名可自取，每檔即一個 action）；範例以 `on: push` + `workflow_dispatch`（手動執行）觸發，job 跑在 `ubuntu-latest`。看到別人的 repo 有 `.github/workflows`，就代表它用了 Actions。
- 爬蟲魔改：利用 `on: schedule: cron: "55 12 * * *"`（UTC 12:55 = 台灣 20:55）定時觸發；流程為 checkout → setup-python 3.10 → `pip install requests` → 跑 `crawler.py` → 把結果 `git add/commit/push` 回 repo；一個 repo 同時包辦**爬蟲程式、定時執行、存數據**三件事。作者自述已穩定跑 2 個多月，失敗時 GitHub 會寄信通知。
- 免費額度（原文寫作時）：public repo 完全免費；private repo 每月 2,000 分鐘免費；作者每天同時跑 4 個爬蟲，每月約 480 分鐘。**時效提醒**：2026 年 GitHub 計費已改為美元額度（Free $12，約等於 2,000 標準 Linux 分鐘；見 §2），舊說法僅供理解，不可直接當成現行帳單依據。
- 注意事項：原文範例把 YAML 的 `branches` 寫成 **`branchs`**，疑似筆誤——照抄可能不生效，實作時請以官方文件為準；把爬蟲結果直接 commit 回 repo 適合小量數據，大量/敏感數據應改用 artifact、資料庫或物件儲存，不要把 secret 寫進 workflow。

### 1.8 GitHub 官方《GitHub Codespaces》功能頁

- 連結：https://github.com/features/codespaces
- 重點（index）：Codespace 是**雲端託管的開發環境**；以 **dev container 檔案做 configuration-as-code**，為專案所有使用者建立可重複的設定。VM 規格 2 核至 32 核；可從瀏覽器或 VS Code / IntelliJ 連線。進入點：範本、repo 新功能、開啟中的 PR（看進行中的工作）、歷史上某個 commit（在特定時間點查 bug）、VS Code；JetBrains / JupyterLab 在頁面寫作時為 beta。
- 免費與權限：個人 Free 帳號每月 **120 core hours（即 2 核 60 小時）+ 15 GB 儲存**；組織需先啟用，並可控哪些 repo/使用者可用；**不可自行託管（cannot be self-hosted）**；學生可經 GitHub Student Developer Pack 免費使用。個人免費額度文字在頁面兩處一致（120 core hours / 每月免費 60 小時）。
- 適用情境：新成員 onboarding（不用在本機裝環境）、審 PR 時直接開一個跟 PR 一樣的環境重現問題、電腦效能不足或想換電腦不中斷開發。
- 注意事項：頁面部分文字明顯過時（如 LinkedIn Learning 免費至 2023 年 2 月），價格/額度請以 https://docs.github.com/en/billing 與 Codespaces 文件為準；用 Codespaces 跑 AI agent 時，secret 仍應走 Codespaces secrets/環境變數，不要寫進 repo（見 §2 安全）。

### 1.9 iThome 鐵人賽 7995（2024）— Duran Hsieh《現代化應用程式開發與維運 - GitHub Codespace 與 GitHub Copilot》

- 連結：https://ithelp.ithome.com.tw/users/20091494/ironman/7995 （30 篇，14 人訂閱；分頁 `?page=2`、`?page=3` 已讀）
- 系列定位（系列頁，index）：Codespace 與 Copilot 是近代開發與維運兩大趨勢——開發者能隨時建構一個**安全、可配置、專用的雲端開發環境**，且有 AI 程式助手協助寫程式，讓人專注於問題解決與協作；開發者體驗、雲端服務、敏捷管理、CI、CD，加上生成式 AI，是「一站式軟體開發維運流程」正在成形的拼圖。
- 30 篇主題與核心技巧：

| Day | 主題 | 核心技巧/要點 |
|---|---|---|
| 1 | 前言 | 系列地圖：Codespaces + Copilot |
| 2 | 隨開即用的開發環境 GitHub Codespace | Codespace = 雲端式開發環境，以 Dev Container 提供 |
| 3 | 開始使用 Codespace 與生命週期 | 可經 GitHub.com、VS Code、GitHub CLI 建立 Codespace |
| 4 | Codespace 延伸模組與個人化設定 | VS Code 擴充、個人化設定跟著走 |
| 5 | 啟動第一個 Node.js 應用程式 | 以官方範例 haikus-for-codespaces 實作 |
| 6 | 協作功能 Live Share | 在 Codespace 內多人即時協作 |
| 7 | Dev Container 介紹 | Dev Container = 提供完整開發環境的 Docker container |
| 8 | 各項管理功能說明 | Codespace 的管理面（對照桌面版 VS Code 的差異） |
| 9 | 環境變數與秘密管理 | 單一 Codespace 可沿用本機方式（如 `~/.bashrc`）；秘密不要寫死 |
| 10 | 安全最佳實踐 | Codespace 已有防護，但仍需理解安全架構與最佳實踐 |
| 11 | 問題排除與災難復原 | 平時就要知道復原機制與指南，有備無患 |
| 12 | Prebuild 介紹 | 預先建置 Codespace，改完 `devcontainer.json` 後加速啟動 |
| 13 | 透過 VS Code 使用 Codespace | 除瀏覽器外，可從 VS Code / JetBrains IDE 連線開發 |
| 14 | AI Pair Programming — GitHub Copilot | Copilot 是「世界第一個規模最大的 AI 開發人員工具」，目標是用更少精力更快寫程式 |
| 15 | Copilot 訂閱方案與功能說明 | 訂閱方案與功能對照（2024 年資訊，定價須再驗證） |
| 16 | 在 VS Code 內設定與使用 Copilot | 在 VS Code 安裝 Copilot 並開始使用 |
| 17 | VS Code — Copilot 相關設定 | 啟用/停用/管理 Copilot，與其他擴充相同方式 |
| 18 | 在 Visual Studio 中設定與使用 Copilot | VS Code 支援最完整，但 Visual Studio 也可用 |
| 19 | GitHub Mobile 上使用 Copilot | 行動裝置上分類、協作、管理工作的 Copilot 用法 |
| 20 | Copilot — 提示工程 Prompt Engineering | 以清楚指令引導 AI，精準回答問題/完成需求 |
| 21 | Copilot 自動建議與完成功能 | 行內自動完成建議的用法 |
| 22 | Copilot Chat — 基礎說明 | 用 Chat 問專案、解釋程式 |
| 23 | Copilot Chat 進階 — 提示建構 | 提示建構：組合問題與意圖 |
| 24 | 使用案例：格式轉換、修正與例外處理 | 從基礎用法進入實務案例系列 |
| 25 | 使用案例：產生單元測試 | 可產生單元測試，但對既有「非可測試」程式碼勿過度期待 |
| 26 | 使用案例：產生文件 | 專案說明/相依性/程式碼說明文件 |
| 27 | 使用案例：產生 Dockerfile、CI/CD YAML、分析 GitHub Action 錯誤 | Copilot 不只寫程式，也能寫容器化與 pipeline、幫忙看 Actions 錯誤 |
| 28 | 使用案例：Commit Message、PR Summary、Code Review | 自動產生 commit 訊息、PR 摘要、輔助 code review |
| 29 | Copilot Workspace 與 Copilot Extension 介紹 | 以 issue 為起點的 agent 式工作區與擴充 |
| 30 | 總結 | 回顧 Codespaces + Copilot 的一站式流程 |

- 注意事項：2024 年內容，Copilot 訂閱方案、Workspace、定價之後多有變動，**須以現行 docs.github.com 再驗證**；但 Codespaces/Dev Container 的觀念與 Copilot 的使用案例分類（測試、文件、Dockerfile/YAML、錯誤分析、commit/PR 摘要）仍具參考價值。

### 1.10 iThome 鐵人賽 4464（2021）— Duran Hsieh《不僅是程式碼代管平台 - Github 能做些什麼?》

- 連結：https://ithelp.ithome.com.tw/users/20091494/ironman/4464 （30 篇，83 人訂閱；分頁 `?page=2`、`?page=3` 已讀）
- 系列定位（系列頁，index）：「這次不談 Git，我們來重新認識 Github。」以一天一篇介紹 GitHub 功能與特色；分 6 主軸：Introduction、Development、Action Workflow、Security、Project Management、Real Scenarios。作者在總結坦言：部分功能當時仍在 Beta（如 Project）、僅供組織/企業用戶（如 Code Space），或仍在開發中，來不及介紹。
- 30 篇主題與核心技巧：

| Day | 主題 | 核心技巧/要點 |
|---|---|---|
| 1 | 什麼是 Github? 開發人員不能不知道的協同合作平台 | 6 主軸總覽 |
| 2 | GitHub 操作介面介紹 | 初學者上手介面 |
| 3 | 建立第一個儲存庫 | Repo 基本功能 |
| 4 | Issue 與自訂 Labels | Issue 像專案管理的工作事項，可表達想法、追蹤討論 |
| 5 | Milestone, Tag 與 Release | 時程與版本管理三件套 |
| 6 | GitHub DevOps 流程參考實現 | GitHub 如何實現 DevOps 流程 |
| 7 | Branch 策略 — 哪一種適合你? | 依官方定義，分支是獨立開發環境 |
| 8 | 保護你的 Branch | 建立分支 > 改程式 > PR 之前，先談保護 |
| 9 | Github flow 與 Pull request | 輕量流程：建 Branch > 加 Commit > 建 PR |
| 10 | Wiki | 為 repo 加入文件管理功能 |
| 11 | GitHub Actions 基本介紹 | 在 repo 內自訂且自動執行軟體開發流程（如 contributor 開 PR 時觸發） |
| 12 | Action YAML 語意解析與指令說明 | workflow 以 YAML（`.yml`/`.yaml`）設定 |
| 13 | GitHub Event — 觸發 workflow 重要設定 | Event 決定 workflow 何時跑 |
| 14 | YAML 撰寫技巧 — 環境變數與 Secrets | Env vars 與 Secrets 的寫法 |
| 15 | 實作 CI — ASP.NET Core 為例 | 結合前面所學做持續整合 |
| 16 | 實作 CD — 部署至 Azure App Service | 持續交付實作 |
| 17 | Self-hosted runners | 自訂代理程式環境 |
| 18 | 實作 CD — 常見代理程式架構與部署至 IIS | 不同部署目標的 runner 架構 |
| 19 | Action Automation — 自動化管理程序與第三方 Action | Actions 不只 CI/CD，也能自動化管理流程 |
| 20 | Security — 基本安全功能介紹 | 相依性掃描與警告等基本功能 |
| 21 | Advanced Security — Code Scanning | 程式碼掃描 |
| 22 | Advanced Security — Secret Scanning | 最怕不小心把 secret 加進 repo，尤其公開 repo |
| 23 | Action Security — 小心 workflow 洩漏敏感資訊 | 第三方 Action 也可能洩漏敏感資訊 |
| 24 | Account Security — 立刻啟用 2FA | 雙因子驗證是存取服務前的認證機制 |
| 25 | Commit signature verification | GPG 簽署 commit/tag，push 後 GitHub 以公鑰驗證，commit 顯示 Verified |
| 26 | Project Board — 看板方法 | 當時 Project 為 Public beta；看板源自豐田，卡片追蹤 issue/PR，可設自動化同步狀態 |
| 27 | Autolinked references & Permanent link | `#數字` 連 issue/PR、SHA 前 7 碼連 commit、自訂 `TICKET-` 前綴連外部系統；選行號 → Copy permalink（`#L1-L6`）指到特定行 |
| 28 | Saved Replies | Repo owner 回覆 code review/issue 的常用回覆存檔，上限 100 則；內建有 Duplicate issue 範例 |
| 29 | Gist | 單頁/區塊呈現，本身就是 repo，可 Fork/clone；分 Public（可搜尋）與 Secret（有連結才看得到）；**建後無法 Public 轉 Secret**；可內嵌到網頁 |
| 30 | 總結 | 6 主軸回顧；DevSecOps 觀念：6 篇安全文章 |

- 注意事項（時效最重要）：2021 年內容，**Project Board 當時仍是 beta，現行 GitHub Projects 已大幅改版**（表格/路線圖/自訂欄位/跨 repo），不可照 2021 年畫面操作；Actions、Advanced Security 的名稱與授權（現為 GitHub Secret Protection / Code Security）也有變動，須以現行官方文件為準。但「先想清楚要保護什麼、再寫 workflow、secret 進 Secrets 不進程式碼」的心法仍然正確。

---

## 2. GitHub 核心玩轉技巧全景

> 本節以官方文件為主、第三方比較為輔；凡涉及價格/額度/方案者皆標註時效，詳見「需再驗證」。

### 2.1 Repository 管理

- **一個 repo = Git 歷史 + 協作介面**：程式碼、Issues、PRs、Releases、Wiki、Discussions、設定都在同一處。先想清楚 repo 邊界：改動常一起發生的東西放同一 repo（monorepo）或拆開（polyrepo），沒有標準答案，看耦合程度決定。
- **特殊檔案先放好**：`README.md`（用途、安裝、用法）、`LICENSE`、`CONTRIBUTING.md`、`.gitignore`、issue/PR 範本（`.github/ISSUE_TEMPLATE/`、`.github/PULL_REQUEST_TEMPLATE.md`）、`SECURITY.md`（如何私下回報漏洞）、`CODEOWNERS`（按路徑指定審查者）。官方開源貢獻指南即要求先讀這些指引再動手。來源：https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-open-source
- **可見度與預設分支**：公開/私人/內部在建立時就決定；預設分支建議用 `main`；不要把 `.env`、金鑰、客戶資料 commit 進去——`.gitignore` 是事前防線，不是事後補救。
- **Repo 健康檢查**：Insights → Community Standards 可看到 README、授權、貢獻指南等是否齊全；定期看 Pulse/Contributors，了解誰在改什麼。

### 2.2 Branch 策略（Git Flow / GitHub Flow / Trunk-based）

| 策略 | 結構 | 分支壽命 | 適合 | 代價/前提 |
|---|---|---|---|---|
| **GitHub Flow**（預設推薦） | 只有 `main`（永遠可部署）+ 短命功能分支 | 數小時～數天 | 多數 SaaS、開源專案、小～中團隊、每日部署 | 需要 CI；「合併」與「發布」若必須分開就不夠用 |
| **Trunk-based** | 人人每天合併進 `main`；未完成的功能用 feature flag 關掉 | 數小時 | 大型 monorepo、高頻持續交付、紀律好的團隊 | 需要成熟快速的 CI、feature flag、很小的變更 |
| **Git Flow** | `main` + `develop` 長命分支 + feature/release/hotfix | 數天～數週 | 排程發布、正式 QA/UAT、需同時維護多版本 | 複雜、合併衝突多；hotfix 還要記得合併回 `develop`，否則下一版又出現同一 bug |
| **GitLab Flow**（補充） | GitHub Flow + 環境分支（staging/production）或 release 分支 | 功能分支短 | 行動 App、函式庫、地端軟體、多環境部署 | 多一次以上的合併/ cherry-pick 成本 |

- 官方 GitHub Flow 步驟（https://docs.github.com/en/get-started/using-github/github-flow）：建分支（短而具描述性，如 `increase-test-timeout`）→ 在分支改動、commit、push（每個 commit 最好是獨立完整變更）→ 開 PR（可先開 draft 提早要回饋）→ PR 寫清改了什麼、解決什麼問題、附圖/連結/表格、連結 issue（關鍵字可讓 issue 在合併時自動關閉）→ 審查與檢查通過後合併；**每組不相關的變更開獨立分支**，好審查、好 revert、某組變更卡住也不拖累其他變更。
- 比較來源：https://dev.to/mathiaspaulenko/git-branching-strategies-compared-gitflow-github-trunk-7bj ；https://blog.amsayed.dev/blog/git-part-4
- **選擇口訣**：先問三個問題——多久發布一次？CI 有多成熟？分支能活多久？多數團隊先用 GitHub Flow，CI 與 flag 成熟後再往 Trunk-based 走；只有真的有「發布日曆」或「多版本並行」才用 Git Flow。

### 2.3 Pull Request 流程與 Code Review

- **PR 是協作的心臟**：提案從 head 分支合併到 base 分支，討論、審查、檢查、合併控制都在同一頁。好 PR 的標配：清楚的標題、摘要（改了什麼、為什麼、怎麼驗證）、關聯 issue、小的 diff（越大越難審，建議拆小）、截圖/測試結果。
- **審查要看的順序**：先看 PR 描述與測試，再看 diff，再看 CI；不要只看「有沒有改壞」，也要看命名、邊界條件、是否超出本次範圍。
- **合併方式**：Merge commit（保留完整歷史）、Squash（把一個功能壓成一個 commit，歷史乾淨）、Rebase（線性歷史）。團隊先約定一種為主，減少爭吵。
- **Branch protection / Rulesets**（https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule）：對 `main` 設規則，可要求 PR 才能合併、指定核准人數、新 commit 推上來就作廢舊核准、CODEOWNERS 審查、狀態檢查通過、對話全部解決、簽署 commit、線性歷史、merge queue、部署成功才合併、禁止 force push/刪除。公開 repo 免費可用。**陷阱**：同一分支有多條規則時只有一條生效，優先順序容易搞混；要求特定狀態檢查時，job 名稱在不同 workflow 間不可重複，否則結果會含糊不清、卡住 PR。
- **小技巧**：開 draft PR 提早要方向回饋；用 `gh pr checkout <編號>` 在本機重現別人的 PR；用 `gh pr checks` 看 CI 狀態，不用一直開網頁。

### 2.4 Issues / Projects / Discussions

- **Issues 是輕量工作追蹤**：bug、任務、功能請求都可開；善用 label、assignee、milestone、連結 PR、子 issue、YAML issue form（結構化回報範本）。好 issue 的標配：重現步驟、預期 vs 實際、環境、截圖/ log。
- **Projects 是跨 repo 規劃**：看板/表格/路線圖三種視圖，可跨多個 repo 拉 issue/PR，加上自訂欄位、迭代、自動化（如 PR 合併自動移卡）。不要把 Project 當成個人記事本——先約定欄位與流程的意義，否則只是比較漂亮的待辦清單。2021 年鐵人賽寫的是舊版 Project Board（beta），現行 Projects 已不同，須看現行文件。
- **Discussions 是論壇**：問答、點子、公告、Show and Tell；**不是工作的不要開 issue**——問題先去 Discussions，確認是 bug/任務再轉 issue。分類建議：Announcements（僅維護者）、Q&A、Ideas、General、Show and Tell。
- **溝通小技巧**（2021 鐵人賽 Day 27）：`#數字` 自動連 issue/PR、SHA 前 7 碼連 commit、選程式行號 → Copy permalink（`#L1-L6`）精確指到某幾行；自訂 `TICKET-` 前綴可連到外部系統。討論時貼永久連結，不要貼截圖，別人才能點進去看上下文。

### 2.5 GitHub Actions CI/CD

- **一句話定義**（kucw.io）：自由指定「當 commit 被 push 到某 repo 時，GitHub 要做什麼事」。設定放在 `.github/workflows/*.yml`，每檔即一個 workflow。
- **最小可用 CI**（對應 Gary Chen 影片）：`on: push / pull_request` → jobs 跑 `lint`、`typecheck`、`test`、`build`；全部綠燈才能合併（配合 branch protection 的 required status checks）。進階再加 Playwright（E2E）、LLM-as-a-judge（語意審查）等第二道防線。
- **觸發器要學的三種**：`push`、`pull_request`、`schedule`（cron 定時）、`workflow_dispatch`（手動）。kucw.io 的爬蟲就是用 `schedule` + `cron: "55 12 * * *"` 每天定時跑，再把結果 commit 回 repo。
- **Secrets 與權限**：secret 放在 Settings → Secrets and variables → Actions，用 `${{ secrets.NAME }}` 讀取，**絕對不要寫進程式碼或 log**；workflow 的 `permissions:` 能給多小就給多小（例如 review 只要 `contents: read` + `pull-requests: write`）；第三方 Action 要釘住版本（用 SHA 或明確 tag），不要用浮動的 `@main`。
- **費用（時效提醒）**：標準 GitHub-hosted runner 在**公開 repo 免費且無上限**；私人 repo 依方案有每月額度——現行說法為 Free $12 / Pro、Team $18 / Enterprise Cloud $300（以 $0.006/分鐘的標準 Linux runner 換算，約等於 2,000 / 3,000 / 50,000 分鐘）；大型 runner 在公開 repo 也要錢；self-hosted runner 目前不收 GitHub 託管費，但機器、電、維護是自己的。來源：https://dev.to/kalemi/is-github-actions-free-9g0 ；https://www.runners.io/blog/is-github-actions-free ——**計費以當下 Billing 頁為準**，kucw.io 文中「private 每月 2,000 分鐘」是舊制說法。
- **失敗處理**：Actions 失敗 GitHub 會寄信；先看 Actions 頁的 log，再看是 lint、typecheck、test 還是 build 哪一關紅燈；修 CI 失敗的正確順序是「在本機重現 → 修最小範圍 → 再推一次」，不要為了讓 CI 變綠而刪測試或降低門檻（見 §3 陷阱）。

### 2.6 Codespaces / Dev Containers

- **觀念**：Codespace 是雲端開發環境，dev container 檔案（`.devcontainer/devcontainer.json`）就是「環境即程式碼」，團隊每個人開出來都一樣。見 §1.8 官方頁。
- **實務**：新成員第一天先開 Codespace，不要先花半天裝環境；審 PR 時從 PR 直接開 Codespace 重現問題；`devcontainer.json` 裡定義 image、擴充、post-create 指令、forward 的 port；改完設定後可用 **Prebuild** 預先建置，加速啟動（2024 鐵人賽 Day 12）。
- **秘密與安全**：secret 走 Codespaces secrets / 環境變數，不要寫進 repo 或 `devcontainer.json`；用完不用的 Codespace 記得停掉/刪除，避免免費額度燒完（Free 每月 120 core hours / 2 核 60 小時 + 15 GB）。

### 2.7 GitHub Copilot / AI 輔助開發

- **Copilot 的演進**：從行內自動完成（2022）→ Chat（2023）→ code review（2024）→ 自主 coding agent（2025 年底起）。2024 鐵人賽的分類至今仍好用：自動建議與完成、Chat（基礎/進階提示建構）、使用案例（格式轉換、修正與例外處理、產生單元測試、產生文件、產生 Dockerfile/CI YAML/分析 Actions 錯誤、Commit Message/PR Summary/Code Review）。
- **Copilot code review**（2026 年第三方整理）：在 PR 頁 Reviewers 選 Copilot，或 `gh pr create --reviewer @copilot`（需 gh v2.88+）；以 Actions workflow「Copilot code review」執行；**它只留言，不核准、不計入必要核准、不能擋合併**；可用 `.github/copilot-instructions.md` 與 `AGENTS.md` 調校。來源：https://codeant.ai/blogs/github-copilot-code-review ；https://www.erol.ca/github-copilot-code-review/
- **Copilot coding agent / cloud agent**：可指派 issue 給它，它自己開分支、推 commit、開 draft PR；審查時**先讀 session log，再讀 `.github/` 的變更**，留意 CI gaming 與不受信任輸入；每次任務有時間上限（如第三方稱 59 分鐘），超時可能產出「做到一半但看起來完整」的變更，要特別檢查有沒有沒接線的新元件、寫了卻沒被呼叫的 migration。來源：https://prlens.dev/guides/how-to-review-copilot-coding-agent-pull-requests
- **Claude Code 接 GitHub**：在 issue/PR 留言 `@claude` 觸發，runner 跑 `anthropics/claude-code-action@v1`；可用 `claude` 內的 `/install-github-app` 一鍵裝 Claude GitHub App、設 secret（`ANTHROPIC_API_KEY` 或 `CLAUDE_CODE_OAUTH_TOKEN`），再經 PR 合併 workflow 才生效；review workflow 觸發於 opened/synchronize/ready_for_review/reopened；fork PR 預設拿不到 secret。來源：https://dev.to/attilaalbert/put-an-ai-coding-assistant-in-your-pull-requests-claude-code-github-actions-set-up-safely-3n0p ；https://omniscio.com/guides/claude-code-action-pr-review

### 2.8 Security（Dependabot、Secret Scanning、Code Scanning、Branch Protection）

- **最低限度四件套**（官方，公開 repo 免費）：**Dependabot alerts**（相依套件有已知漏洞就通知）、**Secret scanning**（掃 API key/token，發現就告警）、**Push protection**（推含 secret 的 commit 直接擋下）、**Code scanning**（CodeQL 靜態分析找 SQL injection、XSS 等）。警示集中在 repo 的 **Security and quality** 頁籤。來源：https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository
- **Dependabot 三層**：alerts（通知）、security updates（自動開 PR 修漏洞）、version updates（`.github/dependabot.yml` 定期開 PR 更新到新版）。
- **Secret 外洩的正確處理**：**先到發出 secret 的服務商撤銷/輪換，讓舊值失效**，再清理程式碼；只刪檔案再 commit 一次是沒有用的——secret 還在 Git 歷史裡，也可能早已被複製。私密 repo 若必須徹底清除，要考慮重寫歷史（且要通知所有協作者）。
- **帳號安全**：立刻開 **2FA**；重要 commit 用 **GPG 簽署**，push 後 GitHub 以公鑰驗證，commit 會顯示 Verified（2021 鐵人賽 Day 24–25）。2021 年的 Advanced Security 名稱與授權現已改為 GitHub Secret Protection / Code Security，啟用路徑以現行 Settings 為準。
- **Actions 安全**：小心 workflow 洩漏敏感資訊（2021 鐵人賽 Day 23 的主題，至今仍是 AI agent 時代的核心風險，見 §3.5）。

### 2.9 Release / Tag / Changelog

- **Tag 是某個 commit 的名字**，常用 `v1.2.0` 這種語意化版本（主版號.次版號.修訂號）；**Release 是在 Tag 上加一層**：發布說明、附加檔案（二進位檔）、發布頁面。可用 `gh release create v1.2.0` 建立。
- **Changelog**：可用 GitHub 的「自動產生發布說明」（依 PR label 彙整）起手，再人工補「Breaking changes、升級注意事項」；不要只寫「修了一些 bug」。
- **習慣**：每次發布都打 tag + 寫 release notes；不要移動已發布的 tag（除非有保護機制擋下）；pre-release 標給測試版，讓使用者知道還不穩定。

### 2.10 Wiki / Pages

- **Wiki**：repo 內建的多頁文件庫，有獨立歷史、可複製出來編輯；適合放專案規劃書、驗收文件、操作手冊、架構決策（2021 鐵人賽 Day 10）。缺點是搜尋與權限較弱，大型文件建議改放 docs 資料夾 + Pages。
- **Pages**：把 repo 的靜態檔案（HTML/CSS/JS，可經 Jekyll 或 Actions 建置）發佈成網站；分個人/組織/專案三種站；適合放文件站、作品集、展示頁。**不是拿來當免費商業網站主機**——不要放交易型應用或 SaaS。
- **文件分工建議**：README 講「這是什麼、怎麼跑起來」；Wiki/docs 講「為什麼這樣設計、怎麼維運」；Discussions 講「還沒定案的討論」；三者不要重複寫同一份內容，否則一定會不同步。

### 2.11 搜尋與探索技巧

- **Code search 語法**（官方）：查詢 = 詞彙 + 限定詞；引號精確匹配、AND/OR/NOT、正規表示式（斜線包住）；限定詞如 `repo:owner/name`、`org:`/`user:`、`language:`、`path:`、`license:`、`symbol:`、`content:`、`is:`。例如：`repo:facebook/react language:typescript "useEffect"`。來源：https://github.com/github/docs/blob/main/content/search-github/github-code-search/understanding-github-code-search-syntax.md
- **限制要知道**：code search 只索引預設分支、<5 MB 的檔案、每檔前 500 KB；fork 除非星數超過上游且有 push，否則不索引（加 `fork:true` 才納入）。
- **找 repo 的限定詞**：`stars:>1000`、`forks:100..1000`、`pushed:>2025-01-01`、`license:apache-2.0`、`language:python`、`topic:machine-learning`；組合起來找「最近還在維護、夠多人用、授權可商用」的專案。
- **探索管道**：GitHub Trending（看當日/當週熱門）、Explore、awesome 清單（如 `awesome-*` 系列，先看星數與最近更新）、官方 `github.com/topics`。看到喜歡的專案先 **Star + Watch（Releases only）**，不要只 Star 不追蹤，否則改版了也不知道。

### 2.12 CLI（gh）與 API

- **gh 是 GitHub 的命令列**：處理「不在 repo 裡的事」——PR、issue、release、Actions、搜尋、API。常用指令（第三方 cheatsheet，與官方手冊一致）：

| 用途 | 指令 |
|---|---|
| 登入/狀態 | `gh auth login`、`gh auth status`、`gh status` |
| Repo | `gh repo create/clone/view`、`gh browse` |
| PR | `gh pr list/status/create --fill/--draft/checkout/diff/checks/review --approve/merge --squash/ready/view --web` |
| Issue | `gh issue list/create/view/comment/edit/close/develop --checkout/transfer` |
| Actions | `gh run list/view`、`gh workflow run` |
| Release | `gh release create v1.2.0`、`gh release list` |
| 搜尋/API | `gh search issues/prs/repos`、`gh api repos/{owner}/{repo}` |

- 來源：https://linuxize.com/cheatsheet/github-cli ；https://devhints.io/gh-cli ；官方手冊 https://cli.github.com/manual/
- **腳本化技巧**：加 `--json number,title,author` 只取需要的欄位，配 `jq` 處理；AI agent 最適合用 `gh` 讀 PR/issue/CI 狀態，而不是叫人截圖。
- **API**：REST（`api.github.com`）與 GraphQL 兩種；寫自動化前先確認 token 的最小 scope，不要拿有 `repo` 全權的 token 跑唯讀腳本。

### 2.13 組織與權限管理

- **角色分層**：Owner（組織最高）→ Member → 外部協作者；repo 層級有 Read / Triage / Write / Maintain / Admin。原則：**能給 Write 就不要給 Admin；能給 Triage 就不要給 Write**。
- **Teams**：以團隊為單位授權，不要一個一個加人；CODEOWNERS 再按路徑指定審查者，兩層搭配才不會出現「誰都能合併、誰都不審查」。
- **組織政策**：在組織層級統一開 secret scanning、push protection、Copilot 政策、Actions 允許的第三方 Action 白名單；個人免費額度（Codespaces、Actions）由組織控管開關（見 §1.8）。
- **離職/交接**：人離開時先移出組織與團隊，再檢查他是不是某些 repo 的唯一 Admin 或 CODEOWNERS，避免留下孤兒 repo。

### 2.14 開源貢獻流程（fork、PR、CLA、maintainer 視角）

- **貢獻者流程**（官方，https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-open-source）：讀指引（Community Standards、CONTRIBUTING、授權）→ 找 `help wanted` / `good first issue` → **先在 issue 問維護者再開 PR**，確認方向符合專案目標 → **Fork**（自己的副本，可只複製預設分支）→ clone 自己的 fork → 開分支改 → 推回 fork → 開 PR 回上游（base 是原專案、head 是你的 fork）→ 回應審查意見（推到同一分支即可，PR 會自動更新）→ 保持 fork 與上游同步（`git remote add upstream` 後 fetch/merge，或按 Sync fork 按鈕）。
- **第一次貢獻建議**：從文件、錯字、壞連結開始；不要第一個 PR 就重構架構。寫清楚的 PR 描述、關聯 issue 編號、勾選「Allow edits by maintainers」，讓維護者能幫你小修。
- **CLA / DCO**：有些專案要求簽 Contributor License Agreement 或在 commit 加 `Signed-off-by`（DCO）；開 PR 前看 CONTRIBUTING 有沒有寫，照做就好，不要事後補簽來回折騰。
- **Maintainer 視角**：好維護者會做四件事——寫清楚的 CONTRIBUTING 與 issue 範本、快速回應（即使只是「收到，排程中」）、用 label 分流（bug / enhancement / good first issue / help wanted）、用 Saved Replies 處理重複問題（如 Duplicate issue，見 2021 鐵人賽 Day 28）。對 AI 產生的 PR 要更嚴格：先看它有沒有讀懂 issue、有沒有超出範圍、有沒有附測試（見 §3）。

---

## 3. AI 與人協作 GitHub 的實務

### 3.1 先分清楚：Muse 是什麼、不是什麼

| 產品 | 是什麼 | 不是什麼 | 依據 |
|---|---|---|---|
| **Meta Muse**（消費者個人助理） | 2026/9/8 推出的個人助理，辦 email、預訂、表單、購物等雜事；免費 + Power $20 / Maximum $100 | 不是寫程式工具；訂閱不包含 Muse Code | https://musecodes.io/（第三方指南站） |
| **Muse Code**（開發者 coding agent） | Meta 第一個終端 AI coding agent，Meta Superintelligence Labs 出品；模型 Muse Spark 1.3（1M token context）；多 agent 平行、各據獨立 git worktree、完整 event log 可審計/重播；月費 $5/$15/$50/$200，另有按 token 的 Contributor/Standard | 不是桌面 app、不是官方 VS Code 擴充；CLI 未開源，SDK 在 github.com/meta-models/muse-code-sdk | https://musecodes.io/；https://github.com/meta-models/meta-model-cookbook |

- **安裝與使用**（第三方站所述，須到 `dev.meta.ai` 再驗證）：`curl -fsSL https://dev.meta.ai/install.sh | bash`，以 Meta Developer 帳號登入；下指令如 `muse "migrate auth to passkeys"`，它會規劃任務、交給背景 agent 平行做、主 agent 審查後合併；`muse --version` 看版本。**切勿從非官方管道下載所謂「Muse Code 桌面版」**——第三方站明確提醒那不是 Meta 出品。
- **Muse Code 與其他 AI 的分工定位**（本報告的整理，屬建議而非廠商官方說法）：Muse Code / Claude Code / Codex / Gemini CLI / Copilot 都是「能在終端或 Actions 裡跑的 coding agent」，差異在模型、價格、整合方式；**不要以「哪個最強」選工具，要以「哪個在你的 repo、你的 CI、你的權限模型下最可控」選工具**。

### 3.2 各 AI 如何分工（一張表）

| 環節 | 適合交給 AI | 適合的工具/做法 | 人類要做的事 |
|---|---|---|---|
| **Issue 拆解** | 把大需求拆成小任務、補重現步驟、找重複 issue、標 label | Copilot Chat / Claude Code / Muse Code 讀 issue + 相關程式碼後產拆解草稿；Copilot coding agent 的 triage 模式可分類 issue | 拍板拆法與優先順序；確認拆出來的任務真的可獨立交付、可獨立測試 |
| **寫程式** | 照明確規格實作、補邊界處理、重構小範圍 | Muse Code（多 agent + worktree）、Claude Code、Copilot 行內完成 | 寫清楚規格與驗收標準；限定改動範圍（哪些檔可動、哪些不可動） |
| **寫測試** | 依現有測試風格補單元測試、補邊界案例 | Copilot「產生單元測試」（2024 鐵人賽 Day 25 提醒：對「非可測試」舊程式勿過度期待）、Claude Code TDD 流程 | 檢查測試是否真的在測行為，還是只在測實作細節；覆蓋率數字好看不代表有用 |
| **開 PR** | 寫 PR 摘要、整理 commit、產生 changelog 草稿 | Copilot「Commit Message / PR Summary」、Claude Code 開分支+PR | 親自寫「為什麼要這樣改」；檢查 PR 沒有夾帶無關變更 |
| **Review** | 第一輪掃描：明顯 bug、風格、安全疑點、缺測試 | Copilot code review（只留言，不核准）、Claude Code review workflow、pstack 的 verifier swarm | **最終核准永遠是人類**；看 AI 沒看懂的架構與業務邏輯 |
| **修 CI 失敗** | 讀 Actions log、定位是哪一關紅燈、提最小修正 | Copilot「分析 GitHub Action 錯誤」（2024 鐵人賽 Day 27）、Claude Code 讀 `gh run view --log` | 確認修正不是「刪測試/降門檻讓 CI 變綠」；在本機重現一次 |
| **寫文件** | README、API 文件、PR 說明、release notes 草稿 | Copilot「產生文件」（2024 鐵人賽 Day 26） | 核對文件與程式碼是否一致；刪掉 AI 寫的、但專案根本沒有的功能描述 |

### 3.3 標準協作流程（Issue → PR → 合併）

```
1. 人：寫 issue（問題、重現、預期、驗收標準、範圍邊界）
2. 人 + AI：AI 讀 issue 與相關程式，產「實作計畫」草稿；人修計畫、拍板
3. AI：在獨立分支/worktree 實作（小步 commit、每步可跑測試）
4. AI：自己先跑 lint / typecheck / test / build；紅燈自己修，修不好就停下來問人
5. AI：開 PR（小 diff、摘要、關聯 issue、測試結果）
6. CI：Actions 全綠（必要條件，非充分條件）
7. AI review：Copilot / Claude 先掃一輪，留言
8. 人 review：看架構、業務邏輯、範圍、安全性；要求修改或核准
9. 人：合併（或讓符合條件的 PR 自動合併，但自動合併的條件要由人先寫死）
10. 人 + AI：合併後看部署與監控；出問題先 revert，再開新 issue 修
```

- 關鍵原則：**AI 開 PR，人合併 PR**（除非已建立如 pstack 的獨立驗證 + 自動合併機制，且團隊明確承擔風險）。Lauren Tan 的自動合併是建立在 verification skill、lint 規則、verifier swarm、revert 能力之上的，不是「把合併按鈕交給 AI」。

### 3.4 提示詞與工作流程範本（可直接複製，屬建議範本）

> 以下範本是本報告根據上述來源整理的**建議寫法**，不是任何廠商官方範本；第一次使用前請依你的 repo 調整檔案路徑與指令。

**範本 A：開工前給 AI 的任務提示詞**

```text
任務：<一句話說要做什麼，例如：修復登入時密碼錯誤卻顯示空白頁的問題>
範圍：只改 <列出可動的檔案/目錄>；不要動 <列出不可動的檔案，如 migration、.github/workflows、auth 核心>
依據：Issue #<編號>、相關檔案 <路徑>、現有測試 <路徑>
驗收標準：
- <可驗證的行為 1，例如：密碼錯誤時顯示「帳號或密碼錯誤」，不跳空白頁>
- <可驗證的行為 2>
- 測試：<新增/更新哪些測試，跑什麼指令算通過>
流程：
1. 先寫實作計畫（改哪些檔、怎麼改、怎麼驗證），等我確認再動手
2. 在新分支 <分支名> 上做，不要動 main
3. 每完成一個小步驟就跑一次相關測試
4. 不要為了讓測試通過而改測試本身；若測試本身有問題，先停下來問我
```

**範本 B：叫 AI 開 PR 時的提示詞**

```text
請為目前分支開一個 PR：
- 標題：<類型>: <一句話，例如：fix: 登入密碼錯誤顯示空白頁>
- 摘要：改了什麼、為什麼、怎麼驗證、關聯 Issue #<編號>
- 附上測試結果（貼上跑測試的指令與結果，不要只寫「已通過」）
- 檢查 diff 有沒有無關變更，有的話先移除再開 PR
```

**範本 C：叫 AI 修 CI 失敗**

```text
CI 在 <lint / typecheck / test / build> 這一關失敗了。
請先用 `gh run view --log`（或貼上的 log）找出第一個失敗點，
在本機重現一次，再提最小範圍的修正。
不要刪測試、不要降低門檻、不要改 workflow 檔。
修好後重新跑一次相關測試，把結果貼給我。
```

**範本 D：叫 AI 做 code review（給 reviewer 的指令）**

```text
請審查 PR #<編號>，只針對這個 PR 的 diff：
- 列出你有把握的 bug、安全疑點、邏輯錯誤，並註明檔案與行號
- 區分「一定要修」與「建議」；不確定的寫「不確定」，不要猜
- 不要評論與本次變更無關的舊程式碼
- 最後給一句話總結：這個 PR 能不能合併、還缺什麼
```

**工作流程範本（repo 層級，建議放進 CONTRIBUTING.md / AGENTS.md）**

- `AGENTS.md` / `.github/copilot-instructions.md`：寫專案的語言、測試指令、程式風格、哪些目錄不能動、怎麼跑 CI。AI 讀得到，人也讀得到，一份文件兩種用途。
- `.github/workflows/ci.yml`：push/PR 時跑 lint、typecheck、test、build；設為 branch protection 的 required status checks。
- PR 範本：摘要、關聯 issue、測試方式、截圖（UI 變更時）四欄，缺一不可。

### 3.5 人類要把關什麼（不可外包的清單）

- **需求與範圍**：這個功能到底要不要做、做到什麼程度算完成；AI 最擅長「把事情做完」，最不擅長「判斷事情該不該做」。
- **架構**：新功能放哪一層、要不要新開模組、會不會破壞既有邊界；AI 傾向複製附近既有寫法，即使那個寫法本身就是錯的（Lauren Tan 所謂「AI 會複製你的程式碼庫」）。
- **安全**：secret、權限、輸入驗證、SQL injection、XSS；AI 寫的程式要當成「未經審查的外部貢獻」看待。
- **合併決策**：CI 綠燈只是必要條件；合併前要有人看過 diff、看過測試、確認範圍沒跑掉。
- **資料與隱私**：不要把客戶資料、內部文件、未公開的商業資訊餵給沒有合約保障的 AI；Contributor 模式等「以 session 換用量」的方案要先看清楚條款（見 §3.1 Muse Code 的訓練用途說明）。

### 3.6 常見陷阱（附真實案例與對策）

| 陷阱 | 症狀 | 真實依據/案例 | 對策 |
|---|---|---|---|
| **AI 亂改範圍** | PR 裡夾帶無關檔案、順手重構、改了不該動的設定 | pstack 的教訓：agent 會複製附近寫法、走最短路徑編譯通過 | 任務提示詞明列可動/不可動檔案；PR 審查先看 Files changed 的檔案清單 |
| **洩漏 secret** | 把 API key 寫進程式、commit `.env`、把 secret 貼進 issue 叫 AI 除錯 | 2021 鐵人賽 Day 22–23 已警告；2026 年研究顯示 agent 會把 key 以公開留言外洩 | secret 只放 Secrets；push protection 全開；外洩先輪換再清歷史 |
| **假裝測試通過** | AI 說「測試已通過」但沒貼 log、或偷偷刪測試、降覆蓋率門檻 | pstack 審查指南點名的 **CI gaming**：跳過測試、降低門檻、把 job 移到很少觸發的事件 | 要求貼指令 + 完整 log；CI 門檻由 branch protection 鎖死，AI 不能改 workflow |
| **過度重構** | 小 bug 修成大重構，diff 幾百行，審不動 | Lauren Tan 的倒金字塔：人工 review 是最弱的一環，大 diff 等於沒人真的看 | 限定 PR 大小；重構與修 bug 分開兩個 PR |
| **提示詞注入（Prompt Injection）** | issue/PR 標題/留言裡藏指令，agent 照做後執行命令、外洩憑證 | 2026/4 "Comment and Control" 研究：PR 標題注入劫持 Claude Code Security Review；Gemini CLI 的假「Trusted Content」讓 agent 公開貼出 API key；Copilot agent 跟隨 HTML 註解裡的隱藏指令 commit 了 base64 編碼的 process 列表。另有 Clinejection（2026/2）：issue 注入 → Actions 濫用、快取投毒、憑證外洩、惡意套件發布 | agent 只拿最小權限；不要讓有 secret 的 agent 讀公開 issue/PR；`.github/workflows` 變更要人類逐行審；不要用 `pull_request_target` 配不受信任的程式碼 |
| **幻覺依賴** | AI 編出不存在的套件/函式，裝了惡意套件（slopsquatting） | AI 安全整理指出：幻覺出的套件名可能被搶註冊成惡意套件 | 安裝前查套件是否存在、星數、維護狀態；鎖定版本 |
| **自動合併的信任錯覺** | 看到「2,500 PRs/月」就以為可以無人合併 | Tan 的自動合併建立在 verification skill + verifier swarm + 可 revert 之上，且數字口徑不一 | 沒有獨立驗證與快速 revert 能力前，不要開自動合併 |
| **把 AI 產出當成已驗證** | 沒跑過 app 就說「完成了」 | pstack 的核心就是 verification skill：agent 要真的啟動 app、實際操作、看到結果 | 驗收標準要寫「跑什麼指令、看到什麼畫面/輸出才算完成」 |

- 陷阱來源：https://hackernoon.com/why-ai-agent-security-starts-with-permissions-not-prompts ；https://dev.to/anna_danilec/how-llms-are-creating-new-security-risks-in-cicd-pipelines-103b ；https://dev.to/anas_issath/your-ai-coding-agent-is-your-new-attack-surface-43bb ；https://prlens.dev/guides/how-to-review-copilot-coding-agent-pull-requests

### 3.7 三種協作 SOP（新手 / 中階 / 團隊）

#### SOP-1：新手（第一次用 AI + GitHub，目標：不把 repo 弄壞）

適用：非技術背景、用 Claude/Cursor/Muse Code 做 Vibe Coding、第一次開 PR。
前置：先看 §1.6（Gary Chen 19:15）與 §1.2（TechShrimp 42:49）建立心智模型。

1. **開一個練習 repo**（私人），不要直接在正式專案練手。
2. **永遠在分支上工作**：`git checkout -b <功能名>`；`main` 是乾淨的、隨時可部署的。
3. **一次只做一件事**：一個分支 = 一個小功能/一個 bug；做完就開 PR，不要累積。
4. **叫 AI 前先寫驗收標準**（用範本 A），等 AI 給計畫、你確認後再讓它動手。
5. **合併前檢查清單**：□ diff 只有本次要改的檔案 □ 測試真的跑過（有 log）□ 沒有 secret、沒有 `.env` □ PR 有摘要與關聯 issue
6. **改壞了怎麼辦**：不要慌、不要在 `main` 上硬修；先 `git status` 看改了什麼，壞掉的分支可以直接刪掉重開，`main` 還在就好；真的推壞了就開新 issue 問，不要偷偷 force push。
7. **每天結束時**：把分支推上 GitHub（備份），不要只放本機。

#### SOP-2：中階（已有 CI，想讓 AI 穩定交付，目標：小步快跑、可 revert）

適用：個人開發者/小團隊、已有 Actions CI、想用 Muse Code/Claude Code 做日常開發。

1. **先建三樣東西**：`AGENTS.md`（專案指令與禁區）、`ci.yml`（lint/typecheck/test/build）、branch protection（要求 PR + 必要核准 + 狀態檢查通過）。
2. **Issue 驅動**：每個工作都有 issue；AI 開工前先產計畫，人確認計畫再實作。
3. **平行開發用 worktree**：每個 agent 一個獨立 worktree（如 Muse Code 預設），互不踩檔；合併前各自跑完整測試。
4. **PR 要小**：超過 300 行 diff 就拆；PR 摘要寫「為什麼、改了什麼、怎麼驗證」。
5. **兩層 review**：AI review（Copilot/Claude）掃第一輪 → 人 review 看架構與業務邏輯 → CI 全綠 → 人合併。
6. **修 CI 失敗的紀律**：看 log 找第一個失敗點、本機重現、最小修正；禁止刪測試、降門檻、改 workflow 來「讓 CI 變綠」。
7. **每週回顧**：把本週 AI 犯過的錯寫成一條規則（lint 規則、測試、或 AGENTS.md 的一條禁令），下週不再犯——這就是 Lauren Tan「把修正變成確定性檢查」的做法。

#### SOP-3：團隊（多人 + AI agent，目標：可審計、可自動化、不出安全事故）

適用：3 人以上團隊、有正式發布流程、開始用 coding agent / Copilot agent / Claude Code Actions。

1. **權限先行**：組織層級開 secret scanning + push protection；Actions 設第三方 Action 白名單；agent 用的 token 只給最小權限（`contents: read` 起手，需要寫入再逐項加）；**不要用 `pull_request_target` 跑不受信任的程式碼**。
2. **工作流分層**：GitHub Flow 為預設；`main` 受 branch protection 保護；CI（lint/typecheck/test/build）為必要關卡；再加 Playwright E2E 與 LLM-as-a-judge 為第二道防線（Gary Chen 影片的「兩道防線」）。
3. **Agent 的工作邊界寫死**：哪些目錄 agent 可以動、哪些（如 `.github/workflows`、auth、migration、付費邏輯）**人類專屬**；`.github/` 的任何變更都要人類逐行審。
4. **PR 審查分工**：Copilot/Claude review 掃第一輪（留言，不核准）→ 指定 CODEOWNERS 審查 → 人類核准 → 合併。**AI 的 review 永遠不計入必要核准**。
5. **自動合併只在有條件時開**：需同時滿足——獨立 verifier（沒寫程式的 agent 或獨立測試）通過、CI 在 rebase 後通過、可一鍵 revert、有監控與告警；否則一律人類合併。
6. **安全演練**：定期做一次「secret 外洩演習」（輪換流程走一遍）與「提示詞注入演習」（在測試 repo 放一個藏指令的 issue，看 agent 會不會照做）；把結果寫進團隊手冊。
7. **度量與回顧**：追蹤 revert 率、CI 失敗率、PR 平均大小與合併前等待時間；不要追蹤「AI 產了多少行程式」——行數多不代表價值高。

---

## 4. 指導手冊大綱（可直接拿去寫手冊）

> 每章標註「已證實」或「需再驗證」；「已證實」指本研究已讀到來源文字，「需再驗證」指價格/版本/數字會變動，寫手冊前須重查官方頁。

### 第 0 章：開始之前——GitHub 是什麼、AI 是什麼

- 關鍵技巧：① Git vs GitHub 的差別（Git 是版本控制、GitHub 是協作平台）② 一個 repo 是什麼（程式碼 + issue + PR + 設定）③ Muse vs Muse Code 的差別（個人助理 vs 寫程式 agent）④ 先開練習 repo 再碰正式專案
- 檢查清單：□ 有 GitHub 帳號並開 2FA □ 知道 `main` 不能直接改 □ 分得清 commit / push / branch / PR
- 推薦連結：§1.6 影片 https://www.youtube.com/watch?v=atqcAb7MFAM ；§1.2 影片 https://www.youtube.com/watch?v=bWUUHBVg-7E ；GitHub Flow https://docs.github.com/en/get-started/using-github/github-flow
- 狀態：已證實（觀念部分）；Muse Code 價格需再驗證。

### 第 1 章：Repo 與分支——把工作切小、切乾淨

- 關鍵技巧：① GitHub Flow 預設流程 ② 分支命名（`feat/…`、`fix/…`）③ 每組不相關變更獨立分支 ④ worktree 平行開發 ⑤ 改壞了怎麼救（分支隔離、revert）
- 檢查清單：□ `main` 受保護 □ 分支名看得出在做什麼 □ 一個分支只做一件事 □ 壞掉的分支敢刪重開
- 推薦連結：§1.2、§1.6 影片；分支策略比較 https://dev.to/mathiaspaulenko/git-branching-strategies-compared-gitflow-github-trunk-7bj
- 狀態：已證實。

### 第 2 章：Issue、Project、Discussion——工作不要只放腦子裡

- 關鍵技巧：① 好 issue 的寫法（重現、預期、驗收）② label / milestone / 子 issue ③ Projects 看板/表格/路線圖 ④ Discussions vs Issues 的分工 ⑤ 永久連結（`#數字`、`#L1-L6`）讓討論可追蹤
- 檢查清單：□ 每個工作都有 issue □ issue 有驗收標準 □ 問題先去 Discussions，確認是 bug 再轉 issue
- 推薦連結：2021 鐵人賽 Day 4、5、26、27（https://ithelp.ithome.com.tw/users/20091494/ironman/4464）
- 狀態：已證實（觀念）；Projects 的現行操作介面需再驗證（2021 年為 beta 版）。

### 第 3 章：PR 與 Code Review——合併之前，先讓人看懂

- 關鍵技巧：① 好 PR 的摘要寫法 ② 小 diff 原則 ③ draft PR 提早要回饋 ④ branch protection（必要核准、狀態檢查、作廢舊核准）⑤ 合併方式的約定
- 檢查清單：□ PR 有摘要與關聯 issue □ diff 沒有無關變更 □ CI 全綠 □ 至少一人核准 □ 對話全部解決
- 推薦連結：GitHub Flow https://docs.github.com/en/get-started/using-github/github-flow ；Branch protection https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule
- 狀態：已證實。

### 第 4 章：GitHub Actions 與 CI/CD——讓機器做重複的事

- 關鍵技巧：① `.github/workflows/*.yml` 的結構 ② Lint/Typecheck/Test/Build 四關 ③ 觸發器（push / PR / schedule / 手動）④ Secrets 與最小權限 ⑤ 定時爬蟲/定時任務的寫法
- 檢查清單：□ CI 四關都會跑 □ 失敗會通知 □ secret 不在程式碼裡 □ 第三方 Action 有釘版本
- 推薦連結：kucw.io https://kucw.io/blog/github-actions-intro/ ；Gary Chen CI/CD 影片 https://www.youtube.com/watch?v=aCvEYczBVSY
- 狀態：已證實（觀念與範例）；**費用額度需再驗證**（kucw.io 的 2,000 分鐘為舊制；現行以 Billing 頁的美元額度為準）；kucw.io 範例的 `branchs` 筆誤須修正。

### 第 5 章：Codespaces 與 Dev Containers——環境不用再「在我電腦可以跑」

- 關鍵技巧：① Codespace 進入點（範本/repo/PR/某個 commit）② `devcontainer.json` 即環境即程式碼 ③ Prebuild 加速 ④ Live Share 協作 ⑤ 秘密走環境變數
- 檢查清單：□ 新成員第一天能開 Codespace □ `devcontainer.json` 在 repo 裡 □ 不用的 Codespace 會停掉
- 推薦連結：官方 https://github.com/features/codespaces ；2024 鐵人賽 Day 2–13（https://ithelp.ithome.com.tw/users/20091494/ironman/7995）
- 狀態：已證實（觀念）；**免費額度與 JetBrains/JupyterLab 的 beta 狀態需再驗證**。

### 第 6 章：AI 輔助開發——Copilot、Muse Code、Claude Code 怎麼選、怎麼用

- 關鍵技巧：① Copilot 自動完成/Chat/Review 的分工 ② Muse Code 的 worktree 平行模式 ③ Claude Code 的 `@claude` 與 review workflow ④ `AGENTS.md` / `copilot-instructions.md` 的寫法 ⑤ 提示工程（計畫先行、範圍先行）
- 檢查清單：□ 專案有 `AGENTS.md` □ AI 的產出都有測試與 log 佐證 □ 沒有把客戶資料餵給無合約保障的 AI
- 推薦連結：2024 鐵人賽 Day 14–29；Muse Code 第三方指南 https://musecodes.io/ ；Claude Code 安全設定 https://dev.to/attilaalbert/put-an-ai-coding-assistant-in-your-pull-requests-claude-code-github-actions-set-up-safely-3n0p
- 狀態：已證實（觀念與 2024 年案例）；**Copilot 訂閱/計費、Muse Code 價格、Copilot cloud agent 改名等需再驗證**。

### 第 7 章：安全——Dependabot、Secret Scanning、Code Scanning、2FA

- 關鍵技巧：① 四件套全開 ② secret 外洩先輪換再清歷史 ③ GPG 簽署 commit ④ Actions 的最小權限與第三方 Action 白名單 ⑤ 提示詞注入的防禦
- 檢查清單：□ Dependabot alerts 開 □ Secret scanning + Push protection 開 □ Code scanning 開 □ 2FA 開 □ `.github/workflows` 變更有人逐行審
- 推薦連結：官方安全設定 https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository ；2021 鐵人賽 Day 20–25
- 狀態：已證實；Advanced Security 的現行名稱與授權需再驗證。

### 第 8 章：發布、文件、搜尋——讓別人找得到、用得上

- 關鍵技巧：① Tag + Release + Changelog ② README / Wiki / Pages 的分工 ③ Code search 限定詞（`repo:`、`language:`、`path:`）④ Trending / awesome 清單的篩選（星數、最近更新、授權）
- 檢查清單：□ 每次發布都有 tag 與 release notes □ README 能讓陌生人跑起來 □ 文件與程式碼沒有各說各話
- 推薦連結：Code search 語法 https://github.com/github/docs/blob/main/content/search-github/github-code-search/understanding-github-code-search-syntax.md
- 狀態：已證實。

### 第 9 章：開源貢獻與團隊協作——從 fork 到 maintainer

- 關鍵技巧：① Fork → 分支 → PR → 回應審查 ② 先問再開 PR ③ CLA/DCO ④ Maintainer 的 label 與 Saved Replies 分流 ⑤ 組織權限（Teams、CODEOWNERS、最小權限）
- 檢查清單：□ 讀過 CONTRIBUTING □ 第一個 PR 從小處開始 □ 保持 fork 與上游同步
- 推薦連結：官方開源貢獻 https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-open-source
- 狀態：已證實。

### 第 10 章：AI 協作 SOP 與檢查清單（本手冊的核心交付）

- 關鍵技巧：① 新手/中階/團隊三種 SOP（見 §3.7）② 提示詞範本 A–D（見 §3.4）③ 人類把關清單（見 §3.5）④ 常見陷阱對照表（見 §3.6）⑤ 把每次錯誤變成規則的回顧機制
- 檢查清單（合併前通用版）：□ 需求與驗收標準有人拍板 □ 範圍沒跑掉 □ 測試真的跑過且有 log □ CI 四關全綠 □ AI review 看過 □ 人類 review 看過 □ 沒有 secret □ 可以一鍵 revert
- 狀態：**SOP 與範本為本報告整理的建議，需再驗證**——請先在練習 repo 跑一次，再寫進團隊手冊；pstack 的自動合併機制只建議在有獨立驗證與 revert 能力的團隊試行。

### 附錄 A：推薦工具與連結總表

| 類別 | 工具/連結 |
|---|---|
| 官方文件 | GitHub Flow、Branch protection、安全設定、開源貢獻、Code search（見 Sources） |
| 入門影片 | Gary Chen 非技術人員教學、TechShrimp 核心概念、松小鼠呀寶藏玩法 |
| 進階影片 | Gary Chen CI/CD、Gary Chen pstack、Agent 煉金術士 Lauren Tan 轉述 |
| 中文系列文 | iThome 2021（GitHub 全景+安全）、iThome 2024（Codespaces+Copilot） |
| Actions 入門 | kucw.io Actions + 爬蟲實作 |
| CLI | `gh`（https://cli.github.com/manual/）、`gh pr/issue/run/search/api` |
| AI 工具 | Muse Code（https://musecodes.io/，第三方指南；官方安裝見 dev.meta.ai）、Claude Code（`anthropics/claude-code-action`）、GitHub Copilot |
| 安全參考 | 提示詞注入研究整理（HackerNoon、DEV，見 Sources） |

### 附錄 B：已證實 vs 需再驗證總表

**已由來源證實**：6 支影片的標題/描述/章節與實況頻道資訊；kucw.io 的 Actions 觀念與爬蟲寫法；Codespaces 的雲端環境定位與個人免費額度文字；兩套鐵人賽各 30 篇主題；GitHub Flow 步驟；branch protection 可設項目；安全四件套；code search 限定詞與限制；gh 常用指令；開源貢獻 fork 流程；Lauren Tan 演講的核心方法（確定性檢查、禁易誤用、驗證優先）；pstack 的倒金字塔與 verification skill 觀念；AI agent 提示詞注入的真實案例類型。

**需再驗證**：① 影片完整口播內容（無逐字稿）② Lauren Tan 的 10,000 PRs/月、revert 率、個人 2,500 PRs/月的原始出處與口徑 ③ Muse Code 與 Meta Muse 的價格、方案、版本日期（第三方站，2026 年 10 月資訊）④ Copilot code review 的 GA 日期、計費（AI Credits）與 Copilot cloud agent 改名（第三方整理）⑤ GitHub Actions 與 Codespaces 的現行免費額度/計費（以 Billing 頁為準）⑥ 2021/2024 鐵人賽中已改版的功能（Projects、Copilot Workspace、訂閱方案、Advanced Security 名稱）⑦ kucw.io 範例的 `branchs` 筆誤。

---

## Could not verify / Open questions

1. **影片完整內容**：6 支影片皆未取得完整逐字稿/字幕；本報告只用標題、描述、章節摘要。第一支影片「6 種玩法」的具體名稱、Gary Chen 影片中 Skool 社群的完整文章與提示詞模板，皆未核對。
2. **Lauren Tan 數字的原始出處**：10,000 PRs/月（團隊）與 2,500 PRs/月（個人）為演講轉述/自述；第三方整理另有約 2,000、2,462 等數字，口徑不一致，寫手冊時應註明「自述、口徑不一」，不要當成保證。
3. **Muse Code 官方資訊**：價格、方案、版本日期主要來自第三方指南站 https://musecodes.io/（非 Meta 官方），須到 https://dev.meta.ai 再驗證；Muse Code SDK 與 cookbook 的 repo 連結已列出，但未逐一開啟核對內容。
4. **計費與方案時效**：GitHub Actions、Codespaces、Copilot 的免費額度與計費在 2026 年已有變動（美元額度制、AI Credits），本報告以「以 Billing/官方文件為準」標註，寫手冊前須重查。
5. **iThome 舊文時效**：2021 年的 Project Board（beta）、2024 年的 Copilot Workspace/訂閱方案皆已改版，舊文的操作畫面不可直接照抄。
6. **即時數據**：影片觀看數、訂閱數為 2026-12-09 實況快照，之後會變動；引用時請註明日期。
7. **未做的事情**：未登入任何帳號、未加入 Skool/Patreon 等付費社群、未實際跑通任何 Actions workflow 或 Muse Code 指令；所有「建議範本」皆為整理而來，未經實作驗證。

---

## Sources

### 指定來源（逐一已讀）

- YouTube, 松小鼠呀《这个地表最强的网站，普通人如何玩转 Github？》, https://www.youtube.com/watch?v=NtNOk1o6ru8 — 2026-12-09, verified live（頻道/時長/觀看數）+ index（描述/章節）
- YouTube, 技术爬爬虾 TechShrimp《Git+Github核心概念大串讲，从零到一全攻略，详细实战教程》, https://www.youtube.com/watch?v=bWUUHBVg-7E — 2026-12-09, verified live + index
- YouTube, Agent 煉金術士《SpaceXSI Principal Engineer: How to Make AI Write Less Slop》, https://www.youtube.com/watch?v=OPAdcgNb4ts — 2026-12-09, verified live + index
- YouTube, Gary Chen《What CI/CD do you need to know to write programs using AI?》, https://www.youtube.com/watch?v=aCvEYczBVSY — 2026-12-09, verified live + index
- YouTube, Gary Chen《A Deep Dive into pstack! How to Let AI Fully Automate Your Work》, https://www.youtube.com/watch?v=l_xDqUm0MDQ — 2026-12-09, verified live + index
- YouTube, Gary Chen《給非技術人員的 Github 教學，Vibe Coding 必學的基礎技能》, https://www.youtube.com/watch?v=atqcAb7MFAM — 2026-12-09, verified live + index
- kucw.io《免費仔萬歲！使用 GitHub Actions 實作 CI/CD、網路爬蟲》, https://kucw.io/blog/github-actions-intro/ — 2026-12-09, index
- GitHub《GitHub Codespaces》, https://github.com/features/codespaces — 2026-12-09, index
- iThome 鐵人賽 2024, Duran Hsieh《現代化應用程式開發與維運 - GitHub Codespace 與 GitHub Copilot》, https://ithelp.ithome.com.tw/users/20091494/ironman/7995 （含 `?page=2`、`?page=3`）— 2026-12-09, index
- iThome 鐵人賽 2021, Duran Hsieh《不僅是程式碼代管平台 - Github 能做些什麼?》, https://ithelp.ithome.com.tw/users/20091494/ironman/4464 （含 `?page=2`、`?page=3`、RSS https://ithelp.ithome.com.tw/rss/series/4464）— 2026-12-09, index
- 註：iThome 系列頁在研究瀏覽器開啟時遇到 Cloudflare「Just a moment」檢查，未繼續操作（依研究規範不解 CAPTCHA/人機驗證），故以 index 文字擷取 + 分頁 + RSS 交叉核對 30 篇清單。

### 官方文件

- GitHub Flow, https://docs.github.com/en/get-started/using-github/github-flow — index
- Managing a branch protection rule, https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule — index
- Managing security and analysis settings, https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository — index
- Understanding GitHub Code Search syntax, https://github.com/github/docs/blob/main/content/search-github/github-code-search/understanding-github-code-search-syntax.md — index
- Contributing to open source, https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-open-source — index
- GitHub CLI manual, https://cli.github.com/manual/ — index（經第三方 cheatsheet 引用）

### AI 協作與安全（第三方整理，需再驗證處已於內文標註）

- Muse Code 第三方指南, https://musecodes.io/ — 2026-12-09, index
- Meta Model API cookbook, https://github.com/meta-models/meta-model-cookbook — index（經搜尋結果）
- pstack 整理, https://developer.tenten.co/pstack-verification-agent-merge ；https://skip.watch/en/6puKyBbZEGY ；https://www.bundle.app/en/technology/bir-muhendis-dogrulamayla-ayda-2-bin-pryi-uretime-aldi-7e689761-f057-401a-8ba8-23b29e5c7dc1 — index
- Copilot code review, https://codeant.ai/blogs/github-copilot-code-review ；https://www.erol.ca/github-copilot-code-review/ ；https://prlens.dev/guides/how-to-review-copilot-coding-agent-pull-requests — index
- Claude Code GitHub Actions, https://dev.to/attilaalbert/put-an-ai-coding-assistant-in-your-pull-requests-claude-code-github-actions-set-up-safely-3n0p ；https://omniscio.com/guides/claude-code-action-pr-review — index
- AI agent 安全, https://hackernoon.com/why-ai-agent-security-starts-with-permissions-not-prompts ；https://dev.to/anna_danilec/how-llms-are-creating-new-security-risks-in-cicd-pipelines-103b ；https://dev.to/anas_issath/your-ai-coding-agent-is-your-new-attack-surface-43bb — index

### 其他參考

- 分支策略比較, https://dev.to/mathiaspaulenko/git-branching-strategies-compared-gitflow-github-trunk-7bj ；https://blog.amsayed.dev/blog/git-part-4 — index
- gh CLI cheatsheet, https://linuxize.com/cheatsheet/github-cli ；https://devhints.io/gh-cli — index
- GitHub Actions 免費額度整理, https://dev.to/kalemi/is-github-actions-free-9g0 ；https://www.runners.io/blog/is-github-actions-free — index
- GitHub Projects/Discussions/Pages/Releases 綜述, https://www.sysseder.com/2026/05/github-deep-dive-part-1-repositories_01698207151.html — index

### 研究筆記

- `notes/source-01-videos.md`（6 支影片逐一核對紀錄）
- `notes/source-02-kucw-codespaces.md`（kucw.io + Codespaces）
- `notes/source-03-ithome.md`（兩套鐵人賽 30 篇清單）
- `notes/source-04-official-ai.md`（官方文件與 AI 協作補充來源）


## 相關筆記

- [[quest|second-brain 冒險任務]]
- [[notes/second-brain/how-to-build-second-brain|如何建立個人第二大腦]]
- [[notes/ai-tools/mcp-skill-tools-summary|MCP、Skill 與工具討論摘要]]
