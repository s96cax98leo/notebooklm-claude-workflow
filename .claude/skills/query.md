# Skill: /query

對 wiki 知識庫提問，取得有來源引用的深度回答。
支援自由問答、結構化分析、跨頁面合成。

## 使用方式
```
/query --project <name> "問題"
/query --project <name> "問題" --save
/query --project <name> --list-questions     ← 顯示建議問題
```

## 適用情境
- 「目前 wiki 對 X 說了什麼？」
- 「我們的產品應該優先做哪個功能？」
- 「哪個競品在 Y 方面最弱？」
- 「用戶最痛的 3 個點是什麼？」

## Agent 執行步驟

### 1. 解析問題
分析問題涉及的 wiki 類型：
- 概念問題 → concepts/
- 競品問題 → market/competitors/
- 用戶問題 → market/personas/ + sources（user-research）
- 市場問題 → market/segments/ + syntheses
- 產品問題 → 跨多種類型

### 2. 讀取 wiki/index.md
找出與問題最相關的 10-15 個頁面。
**Project Scope**：只讀取 frontmatter 中 `project: {name}` 的頁面，
以及 type 為 concept/entity 的通用頁面（這些是跨專案共用知識）。

### 3. 讀取相關頁面
按相關度排序讀取，累積知識直到問題可以回答。

### 4. 合成回答
**回答格式**：
```markdown
## 問題：{question}
**查詢日期**：YYYY-MM-DD

### 直接回答
{2-3 句直接回答，繁體中文}

### 詳細分析
{結構化說明，每個要點附來源引用}

### 支撐證據
- [[sources/xxx]] — 一句話說明支撐點
- [[market/competitors/xxx]] — 一句話說明

### 信心程度
🟢 高信心（多個來源一致）/ 🟡 中信心（部分來源）/ 🔴 低信心（資料不足）

### 知識缺口
目前 wiki 無法完整回答的部分：
- 缺少 X 方面的資料 → 建議：/collect --mode market
- 缺少 Y 的用戶驗證 → 建議：/collect --mode user
```

### 5. 如果指定 --save
儲存回答至：`wiki/syntheses/query-{date}-{slug}.md`
更新 `wiki/index.md` 和 `wiki/log.md`

### 6. 建議問題清單（--list-questions）
依據當前 wiki 狀態，建議下一步最有價值的問題：

**Discovery 階段**：
- 「這個市場最大的未滿足需求是什麼？」
- 「競品們共同忽略了哪個用戶群體？」
- 「市場進入的最佳時機是現在嗎？理由？」

**Analysis 階段**：
- 「我們的差異化優勢應該是什麼？」
- 「最值得攻打的用戶畫像是哪一個？」
- 「競品矩陣中哪個象限是空白的？」

**Definition 階段**：
- 「MVP 應該包含哪 3 個最核心的功能？」
- 「哪個功能刪掉會讓用戶完全不想用？」
- 「定價應該參考哪個競品的策略？」
