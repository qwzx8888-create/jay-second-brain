# jay-second-brain 第二大腦總目錄

> 版本：v2.0.0（2026-12-15 乾淨公開版重建）｜本頁是入口，先讀這頁與 `SCHEMA.md`，再點進各檔案。
> 本 repo 只含經公開前驗證的公開內容。內容授權 CC BY-SA 4.0（見 `LICENSE`）。

## 知識分類

分類用兩層：第一層是 PARA，第二層是主題。不要超過兩層。

| 資料夾 | PARA | 主題 | 說明 |
|---|---|---|---|
| `guides/` | Resources | 指導手冊 | 可以照著做的長篇手冊 |
| `guides/taigi-production/` | Resources | Taigi Production 台語文生產方法 | 台語文輸出規則與方法文件 |
| `notes/second-brain/` | Resources | 第二大腦方法論 | 怎麼做第二大腦、PARA、Zettelkasten、查證規則 |
| `notes/ai-cli/` | Resources | 免費 AI-CLI 團隊 | FCC、CC-SWITCH、magpie、ECPA、herdr 方法 |
| `notes/ai-tools/` | Resources | AI 工具解析 | 單一工具的深入查證 |
| `notes/cross-machine/` | Resources | 跨機整合 | Tailscale、Herdr 與 AI 工具跨裝置方法 |

## 全部內容對照表

| # | 標題 | GitHub 路徑 | 狀態 |
|---|---|---|---|
| 1 | 如何建立個人第二大腦知識庫 | `notes/second-brain/how-to-build-second-brain.md` | 公開版 |
| 2 | FCC 免費 AI-CLI 團隊整合 | `notes/ai-cli/fcc-team-integration.md` | 公開版 |
| 3 | herdr 多 Agent 編排 | `notes/ai-cli/herdr-multi-agent.md` | 公開版 |
| 4 | herdr 角色與自動派工 | `notes/ai-cli/herdr-roles-dispatch.md` | 公開版 |
| 5 | Tailscale + Herdr 跨機整合 | `notes/cross-machine/tailscale-herdr-muse-chatgpt-antigravity.md` | 公開版 |
| 6 | Desktop Commander + MCP 讓 Gemini 存取本機 | `notes/ai-tools/desktop-commander-mcp-gemini.md` | 公開版 |
| 7 | AI 與人協作 GitHub 指導手冊 | `guides/ai-github-handbook.md` | 公開版 |
| 8 | Taigi Production 台語文生產方法 | `guides/taigi-production/README.md` | 公開版 |
| 9 | SkillOps 三技能精簡對照表 | `notes/ai-tools/skillops-suite-comparison.md` | 公開版 |
| 10 | MCP、Skill 與工具討論摘要 | `notes/ai-tools/mcp-skill-tools-summary.md` | 公開版 |
| 11 | Taigi Production 執行指令 | `guides/taigi-production/Taigi_Production_Runtime_instructions.md` | 公開版 |
| 12 | Taigi Production 規格 v2.0.0 | `guides/taigi-production/Taigi_Production_Specification_v2.0.0_Stable.md` | 公開版 |

入口與規範檔：`README.md`（repo 說明）、`SCHEMA.md`（frontmatter 與寫入規範）、`CHANGELOG.md`（版本紀錄）、`LICENSE`（CC BY-SA 4.0）。

## 新知識加入流程

1. 先查證：值得的先交叉檢查，再對原文核對，列來源連結。
2. 寫入：依 `SCHEMA.md` frontmatter 與 wikilinks 規範加 Markdown 檔，更新本目錄。
3. 公開前驗證：隱私 scrub、宣稱降級、來源核對，未確認可公開者不寫入。
4. 走 PR 流程：開分支、開 PR、等 CI、合併，不要直接推 main。
5. 版本：加新主題升 minor，只修錯字升 patch，大改結構升 major。

## 不放進來的東西

- 公司資料、客戶資料、私人材料，一律不放。
- `.env`、API Key、金鑰、密碼，一律不放。
- 沒有來源連結、沒有經過原文核對的 AI 回答，不放。
