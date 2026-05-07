# Skill: /prd

生成產品需求書（Product Requirements Document）。
從市場知識轉化為具體的功能規格，連接商業目標與技術實作。

## 使用方式
```
/prd --project <name>
/prd --project <name> --update            ← 更新現有 PRD
/prd --project <name> --section features  ← 只生成特定章節
```

## 前置條件
建議先完成：`/mrd`（市場需求書作為基礎）

## 輸出
路徑：`wiki/business/PRD-{project}.md` + `projects/{name}/output/PRD-{project}.md`

## 文件結構

```markdown
---
type: prd
project: {name}
version: 1.0
date: YYYY-MM-DD
status: draft
mrd_ref: "[[wiki/business/MRD-{project}]]"
tags: [prd, product]
---
# 產品需求書（PRD）：{產品名稱}

## 文件資訊
- 版本：1.0
- 建立日期：YYYY-MM-DD
- 最後更新：YYYY-MM-DD
- 依據 MRD：[[wiki/business/MRD-{project}]]

---

## 1. 產品願景
### 1.1 一句話定義
「{產品名} 是一個 {產品類型}，幫助 {目標用戶} 解決 {問題}，讓他們能夠 {期望結果}。」

### 1.2 產品目標
（連結 MRD 成功指標）

### 1.3 非目標（Not Goals）
明確不做的事，避免範疇蔓延。

## 2. 用戶故事

### 主要使用者：{畫像名稱}
（引用：[[market/personas/xxx]]）

**核心使用者故事（User Stories）**：

身為 {角色}，
我想要 {功能/動作}，
以便 {達成的目標/解決的問題}。

驗收標準：
- 當 ... 時，系統應該 ...
- 當 ... 時，用戶能夠 ...

（重複 3-5 個最核心的故事）

## 3. 功能規格

### 3.1 功能優先級框架（MoSCoW）

#### Must Have（MVP 必備）
這些功能缺失，產品無法使用或無法解決核心痛點。

**功能 M1：{功能名稱}**
- 描述：
- 知識依據：[[sources/xxx]]（用戶痛點）
- 用戶故事：連結至 2.x
- 驗收標準：
  - [ ] 條件一
  - [ ] 條件二
- 技術考量：

**功能 M2：...**

#### Should Have（重要但可延後）

**功能 S1：{功能名稱}**
...

#### Could Have（加分項）

**功能 C1：{功能名稱}**
...

#### Won't Have（明確排除）
- {功能} — 排除理由：

### 3.2 功能關係圖
（文字描述各功能的依賴關係）

## 4. 使用流程（User Flows）

### 核心流程 1：{流程名稱}
```
步驟 1 → 步驟 2 → 步驟 3
              ↓
          分支情況 → 處理方式
```
**邊界情況處理**：

## 5. 非功能性需求

| 需求類型   | 規格           | 優先級 |
|----------|---------------|------|
| 效能      | 回應時間 < Xs  | 高   |
| 安全性    |               | 高   |
| 可擴展性  |               | 中   |
| 可用性    |               | 高   |

## 6. 整合需求

| 整合目標  | 用途          | 必要性 |
|---------|-------------|------|
|         |             |      |

## 7. 定價與方案設計
（依據競品定價分析：[[wiki/syntheses/competitive-{project}]]）

| 方案     | 月費   | 包含功能      | 目標畫像   |
|--------|------|------------|---------|
| Free   |      |            |         |
| Pro    |      |            |         |
| 企業    | 詢價  |            |         |

## 8. 成功指標與追蹤

| 功能          | KPI          | 目標值 | 衡量方式 |
|-------------|-------------|------|-------|
| 功能 M1      |             |      |       |

## 9. 開放問題
（需要設計決策或用戶驗證的待決問題）

| 問題         | 影響範圍 | 決策期限 | 負責人 |
|------------|--------|--------|------|
|            |        |        |      |

## 10. 知識來源
（所有引用的 wiki 頁面與外部來源）
```

## Agent 執行步驟

1. 讀取 MRD（`wiki/business/MRD-{project}.md`）作為基礎
2. 讀取 personas（`wiki/market/personas/`）取得用戶故事素材
3. 讀取 competitive（`wiki/syntheses/competitive-{project}.md`）取得功能參考
4. 讀取 sources 中的用戶痛點（為每個功能找到支撐痛點）
5. 用 RICE 或 MoSCoW 框架排序功能
6. 每個功能必須連結至少一個用戶痛點來源
7. 儲存至兩個位置
8. 更新 wiki/index.md 和 wiki/log.md
9. 建議下一步：`/roadmap --project {name}`
