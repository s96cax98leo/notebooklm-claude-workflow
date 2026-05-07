# Skill: /project-status

顯示專案的完整進度、知識缺口、建議下一步行動。

## 使用方式
```
/project-status
/project-status --project <name>
```

## Agent 執行步驟

### 1. 讀取 config.json
路徑：`projects/{name}/config.json`

### 2. 掃描各層資料狀態

**收集層（raw/）**
```
raw/01-articles/    : XX 篇（最新：YYYY-MM-DD）
raw/02-competitors/ : XX 份
raw/03-transcripts/ : XX 份（最新：YYYY-MM-DD）
raw/04-user-research: XX 篇
raw/05-market-data/ : XX 份
raw/09-archive/     : XX 份（已處理）
```

**Wiki 知識層**
```
wiki/concepts/      : XX 頁（最新：YYYY-MM-DD）
wiki/entities/      : XX 頁
wiki/sources/       : XX 頁
wiki/market/
  competitors/      : XX 家
  personas/         : XX 個
  segments/         : XX 個
wiki/syntheses/     : XX 份
wiki/business/      : XX 份
```

**商業文件完成度**
```
[ ] MRD（市場需求書）
[ ] PRD（產品需求書）
[ ] 商業模式畫布
[ ] 產品路線圖
[ ] Go-to-Market
[ ] Pitch Deck 大綱
```

### 3. 識別知識缺口

自動偵測以下問題：
- **缺少競品資料**：config 有列競品但 `market/competitors/` 沒有對應頁面
- **缺少用戶研究**：`personas/` 為空
- **缺少市場數據**：`segments/` 沒有 TAM/SAM/SOM 數據
- **Wiki 尚未 ingest**：`raw/` 有未歸檔檔案
- **知識過期**：任何頁面的 updated 超過 30 天

### 4. 顯示建議行動
依缺口優先程度排列：
```
🔴 高優先：
  → /collect --project {name} --mode competitor  （缺少競品資料）
  → /ingest --project {name}                     （有 XX 筆未處理 raw 資料）

🟡 中優先：
  → /collect --project {name} --mode user        （缺少用戶研究）
  → /refine --project {name}                     （NotebookLM 尚未精煉）

🟢 可執行：
  → /competitive --project {name}                （資料充足，可做競品分析）
  → /persona --project {name}                    （用戶資料足夠）
```

### 5. 顯示當前階段
```
當前階段：Discovery（發現）
進度：▓▓▓░░░░░░░  30%

Discovery  → Analysis → Definition → Planning → Presentation
   ▲
```
