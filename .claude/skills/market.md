# Skill: /market

市場機會分析：TAM/SAM/SOM 估算、SWOT 分析、最佳進入點。

## 使用方式
```
/market --project <name>
/market --project <name> --focus size     ← 只做市場規模
/market --project <name> --focus swot     ← 只做 SWOT
/market --project <name> --focus entry    ← 只做進入策略
```

## Agent 執行步驟

### 1. 讀取市場資料
- `wiki/market/segments/`（市場數據）
- `wiki/market/competitors/`（競品數量、規模）
- `wiki/syntheses/`（相關研究報告）
- `wiki/sources/`（raw_type: market-data）

### 2. TAM/SAM/SOM 估算

**自上而下法**（Top-down）：
讀取市場報告數據，依據目標定義縮小範圍

**自下而上法**（Bottom-up）：
競品數量 × 平均收入 × 市場份額估算

**輸出格式**：
```markdown
## 市場規模估算

### TAM（總體可定址市場）
- 規模：USD XX 億
- 計算依據：{方法}
- 資料來源：[[sources/xxx]]（{年份}）
- 成長率：XX% CAGR

### SAM（可服務市場）
- 規模：USD XX 億
- 縮小依據：{地理/行業/規模限制}

### SOM（可獲得市場）
- 規模：USD XX 億
- 假設：3-5年後，在{SAM}中取得{XX}%市佔

### 信心程度：🟢 高 / 🟡 中 / 🔴 低
（根據資料來源的新鮮度和可信度）
```

### 3. SWOT 分析

```markdown
## SWOT 分析

### 優勢（Strengths）—— 內部可控
- S1：{優勢}（依據：[[sources/xxx]]）
- S2：...

### 劣勢（Weaknesses）—— 內部可控
- W1：{劣勢}
- W2：...

### 機會（Opportunities）—— 外部市場
- O1：{機會}（依據：[[market/segments/xxx]]）
- O2：...

### 威脅（Threats）—— 外部市場
- T1：{威脅}
- T2：...

### SO 策略（用優勢抓機會）
{最有價值的策略方向}

### WT 策略（降低劣勢和威脅）
{風險緩解策略}
```

### 4. 市場進入分析

```markdown
## 進入策略分析

### 最佳進入切入點
{哪個細分市場、哪個地區、哪個用戶群體}

理由：
- 競爭程度：低/中/高
- 用戶痛點：高/中/低
- 技術可行：高/中/低
- 付費意願：高/中/低

### 進入障礙
1. {障礙一} — 緩解方式：...
2. {障礙二} — 緩解方式：...

### 最佳進入時機
{現在 / 等待 X 條件 / 不建議} — 理由：...

### 競爭風險
{哪個競品最可能反應，如何因應}
```

### 5. 輸出
儲存至：`wiki/syntheses/market-opportunity-{project}.md`
更新 `wiki/index.md`、`wiki/log.md`

```
✓ 市場分析完成
  - TAM：USD XX 億
  - SAM：USD XX 億
  - SOM（3年）：USD XX 億
  - SWOT：已完成
  - 建議進入點：{切入點}
  - 儲存：wiki/syntheses/market-opportunity-{project}.md

建議下一步：
  /mrd --project {name}   ← 市場需求書
  /canvas --project {name} ← 商業模式畫布
```
