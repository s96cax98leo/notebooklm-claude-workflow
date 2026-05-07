# Skill: /collect

多模式資料收集 agent。依模式執行不同搜尋策略，儲存到正確的 raw/ 目錄。
**所有來源（含 WebSearch 結果與手動 URL）均須通過品質評分（≥ 6/10）才可存入 urls.json 並上傳 NotebookLM。**

## 使用方式
```
/collect --project <name> --mode industry
/collect --project <name> --mode competitor
/collect --project <name> --mode user
/collect --project <name> --mode market
/collect --project <name> --mode tech
/collect --project <name> --mode papers      ← 學術期刊論文
/collect --project <name> --mode youtube     ← YouTube 影片
/collect --project <name> --mode url --url "https://..." ← 指定單一 URL
/collect --project <name> --mode url --url "https://...,https://..." ← 多個 URL
/collect --project <name>              ← 互動選擇模式
```

---

## 品質評分機制（Quality Gate）

**所有模式通用**：每個 URL（無論來源是搜尋還是手動輸入）在存入之前，都必須先用 `WebFetch` 抓取頁面內容，並依下列四個維度評分：

| 維度 | 滿分 | 評分標準 |
|------|------|---------|
| **相關性** | 4 分 | 內容是否緊扣 `{topic}` 與 `{keywords}`（4=高度相關，2=部分相關，0=無關） |
| **深度** | 3 分 | 字數 >800 字得 1 分；有數據/引用/案例得 1 分；有清晰結構（章節/表格）得 1 分 |
| **來源** | 2 分 | 知名機構/研究機構/主要媒體得 2 分；個人部落格/未知來源得 1 分；內容農場/廣告為主得 0 分 |
| **時效性** | 1 分 | 2024–2026 年內得 1 分；更早得 0 分 |

**門檻**：總分 **≥ 6/10** 才進入 urls.json（才會被上傳 NotebookLM）。

**快速過濾**（不需 WebFetch，直接排除）：
- URL 已存在於當日或歷史 urls-*.json（重複）
- 標題含 「Just a moment」、「Access Denied」、「Cloudflare」（防火牆頁）
- YouTube URL 在非 youtube 模式下（留給 youtube 模式處理）
- 登入牆（`login`、`signup`、`subscribe` 路徑）

**回報格式**（每個 URL 評分結果）：
```
[8/10] ✓ https://example.com/deep-article
       相關性 4 | 深度 2 | 來源 1 | 時效 1
[5/10] ✗ https://spamsite.com/thin-content  ← 未達門檻，跳過
       相關性 3 | 深度 1 | 來源 1 | 時效 0
```

---

## 八種收集模式

---

### Mode 1: industry（行業趨勢）
**目標**：了解行業現狀、趨勢、痛點
**輸出目錄**：`raw/01-articles/`

搜尋策略（使用 WebSearch，依序執行）：
1. `{topic} {kw1} {kw2} 趨勢 2025 2026`
2. `{topic} 市場現狀 挑戰`
3. `{topic} best practices implementation`
4. `{kw1} {kw2} use cases 案例`
5. `{topic} future direction research`
6. `site:medium.com OR site:substack.com {topic}`
7. `{topic} startup problems pain points`

---

### Mode 2: competitor（競品研究）
**目標**：深度研究競品的功能、定價、優缺點、用戶評價
**輸出目錄**：`raw/02-competitors/`

針對 config 中每個競品執行：
1. `{competitor} pricing plans features`
2. `{competitor} review G2 OR Capterra OR ProductHunt`
3. `{competitor} vs alternatives comparison`
4. `{competitor} customers case study`
5. `{competitor} funding team news 2025`
6. `site:reddit.com {competitor} review problems`

每家競品一個獨立檔案：`{date}-competitor-{slug}.md`

---

### Mode 3: user（用戶研究）
**目標**：收集真實用戶痛點、需求、評論
**輸出目錄**：`raw/04-user-research/`

搜尋策略：
1. `site:reddit.com {topic} problems frustrated`
2. `site:reddit.com {kw1} {kw2} looking for solution`
3. `{topic} user complaints negative review`
4. `"I wish" OR "I want" OR "why can't" {topic}`
5. `{topic} App Store OR Google Play review problems`
6. `{kw1} community forum help question`
7. `{topic} Twitter OR X complaint`

**特別注意**：
- 摘要中保留原始用戶用語（引號格式）
- 標記痛點嚴重程度（高/中/低）

---

### Mode 4: market（市場數據）
**目標**：收集市場規模、成長率、產業報告
**輸出目錄**：`raw/05-market-data/`

搜尋策略：
1. `{topic} market size TAM 2025 2026 billion`
2. `{topic} market growth rate CAGR report`
3. `{topic} industry analysis Gartner OR Forrester OR McKinsey`
4. `{topic} venture capital investment funding 2024 2025`
5. `{kw1} market share statistics`
6. `{topic} enterprise adoption rate survey`

---

### Mode 5: tech（技術調研）
**目標**：了解技術實作、框架、開源工具、技術趨勢
**輸出目錄**：`raw/01-articles/`
**raw_type**：`article`（tags 加入 `tech`）

搜尋策略：
1. `{topic} open source framework github`
2. `{topic} architecture design patterns`
3. `{kw1} {kw2} technical implementation tutorial`
4. `{topic} API integration documentation`
5. `site:github.com {kw1} {kw2} stars`
6. `{topic} performance benchmark comparison`

---

### Mode 6: papers（學術期刊論文）【新增】

**目標**：收集學術論文、研究報告、技術白皮書，取得有引用數據的深度知識
**輸出目錄**：`raw/02-papers/`
**raw_type**：`paper`

**搜尋策略**（使用 WebSearch，依序執行）：

**arXiv（預印本）**：
1. `site:arxiv.org {topic} {kw1}`
2. `site:arxiv.org {topic} survey 2024 2025`
3. `site:arxiv.org {kw1} {kw2} benchmark`

**Semantic Scholar / Papers With Code**：
4. `site:semanticscholar.org {topic} {kw1}`
5. `site:paperswithcode.com {topic} state-of-the-art`

**Google Scholar 替代入口**：
6. `{topic} {kw1} research paper pdf filetype:pdf`
7. `{topic} IEEE OR ACM OR NeurIPS OR ICML OR ICLR 2024 2025`

**學術部落格與摘要**：
8. `{topic} paper summary explained`
9. `site:huggingface.co blog {topic}`
10. `site:ai.googleblog.com {topic}`

**搜尋結果處理**：
- 優先收集 arXiv abstract 頁（可讓 NotebookLM 直接閱讀摘要）
- PDF 直連若 NotebookLM 支援則收集；不支援則改收 abstract 頁
- 記錄：論文標題、作者、年份、引用關鍵發現

**輸出 urls.json 格式**（papers 模式額外欄位）：
```json
{
  "url": "https://arxiv.org/abs/2401.xxxxx",
  "title": "論文標題（中文翻譯）",
  "summary": "核心貢獻（繁體中文，2-3句）",
  "mode": "papers",
  "paper_type": "arxiv|semantic_scholar|conference|journal|blog",
  "year": "2024",
  "authors": "Author A, Author B",
  "venue": "NeurIPS 2024",
  "key_findings": "主要發現（條列式，繁體中文）",
  "search_query": "",
  "date_found": "YYYY-MM-DD",
  "project": ""
}
```

**Markdown 文件格式**（`raw/02-papers/{date}-paper-{slug}.md`）：
```markdown
---
url: <arxiv or paper url>
date_collected: YYYY-MM-DD
project: <name>
raw_type: paper
mode: papers
paper_type: arxiv
year: "2024"
venue: "NeurIPS 2024"
tags: [paper, research]
---
# {論文標題}（{中文翻譯}）

**作者**：{Authors}
**發表場合**：{Venue, Year}
**來源**：{URL}

## 核心貢獻
{繁體中文說明，2-3 段}

## 關鍵數據與發現
- {數據點 1}
- {數據點 2}

## 方法論摘要
{簡要說明實驗設計或方法}

## 對 {project} 的商業相關性
{與本專案的關聯性，繁體中文}

來源：{URL}
```

---

### Mode 7: youtube（YouTube 影片）【新增】

**目標**：收集 YouTube 上的深度教學、演講、訪談、產品演示，由 NotebookLM 直接索引影片內容（支援字幕/文字記錄）
**輸出目錄**：`raw/01-articles/`（子分類為 `video`）
**raw_type**：`video`

**關鍵優勢**：`notebooklm-py` 的 `client.sources.add_url()` 原生支援 YouTube URL，自動提取字幕、摘要，NotebookLM 可對影片內容進行深度問答。

**搜尋策略**（使用 WebSearch，依序執行）：

**教學與技術深度影片**：
1. `site:youtube.com {topic} tutorial explained 2024 2025`
2. `site:youtube.com {topic} {kw1} deep dive`
3. `site:youtube.com {topic} how it works implementation`

**演講與研討會**：
4. `site:youtube.com {topic} conference talk keynote`
5. `site:youtube.com {kw1} {kw2} NeurIPS OR ICML OR Anthropic OR OpenAI`

**產品演示與訪談**：
6. `site:youtube.com {topic} product demo walkthrough`
7. `site:youtube.com {topic} founder interview CEO`
8. `site:youtube.com {topic} expert panel discussion`

**搜尋結果處理**：
- 僅收集 YouTube 正式 URL（格式：`youtube.com/watch?v=VIDEO_ID`）
- 過濾：影片長度 > 5 分鐘（短影片通常內容不足）
- 優先：有字幕的影片（NotebookLM 依賴字幕進行索引）
- 記錄：頻道名稱、影片長度、觀看數、發布日期

**輸出 urls.json 格式**（youtube 模式額外欄位）：
```json
{
  "url": "https://www.youtube.com/watch?v=VIDEO_ID",
  "title": "影片標題（繁體中文翻譯）",
  "summary": "影片核心內容摘要（繁體中文，2-3句）",
  "mode": "youtube",
  "channel": "頻道名稱",
  "duration_min": 45,
  "published": "2024-12-01",
  "view_count_approx": "150K",
  "has_subtitles": true,
  "search_query": "",
  "date_found": "YYYY-MM-DD",
  "project": ""
}
```

**Markdown 文件格式**（`raw/01-articles/{date}-video-{slug}.md`）：
```markdown
---
url: https://www.youtube.com/watch?v=VIDEO_ID
date_collected: YYYY-MM-DD
project: <name>
raw_type: video
mode: youtube
channel: "{頻道名稱}"
duration_min: 45
tags: [youtube, video, tutorial]
---
# {影片標題}（{繁體中文翻譯}）

**頻道**：{Channel}
**發布日期**：{Date}
**影片長度**：約 {N} 分鐘
**來源**：{YouTube URL}

## 影片概要
{影片核心主題與結構，繁體中文}

## 關鍵要點
- {要點 1}
- {要點 2}
- {要點 3}

## 值得深入的片段
- [{timestamp}] {重要片段說明}

## 對 {project} 的商業相關性
{與本專案的關聯性，繁體中文}

來源：{YouTube URL}
```

**NotebookLM 上傳說明**：
YouTube URL 會在 `run.py upload` 時自動被 `client.sources.add_url()` 識別為 YouTube 類型來源（`SourceType.YOUTUBE`），NotebookLM 會自動提取字幕和摘要，無需額外處理。

---

### Mode 8: url（指定 URL 直接匯入）【新增】

**目標**：讓使用者直接提供高品質網頁 URL，跳過搜尋步驟，直接進入品質評分與儲存流程。
**使用情境**：使用者手邊已有特定文章、報告、官方文件，想直接加入 NotebookLM。
**輸出目錄**：依內容自動判斷（見下表）

**執行流程**：
1. 解析 `--url` 參數（支援逗號分隔多個 URL）
2. 對每個 URL 執行快速過濾
3. 用 `WebFetch` 抓取頁面內容
4. 執行品質評分（≥ 6/10 才通過）
5. 依內容類型自動分類，存入對應目錄

**內容類型自動分類**：

| 判斷條件 | 分類 | 輸出目錄 |
|---------|------|---------|
| `youtube.com` | youtube | `raw/01-articles/` (video) |
| `arxiv.org`, `semanticscholar.org`, `acm.org`, `ieee.org` | papers | `raw/02-papers/` |
| URL 含競品名稱（config.competitors）| competitor | `raw/02-competitors/` |
| 其他 | industry | `raw/01-articles/` |

**輸出 urls.json**：存入 `projects/{name}/data/{date}/urls-url.json`

**使用範例**：
```
/collect --project agent-harness --mode url --url "https://example.com/deep-article"
/collect --project agent-harness --mode url --url "https://a.com/article,https://b.com/report,https://arxiv.org/abs/xxxx"
```

**回報格式**：
```
=== URL 模式收集 ===
輸入：3 個 URL

評分結果：
  [9/10] ✓ https://a.com/deep-article        → industry（raw/01-articles/）
         相關性 4 | 深度 3 | 來源 1 | 時效 1
  [7/10] ✓ https://arxiv.org/abs/xxxx        → papers（raw/02-papers/）
         相關性 3 | 深度 2 | 來源 2 | 時效 0
  [4/10] ✗ https://b.com/thin-content        ← 未達門檻，跳過
         相關性 2 | 深度 1 | 來源 1 | 時效 0

通過：2 個 / 跳過：1 個
儲存：projects/{name}/data/{date}/urls-url.json
```

---

## 通用執行步驟

### 1. 讀取專案設定
讀取 `projects/{name}/config.json`，取得 topic、keywords、competitors

### 2. 取得候選 URL

**搜尋模式**（industry / competitor / user / market / tech / papers / youtube）：
- 使用 WebSearch 工具執行上述搜尋
- 每筆搜尋取前 `search_depth` 筆結果
- 先做快速過濾（去除防火牆頁、重複、登入牆）

**URL 模式**（`--mode url --url <urls>`）：
- 直接使用使用者提供的 URL 清單（逗號分隔）
- 同樣套用快速過濾與品質評分

### 3. 品質評分（Quality Gate）

針對每個通過快速過濾的 URL：
1. 使用 `WebFetch` 抓取頁面全文
2. 依四個維度評分（相關性 4 + 深度 3 + 來源 2 + 時效性 1）
3. **≥ 6/10 才繼續處理**，< 6 則記錄並跳過

**YouTube 模式例外**：YouTube URL 不需 WebFetch 評分，直接通過（NotebookLM 自行提取字幕判斷品質）。

### 4. 儲存結果

**urls.json**（供 NotebookLM 上傳）：

| 模式 | 路徑 |
|------|------|
| industry / tech | `projects/{name}/data/{date}/urls-industry.json` |
| competitor | `projects/{name}/data/{date}/urls-competitor.json` |
| user | `projects/{name}/data/{date}/urls-user.json` |
| market | `projects/{name}/data/{date}/urls-market.json` |
| papers | `projects/{name}/data/{date}/urls-papers.json` |
| youtube | `projects/{name}/data/{date}/urls-youtube.json` |

**Markdown 文件**（供 ingest）：

| 模式 | 路徑 |
|------|------|
| industry / tech | `raw/01-articles/{date}-{mode}-{slug}.md` |
| competitor | `raw/02-competitors/{date}-competitor-{slug}.md` |
| user | `raw/04-user-research/{date}-user-{slug}.md` |
| market | `raw/05-market-data/{date}-market-{slug}.md` |
| papers | `raw/02-papers/{date}-paper-{slug}.md` |
| youtube | `raw/01-articles/{date}-video-{slug}.md` |

### 4. 鐵律
**所有摘要必須以繁體中文撰寫。**
數據、引用、URL、論文標題、YouTube 標題保持原文（附繁體中文翻譯）。

### 5. 更新 config.json
```bash
python scripts/update_config.py \
  --project {name} --field last_collect --value {date}
```

### 6. 回報
```
✓ 收集完成：{mode} 模式
  - 新增文章：XX 篇
  - 儲存位置：raw/{dir}/
  - URLs 清單：projects/{name}/data/{date}/urls-{mode}.json
  - 重複跳過：XX 篇

建議下一步：
  /collect --project {name} --mode {next_mode}  ← 繼續收集其他面向
  /upload --project {name}                       ← 上傳 NotebookLM（YouTube URL 自動識別）
```
