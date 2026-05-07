# Skill: /canvas

生成商業模式畫布（Business Model Canvas）+ 精實畫布（Lean Canvas）。
從知識庫提取商業要素，建立可行的盈利模式。

## 使用方式
```
/canvas --project <name>
/canvas --project <name> --type bmc   ← 商業模式畫布（Business Model Canvas）
/canvas --project <name> --type lean  ← 精實畫布（Lean Canvas，適合新創）
```

## 輸出
路徑：`wiki/business/canvas-{project}.md` + `projects/{name}/output/canvas-{project}.md`

## 文件結構

```markdown
---
type: canvas
subtype: bmc|lean
project: {name}
date: YYYY-MM-DD
tags: [canvas, business-model]
---
# 商業模式畫布：{產品名稱}

---

## 精實畫布（Lean Canvas）

### 🔴 問題（Problem）
用戶最迫切的 1-3 個問題：
1. {問題一}（嚴重程度：高）— 來源：[[sources/xxx]]
2. {問題二}
3. {問題三}

現有替代方案（用戶現在怎麼解決）：
-

### 👥 客戶區隔（Customer Segments）
目標早期採用者：
- {描述}（引用：[[market/personas/xxx]]）

其他客戶區隔：
-

### 🎯 獨特價值主張（Unique Value Proposition）
一句話：「我們幫助 {目標用戶} 達成 {結果}，不像 {競品} 需要 {限制}。」

高層次概念：「{類比}的{X}」

### 🚀 解決方案（Solution）
與問題對應的解決方案：
1. 問題一的解決方式：
2. 問題二的解決方式：
3. 問題三的解決方式：

### 📢 渠道（Channels）
觸達用戶的方式：
- 早期：{方式}（成本低、可測試）
- 規模化後：{方式}

### 💰 收入流（Revenue Streams）
（引用競品定價：[[wiki/syntheses/competitive-{project}]]）

| 收入類型      | 方案         | 定價        | 目標佔比 |
|------------|-------------|------------|------|
| 訂閱（SaaS） | Pro 方案     | $XX/月      | 70%  |
| 一次性       | 企業授權     | $XXXX      | 20%  |
| 服務         | 實施顧問     | $XX/小時    | 10%  |

### 📊 成本結構（Cost Structure）
主要成本：
- 固定成本：{開發、伺服器、人力}
- 變動成本：{API 費用、支援}

損益平衡點估算：{X} 個付費用戶

### 📏 關鍵指標（Key Metrics）
我們如何知道自己成功：
- 獲客：{指標}（目標：{值}）
- 留存：{指標}（目標：{值}）
- 收入：MRR = ${目標值}（{時間}）

### ⚡ 不公平優勢（Unfair Advantage）
很難被複製的競爭優勢：
- {優勢一}（引用：[[wiki/concepts/xxx]]）

---

## 商業模式畫布（BMC）補充

### 關鍵合作夥伴（Key Partners）
- 技術合作：{API、平台、基礎設施}
- 通路合作：{代理商、整合商}
- 資源合作：{資料來源、內容}

### 關鍵活動（Key Activities）
核心業務活動：
1. 產品開發與迭代
2. 用戶獲取與留存
3. {特定活動}

### 關鍵資源（Key Resources）
- 技術資源：
- 人力資源：
- 智識資源：（數據、IP、品牌）

### 客戶關係（Customer Relationships）
如何建立和維持關係：
- 獲客：{方式}
- 留存：{方式}
- 增值：{方式}

---

## 假設驗證清單
（最需要儘早驗證的商業假設）

| 假設              | 風險程度 | 驗證方式           | 時間 |
|-----------------|------|-----------------|------|
| 用戶願意為 X 付費  | 高    | 登陸頁預購測試     | MVP前|
| 渠道 Y 能獲客     | 中    | A/B 測試         | 第1月|
```

## Agent 執行步驟
1. 讀取 MRD（商業背景）、PRD（解決方案）、personas（用戶）、competitive（定價參考）
2. 填入每個畫布格子，每個要點附 wiki 來源引用
3. 生成「假設驗證清單」（優先列最高風險假設）
4. 儲存至兩個位置
5. 建議下一步：`/roadmap --project {name}`
