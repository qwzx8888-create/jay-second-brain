---
title: FCC 免費 AI-CLI 團隊整合 — 修正版埠號
type: synthesis
aliases: []
categories: [ai-cli, fcc]
sources:
  - url: https://github.com/Alishahryar1/free-claude-code
    title: free-claude-code (FCC)
    accessed: 2026-12-08
status: draft
stale_after: 2027-03-12
lang: zh-TW
created: 2026-12-08
updated: 2026-12-17
---

# FCC 免費 AI-CLI 團隊整合 — 修正版埠號

> 全文版，照 Notion 原文搬過來，未改寫內容。
> Notion 原文（連結移除）。
> NotebookLM「第二大腦」來源 3｜PARA：Resources｜Status：已整理｜整理日期 2026-12-08

整理日期：2026-12-08，交叉檢查日期：2026-12-08 12\:37-12\:43
來源：Muse 用網頁搜尋查四套工具官方 README／PyPI，再由 Claude、ChatGPT、Gemini、Grok、Perplexity 五家網頁版交叉檢查同一題，Muse 再對原始來源核對埠號。

## ⚠️ 安全警告（2026-12-17 P0 止血，status 改 draft）

本頁 status 已改為 `draft`：在下列安全設定完成並複核前，不維持 `active`，也不建議照「常駐」建議直接部署。

經原始碼核對，FCC 預設值有暴露風險：

- 預設 `HOST=0.0.0.0`，即監聽所有網路介面，不只本機。
- 預設驗證關閉（Require API Authentication 未開啟）。
- 預設 token 為公開值，等同沒有秘密可言。

三者疊加時，服務經 Tailscale／區網可被無認證讀取（例如模型清單端點），同網段或 tailnet 內其他裝置不需憑證即可連上。不要把「端點寫 127.0.0.1」誤讀為「只聽本機」：用戶端連 127.0.0.1 與伺服器監聽範圍是兩回事。

啟用／常駐前必須先完成：

1. 在管理介面（本機 `http://127.0.0.1:8082/admin`）把 Server Host 改成 `127.0.0.1`，只聽本機迴路。
2. 開啟 Require API Authentication。
3. 把預設 token 換成自訂的強隨機值（不要沿用公開預設值，不要把新 token 寫進公開筆記或 repo）。
4. 重啟 `fcc-server`，再從另一台同網段／tailnet 裝置驗證：未帶憑證應連不上或被拒，帶正確憑證的本機用戶端應可正常使用。
5. 之後每次升級 FCC 後複查這三項設定，預設值可能被新版重置。

## 結論（已修正）

不要四套全開。四套有七成重疊，都在搶誰來決定 Claude Code 要連哪個模型、走哪個帳號。推薦三層式：FCC 當唯一入口，magpie 或 EasyCLIProxyAPI 擇一當上游池，CC-SWITCH 只做手動切換備援，留在直接模式。

## 正確埠號版（重點修正）

- FCC fcc-server：127.0.0.1:8082，預設 OpenAI 相容端點是 [http://127.0.0.1:8082/v1）。官方](http://127.0.0.1:8082/v1%E3%80%82%E5%AE%98%E6%96%B9) README 有寫，五家一致。
- magpie：127.0.0.1:3425。官方 README 明寫本地閘道跑在 3425。ChatGPT 說對了，Claude、Grok、Perplexity 說的 8787 是錯的，不要用。
- CC-SWITCH 路由模式：127.0.0.1:15721。官方說路由模式才跑這個本地閘道，做格式轉換、備援、健康檢查。ChatGPT 說對了，Claude、Grok、Perplexity 說的 11434 是錯的，11434 其實是 Ollama 的預設埠。
- CC-SWITCH 直接模式：不跑代理，只改設定檔。所以 Gemini 說 CC-SWITCH 不做代理，只對了一半，是指直接模式；ChatGPT 說它內建 Gateway，也只對了一半，是指路由模式。
- EasyCLIProxyAPI／CLIProxyAPI：四家一致說 8317。請以本機 ECPA 首頁顯示的端點為準，不要硬記。

教訓：這次是少數對、多數錯，投票投不出真相，一定要回原始來源。

## 四套定位

- FCC：模型供給加統一入口。61 個合乎服務條款的供應商，每月 13 億以上免費額度，支援 11 到 12 種殼，包括 Claude Code、Codex、Pi、OpenCode、Cline、Hermes、Grok Build、Muse Code、Aider、Antigravity CLI。
- CC-SWITCH：設定切換器。管理 Claude Code、Codex、Gemini CLI 等工具的供應商設定，第一次啟動會備份原設定到 \~/.cc-switch/backups/live-first-write/。
- magpie：多帳號模型閘道。一個本地閘道服務全部 Agent，額度用完自動跳下一個帳號或模型，支援路由群組、用量追蹤、隱私遮罩。
- EasyCLIProxyAPI：多帳號聚合加 OAuth 集中授權。支援 Codex、Claude、Antigravity、Kimi、xAI 的瀏覽器授權，一鍵設定 16 種以上 AI 寫碼工具，能看剩餘額度、token 用量、快取命中率。

## 推薦架構

主力：FCC，fcc-server 常駐（前提：已完成上節安全警告的四步設定並驗證只聽本機、驗證開啟、token 已更換；未完成前不要常駐，也不要對區網／Tailscale 暴露），fcc-claude 當主力寫碼。
備援：magpie 或 EasyCLIProxyAPI，選一個。把另外的免費帳號或訂閱放進去，做成路由群組，例如 group/daily-coding。FCC 某個供應商回 429 或額度用完時，不用換工具，只要把模型改成那個群組名稱。
手動開關：CC-SWITCH，平常不開路由，只留著當需要切到付費或特殊供應商時一鍵切過去，切完再切回來。
啟動順序：一次只開一個閘道。先開 FCC 確認 fcc-claude 能跑，再關掉去試 magpie 或 ECPA，最後決定日常主力。不要兩個閘道同時指同一個 \~/.claude/settings.json。

## 9 個 CLI 分工

- fcc-claude：總指揮、規劃、重構，吃最強模型
- fcc-codex：快速改碼、寫測試、修小 bug，吃中型模型
- fcc-aider：git 感知的精準小修改，專門做 diff 很小的事
- fcc-pi、fcc-cline：輕量任務、編輯器內補全，吃小模型
- fcc-hermes、fcc-muse：本地或特殊模型測試、創意與文件
- fcc-grok：需要即時資訊時再叫
- fcc-agy：Antigravity CLI，Google 週額度制，留給需要時用，不要當日常
原則：小事用小模型，大事才用大模型。同一專案只開一個主要 agent，平行時用不同模型池，避免打爆同一免費帳號。

## 額度輪替與備援

備援三層：FCC 內選主要模型，再到 ECPA／magpie 多帳號 failover，最後 CC-SWITCH 保留一組可直連備援。
模型分級、額度輪替、快取、任務拆小，是免費額度撐得久的四個槓桿。不要把全部工作只押在一個免費供應商上，免費額度由各家供應商控制、隨時會變。

## AI 團隊交叉檢查（2026-12-08 12\:37-12\:43）

五家都在私人電腦 Chrome、同一帳號使用者、免費版開新對話問同一題，都有列來源連結。

- Claude：[（私人對話連結已移除）](（私人對話連結已移除）)
- ChatGPT：[（私人對話連結已移除）](（私人對話連結已移除）)
- Gemini：[（私人對話連結已移除）](（私人對話連結已移除）)
- Grok：[（私人對話連結已移除）](（私人對話連結已移除）)
- Perplexity：[（私人對話連結已移除）](（私人對話連結已移除）)
共識：FCC 當唯一入口，ECPA 或 magpie 擇一當上游池，CC-SWITCH 只做切換備援。
矛盾：magpie 埠號、CC-SWITCH 埠號與是否代理、FCC repo 是哪個 fork、支援數量 61 或 50+、Gemini 和 Grok 超過 800 字上限。

## 來源（原始來源優先）

- Free Claude Code PyPI：[https://pypi.org/project/free-claude-code/](https://pypi.org/project/free-claude-code/)
- Free Claude Code GitHub Alishahryar1：[https://github.com/Alishahryar1/free-claude-code](https://github.com/Alishahryar1/free-claude-code)
- CC-SWITCH GitHub：[https://github.com/farion1231/cc-switch](https://github.com/farion1231/cc-switch)
- magpie GitHub：[https://github.com/yetone/magpie](https://github.com/yetone/magpie)
- EasyCLIProxyAPI GitHub：[https://github.com/router-for-me/EasyCLIProxyAPI](https://github.com/router-for-me/EasyCLIProxyAPI)
- magpie 官網：[https://usemagpie.ai/docs/start](https://usemagpie.ai/docs/start)

## 未來規則

以後所有 AI 網頁回答都要列出來源連結，Muse 再開啟連結確認，免費版 AI 胡說的可能性較高，不能只信總結，也不能只信多數。


## 相關筆記

- [[notes/ai-cli/herdr-multi-agent|herdr 多 Agent 編排]]
- [[notes/ai-cli/herdr-roles-dispatch|herdr 角色與自動派工]]
- [[notes/cross-machine/tailscale-herdr-muse-chatgpt-antigravity|Tailscale 跨機整合]]
