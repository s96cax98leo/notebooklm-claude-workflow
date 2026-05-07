# Skill: /competitive

生成完整競品矩陣分析，識別市場缺口與差異化機會。

## 使用方式
```
/competitive --project <name>
/competitive --project <name> --focus pricing
/competitive --project <name> --focus features
/competitive --project <name> --focus positioning
```

## Agent 執行步驟

### 1. 讀取競品資料
讀取 `wiki/market/competitors/` 所有頁面
讀取 `wiki/entities/`（company 類型）相關頁面
讀取 `wiki/sources/`（competitor 類型）相關頁面

如果競品資料不足（少於 3 家），提示：
```
⚠️ 競品資料不足（目前：X 家）
建議先執行：/collect --project {name} --mode competitor
```

### 2. 建立功能矩陣
自動從競品頁面提取功能，建立對比表：

```markdown
## 功能對比矩陣

| 功能維度       | 我們 | CompA | CompB | CompC | CompD |
|--------------|------|-------|-------|-------|-------|
| 核心功能 A    | 計畫 | ✓ 強  | ✓ 普  | ✗     | ✓ 強  |
| 核心功能 B    | 計畫 | ✗     | ✓ 強  | ✓ 普  | ✗     |
| 定價彈性      | -    | 低    | 中    | 高    | 低    |
| 整合能力      | -    | ✓     | ✗     | ✓     | ✓     |
| 目標客群      | -    | 企業  | SMB   | 個人  | 企業  |
```

### 3. 定價分析

```markdown
## 定價策略對比

| 競品    | 免費方案 | 入門價  | 專業價  | 企業價  | 計費方式 |
|--------|---------|---------|---------|---------|---------|
| CompA  | ✗       | $29/月  | $99/月  | 詢價    | 每用戶  |
| CompB  | ✓ 限制  | $19/月  | $79/月  | $299/月 | 訂閱    |
```

### 4. 市場定位圖
以文字描述 2x2 定位矩陣（選擇最關鍵的兩個維度）：
```
           高複雜度
              │
    CompA     │     CompB
              │
──────────────┼────────────── 高價值
              │
    CompC     │     CompD
              │
           低複雜度
```

### 5. 識別市場缺口
分析矩陣，找出：
- 沒有競品佔據的功能象限
- 所有競品都被用戶抱怨的共同弱點
- 有需求但無解決方案的用戶群體
- 定價空白區間

### 6. 差異化建議
基於缺口分析，提出 3 個差異化方向：
```
差異化方向 1：{方向}
  根據：[[sources/xxx]]、[[market/competitors/xxx]]
  機會規模：高/中/低
  進入難度：高/中/低
  建議：...

差異化方向 2：...
差異化方向 3：...
```

### 7. 輸出
儲存至：`wiki/syntheses/competitive-{project}.md`
更新 `wiki/index.md`、`wiki/log.md`

```
✓ 競品分析完成
  - 分析競品：XX 家
  - 功能維度：XX 個
  - 識別缺口：XX 個
  - 儲存：wiki/syntheses/competitive-{project}.md

建議下一步：
  /persona --project {name}  ← 結合用戶畫像確認差異化方向
  /market --project {name}   ← 評估市場規模
```
