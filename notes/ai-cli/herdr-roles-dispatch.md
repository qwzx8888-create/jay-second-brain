---
title: herdr 角色與自動派工 — 修正版（無內建角色，派工靠 lead 用 CLI）
type: synthesis
aliases: []
categories: [ai-cli, herdr]
sources:
  - url: https://herdr.dev/tui/docs/agent-automation/
    title: herdr agent automation
    accessed: 2026-12-09
  - url: https://herdr.dev/docs/integrations
    title: herdr integrations
    accessed: 2026-12-09
status: active
stale_after: 2027-03-12
lang: zh-TW
created: 2026-12-09
updated: 2026-12-13
---

# herdr 角色與自動派工 — 修正版（無內建角色，派工靠 lead 用 CLI）

> 全文版，照 Notion 原文搬過來，未改寫內容。
> Notion：https://app.notion.com/p/4310788e64e581eda370c78a3cd82fa5?pvs=204
> NotebookLM「第二大腦」來源 5｜PARA：Resources｜Status：已整理｜整理日期 2026-12-09

整理日期：2026-12-09，交叉檢查日期：2026-12-09 09\:21-09\:31
來源：Muse 用網頁搜尋查 herdr 官方文件，再由 Claude、ChatGPT、Gemini、Grok、Perplexity 五家網頁版交叉檢查同一題，Muse 再對原始來源核對指令出處與埠號。

## 結論（已修正）

你的理解是對的：herdr TUI v0.9.5 沒有內建 lead、orchestrator、coder、reviewer 角色設定，也沒有任務佇列或自動派工。這些名字只是使用者給窗格／Agent 取的標籤，派工要靠 lead 這個 Agent 自己用 herdr CLI 指揮其他窗格。五家全部一致。

## herdr 提供什麼、不提供什麼

提供：工作區／分頁／窗格、working／blocked／idle／done／unknown 狀態顯示、CLI 與 socket API。
不提供：內建角色、任務佇列、自動分配。官方文件說 herdr 可以當自動化層，一個 Agent 可以幫其他 Agent 開工作、看狀態、收結果，但那個會派工的 lead 是用提示詞教出來的，不是 herdr 變出來的。

## 名字只是別名

Agent 名稱格式是 \[a-z\]\[a-z0-9\_-\]\{0,31\}，在 live Agent 之間要唯一。名稱是目前窗格裡那個 Agent 的方便別名，Agent 結束、被釋放或被取代時就會清除，不會永久改窗格名字。

## 要讓 lead 真的會派工，正確步驟

1. 裝 herdr skill，教 lead 怎麼用 herdr CLI：
npx skills add herdrdev/herdr --skill herdr -g
也可以用 herdr --skill 印出隨版本附的 skill 檔，貼進 Agent 的指示。skill 開頭就寫：只有 HERDR\_ENV=1 時才能用 herdr CLI，lead 必須先檢查 test "\$\{HERDR\_ENV:-\}" = 1，不在 herdr 窗格裡就要停下來。
2. 裝整合（選用，但建議裝）：
herdr integration install claude
herdr integration install codex
整合是讓狀態偵測更精準、讓 herdr 能在重開機後恢復同一個 session，不是取代程序偵測。沒裝整合，herdr 還是會用畫面偵測認 Agent。
3. 切窗格：窗格要先存在，而且要停在 shell 提示字元。agent start 不會自己建窗格，也不會切窗格、移動版面。
4. 起名：herdr agent rename w1:p2 reviewer，只對已經被偵測到的 Agent 有效。
5. 給 lead 提示詞：明講用 herdr 指揮、不要發明 MCP、subagent 或 tmux，角色分工、誰只能寫、誰只能看、做完要回報什麼。

## Perplexity 的質疑是錯的（已對原文核對）

Perplexity 說官方文件查不到 herdr integration install，也查不到 npx skills add，這是錯的。Muse 直接開了原文：

- herdr integration install claude／codex 等，官方 Integrations 頁就有，寫明可以在 herdr 設定裡的 integrations 分頁裝，或手動跑指令。
- npx skills add herdrdev/herdr --skill herdr -g，官方 Agent skill file 頁就有，寫明用 npx skills 安裝，-g 是全域安裝。

## lead 派工實際會用的指令

herdr agent list
herdr pane list
herdr pane split --current --direction right --cwd "\$PWD" --no-focus
herdr agent start reviewer --kind codex --pane \<pane-id>
herdr agent prompt reviewer "Review the current diff" --wait --timeout 120000
herdr agent wait reviewer --until blocked --timeout 120000
herdr agent read reviewer --source recent-unwrapped --lines 120
herdr agent send-keys reviewer esc
herdr pane run／herdr pane wait-output／herdr pane read

## orchestrator 和 lead 是同一回事

五家一致：herdr 官方沒有這兩個概念，都是指用 CLI 指揮其他窗格的那個 Agent，只是名字不同。

## FCC 的坑（已確認）

herdr agent start coder --kind codex 會啟動原生 codex，因為 --kind 是選 canonical executable，會繞過 FCC 本機代理 127.0.0.1:8082。Claude、Grok、Perplexity、ChatGPT 四家確認，Gemini 語氣較保留，說若未經 FCC 包裝或代理設定，可能繞過。
想走 FCC 的正確做法：在窗格裡直接打 fcc-codex，再由 herdr 以程序／畫面偵測認出、rename 命名後派工。Perplexity 提醒：能否辨識取決於 fcc-codex 最後執行的程序是否為 codex，文件無明確保證、未實測，裝好後要實際跑一次確認狀態顯示。

## Aider 的限制

五家一致：herdr 支援表與 kind 清單都沒有 Aider，agent start --kind 無法啟動它。狀態可能顯示 unknown 或不顯示；agent prompt --wait 依賴狀態變化，可能出現 agent\_prompt\_stalled。只能改用 pane run／pane wait-output／pane read 當一般終端機操作，無法享受整合帶來的精準狀態與自動化。reviewer 不要用 fcc-aider，用 Codex 或 Claude 比較順。

## 可以直接貼給 lead 的提示詞模板

你是 lead，跑在 herdr 裡面。用 herdr CLI 指揮其他 Agent，不要自己發明 MCP、subagent 或 tmux。
先確認 HERDR\_ENV=1，如果不是 1 就停下來跟我說。再跑 herdr agent list，確認 coder 和 reviewer 在不在。
角色：

- coder：負責寫程式，只能它改檔案
- reviewer：負責看 diff，只給意見，不要改檔案
任務：（寫一句總任務）
流程：你先叫 coder 做，做完等它 idle，再叫 reviewer 看，reviewer 有意見就叫 coder 改，改完再看一次。最後把結果和改了哪些檔案回報給我。

## AI 團隊交叉檢查（2026-12-09 09\:21-09\:31）

五家都在私人電腦 Chrome、同一帳號使用者、免費版開新對話問同一題，都有列來源連結，無登入失效、驗證或額度問題。Perplexity 回答後出現升級至 Pro 推銷卡片，但回答已完成，不影響結果。

- Claude：[（私人對話連結已移除）](（私人對話連結已移除）)
- ChatGPT：[（私人對話連結已移除）](（私人對話連結已移除）)
- Gemini：[（私人對話連結已移除）](（私人對話連結已移除）)
- Grok：[（私人對話連結已移除）](（私人對話連結已移除）)
- Perplexity：[（私人對話連結已移除）](（私人對話連結已移除）)
共識：沒有內建角色與自動派工，派工靠 lead 用 CLI。分歧只在細節語氣：FCC 繞過問題以 Claude／Grok／Perplexity 最肯定，Gemini 最保留；integration install 與 npx skills add 的官方出處，僅 Perplexity 明確表示查不到，Muse 對原文後確認兩條指令都有官方出處，Perplexity 是錯的。

## 來源（原始來源優先）

- herdr Agent automation：[https://herdr.dev/tui/docs/agent-automation/](https://herdr.dev/tui/docs/agent-automation/)
- herdr CLI reference：[https://herdr.dev/tui/docs/cli-reference/](https://herdr.dev/tui/docs/cli-reference/)
- herdr Agents 支援表：[https://herdr.dev/tui/docs/0.8.2/agents/](https://herdr.dev/tui/docs/0.8.2/agents/)
- herdr Integrations：[https://herdr.dev/docs/integrations](https://herdr.dev/docs/integrations)
- herdr Agent skill file：[https://herdr.dev/tui/docs/0.9.4/agent-skill/](https://herdr.dev/tui/docs/0.9.4/agent-skill/)
- herdr skill 原始檔 v0.9.5：[https://raw.githubusercontent.com/herdrdev/herdr/refs/tags/v0.9.5/skills/herdr/SKILL.md](https://raw.githubusercontent.com/herdrdev/herdr/refs/tags/v0.9.5/skills/herdr/SKILL.md)

## 未來規則

以後所有 AI 網頁回答都要列出來源連結，Muse 再開啟連結確認，免費版 AI 胡說的可能性較高，不能只信總結，也不能只信多數。提問前提本身也可能有誤，要先核對前提再問。


## 相關筆記

- [[notes/ai-cli/herdr-multi-agent|herdr 多 Agent 編排]]
- [[notes/ai-cli/fcc-team-integration|FCC 免費 AI-CLI 團隊整合]]
