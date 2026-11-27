# 李家耳鼻喉科診所 — 2026 數位旗艦展示專案包 (v1.2 GitHub Pages /lee/ 正式綁定版)

本壓縮包內含 100% 完整零依賴靜態部署檔案，支援直接上傳 GitHub Pages、Cloudflare Pages 或診所獨立網域主機：

1. **三步驟快速上線**：
   - 第 1 步：開啟 `data/clinic-ssot.json`，將示範診所名稱、開業執照字號、實際門診表與真實聯絡電話替換為貴院核准資料。
   - 第 2 步：執行 `python3 scripts/sync_ssot.py` 驗證收費與端點一致性。
   - 第 3 步：將整包檔案推送至 GitHub 儲存庫並啟用 GitHub Pages（根目錄已內附 `.nojekyll`，確保 `/.well-known/ucp` 與 `/.well-known/ai-catalog.json` 不會被過濾）。
2. **內建五大系統與極限 10 維度 `*EO` 檔案清單**：
   - `index.html`：整合品牌行銷官網、雙診間即時看診燈號、三步智慧預約掛號、24hr AI 語音紅旗分流接線客服、HL7 FHIR R4 雲端病歷資料庫與 `*EO` 測試台。
   - `llms.txt` / `llms-full.txt` / `pricing.md` / `okf/*.md`：供 Google AI Overviews、ChatGPT、Perplexity、Gemini 與 Claude 檢索引用之結構化知識層。
   - `.well-known/ai-catalog.json` / `.well-known/ucp` / `haotian-webmcp-bridge.js`：支援 Chrome WebMCP 與 AgentReady 代理互動標準。
