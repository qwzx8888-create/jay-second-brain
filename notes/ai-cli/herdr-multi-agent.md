---
title: herdr 多 Agent 編排 — 修正版（TUI 優先）
type: synthesis
aliases: []
categories: [ai-cli, herdr]
sources:
  - url: https://github.com/herdrdev/herdr
    title: herdr (herdrdev/herdr)
    accessed: 2026-12-08
  - url: https://herdr.dev/docs/tui/configuration/supported-agents
    title: herdr TUI supported agents
    accessed: 2026-12-08
status: active
stale_after: 2027-03-12
lang: zh-TW
created: 2026-12-08
updated: 2026-12-13
---

# herdr 多 Agent 編排 — 修正版（TUI 優先）

> 全文版，照 Notion 原文搬過來，未改寫內容。
> Notion：https://app.notion.com/p/4300788e64e5817fb250c33ac1500d78?pvs=204
> NotebookLM「第二大腦」來源 4｜PARA：Resources｜Status：已整理｜整理日期 2026-12-08

整理日期：2026-12-08，交叉檢查日期：2026-12-08 15\:02-15\:14
來源：Muse 用網頁搜尋查 herdr 官方資料，再由 Claude、ChatGPT、Gemini、Grok、Perplexity 五家網頁版交叉檢查同一題，Muse 再對原始來源核對版本與埠號。

## 結論（已修正）

herdr 可以加進來，能提升團隊協作效能，而且跟 FCC、CC-SWITCH、magpie、EasyCLIProxyAPI 不在同一層，不會直接衝突。它是第六層編排層，負責多 Agent 同時跑、狀態顯示、斷開續跑與 lead 協調。之前四套解決的是要連哪個模型、走哪個帳號，herdr 解決的是多個 Agent 同時跑時怎麼不打架、怎麼知道誰卡住了。

## 修正說明（重要）

Muse 提問時的前提是錯的：不是 TUI 和桌面版都跑在 herdr-core 上。正確是只有桌面版用 herdr-core，TUI 有自己的伺服器。ChatGPT 和 Grok 糾正了這個前提，Claude、Gemini、Perplexity 是順著錯誤前提回答的。

## herdr 是什麼

終端多工器，專門給 AI 寫碼 Agent 用，概念像 tmux，但懂 Agent。單一 Rust 二進位，Apache 2.0，herdrdev/herdr，超過 5 萬 stars。
它擁有的是終端和狀態，不是模型。它不是一個 Agent，本身沒有模型、不會送任何 token。每個 Agent 還是跑在自己原本的 CLI 裡，在一個真的終端窗格中。
它多了三樣東西：側邊欄顯示 working、blocked、done、idle；關掉視窗也不會停，重新打 herdr 就回來；有 CLI 和 socket API，可以讓一個 lead Agent 去開窗格、發提示給其他 Agent、等它做完。
支援 22 種 Agent CLI，包括 Claude Code、Codex、Cursor、OpenCode、Grok、Pi、Devin、Kimi、Hermes。

## TUI 與桌面版（重點修正）

- 終端版 TUI v0.9.5：在終端裡跑，有自己的伺服器，重開機後可以恢復 Agent session，適合習慣待在終端、走 SSH 的人。
- 桌面版 Desktop App v0.1.16／v0.1.18＋herdr-core v0.1.21／v0.1.22：原生視窗，跑在 herdr-core 上，介面是用檔案定義的，可以自訂版面和手機控制。
- 兩軌不共用 Agent：在 TUI 開的 Agent 不會出現在桌面版，反過來也一樣。
- Grok 說的桌面版 v1.3.0、TUI v1.0.1 是錯的，正確是上面寫的 v0.9.5、v0.1.18、v0.1.22。
- herdr-core 的 GitHub 正確組織是 herdrdev/herdr-core，ChatGPT 說的 herdr-app/herdr-core 是錯的。

## 建議：Windows 11 先裝 TUI

四家建議先裝 TUI，只有 Grok 建議先裝桌面版。Muse 對完官方資料，也建議先裝 TUI：

- TUI 是 v0.9.5，成熟多了；桌面版才 v0.1.18，還是很早期。
- TUI 重開機後可以恢復 Agent session，桌面版不行，重開就是一個新的 shell。
- 你已經習慣在終端用 fcc-claude 這些指令，TUI 跟你現在的流程最合。
桌面版比較好的地方是原生視窗、可以自訂版面、用手機控制，但那是加分項，不是取代品。不要兩個同時裝了又以為它們會同步。

## 埠號與設定檔（已核對）

- FCC 8082、magpie 3425、CC-SWITCH 路由模式 15721、EasyCLIProxyAPI 8317，herdr 無固定對外埠號。Claude 和 ChatGPT 這次說對了。
- Gemini 說 FCC 8080、magpie 18080 是錯的，不要用。
- TUI 到底支援哪 9 個 FCC Agent，五家說法不一致，Claude 說全部支援，ChatGPT 和 Gemini 說部分不支援。裝之前一定要先開官方支援清單確認：[https://herdr.dev/docs/tui/configuration/supported-agents](https://herdr.dev/docs/tui/configuration/supported-agents)
- 設定檔路徑四家四種說法，至少有三家是錯的或過時了，裝的時候以官方文件為準。

## 會不會衝突

不會衝突在埠號和設定檔上。herdr 不走 FCC、magpie、CC-SWITCH、ECPA 的 HTTP 代理埠，也不會改 \~/.claude/settings.json，不會改 base URL。在窗格裡打 fcc-claude，它還是走 FCC 的 server，模型來源不變。
真正要注意的是：

- 不要再套一層 tmux。herdr 本身就是多工器，預設前綴也是 ctrl+b，再套一層會打架，選一個就好。
- 一定要用 worktree 分開。herdr 不會自動防止兩個 Agent 改同一個檔案，一定要 herdr worktree create 每人一個分支，不然還是會衝突。
- 並行會燒額度更快。三個 Agent 同時跑，免費額度是用三倍速度在燒，FCC 加 magpie 或 ECPA 的備援輪替就更重要。
- 跳過許可的模式可以讓 Agent 不問你就跑指令，只用在你信任的 repo，最好是在 worktree 或沙箱裡。

## 加進來後的六層架構

模型供給 FCC，再到代理轉換 magpie 或 ECPA，再到設定切換 CC-SWITCH，再到執行殼 9 個 fcc- CLI，再到編排 herdr。
實際跑法：先開 FCC server，再打 herdr，切三個窗格，左邊 lead 用 fcc-claude，右上 coder 用 fcc-codex，右下 reviewer 用 fcc-aider，各自在不同 worktree。給 lead 一句話，叫它用 herdr CLI 去協調另外兩個，你只要看側邊欄誰是 blocked，過去按一下許可就好。
安裝：終端版 Windows PowerShell 是 powershell -ExecutionPolicy Bypass -c "irm [https://herdr.dev/install.ps1](https://herdr.dev/install.ps1) \| iex"；桌面版 Windows PowerShell 是 irm [https://releases.herdr.dev/app/install.ps1](https://releases.herdr.dev/app/install.ps1) \| iex，裝完會出現在開始選單。

## AI 團隊交叉檢查（2026-12-08 15\:02-15\:14）

五家都在私人電腦 Chrome、同一帳號使用者、免費版開新對話問同一題，都有列來源連結。

- Claude：[（私人對話連結已移除）](（私人對話連結已移除）)
- ChatGPT：[（私人對話連結已移除）](（私人對話連結已移除）)
- Gemini：[（私人對話連結已移除）](（私人對話連結已移除）)
- Grok：[（私人對話連結已移除）](（私人對話連結已移除）)
- Perplexity：[（私人對話連結已移除）](（私人對話連結已移除）)
共識：herdr 是編排層、能提升並行與持久化、四家建議先裝 TUI。
矛盾：herdr-core 歸屬、該選哪一軌、TUI 支援哪些 Agent、埠號、設定檔路徑、版本號、herdr-core GitHub 組織。

## 來源（原始來源優先）

- herdr 官網：[https://herdr.dev/](https://herdr.dev/)
- herdr TUI GitHub：[https://github.com/herdrdev/herdr](https://github.com/herdrdev/herdr)
- herdr Desktop App GitHub：[https://github.com/herdrdev/herdr-app](https://github.com/herdrdev/herdr-app)
- herdr-core GitHub：[https://github.com/herdrdev/herdr-core](https://github.com/herdrdev/herdr-core)
- herdr TUI 與 Desktop 比較：[https://getmoshi.app/articles/herdr-core-vs-tui](https://getmoshi.app/articles/herdr-core-vs-tui)
- herdr 支援 Agent 清單：[https://herdr.dev/docs/tui/configuration/supported-agents](https://herdr.dev/docs/tui/configuration/supported-agents)

## 未來規則

以後所有 AI 網頁回答都要列出來源連結，Muse 再開啟連結確認，免費版 AI 胡說的可能性較高，不能只信總結，也不能只信多數。提問前提本身也可能有誤，要先核對前提再問。


## 相關筆記

- [[notes/ai-cli/herdr-roles-dispatch|herdr 角色與自動派工]]
- [[notes/ai-cli/fcc-team-integration|FCC 免費 AI-CLI 團隊整合]]
- [[notes/cross-machine/tailscale-herdr-muse-chatgpt-antigravity|Tailscale 跨機整合]]
