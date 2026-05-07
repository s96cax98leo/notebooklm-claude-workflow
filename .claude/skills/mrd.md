# Skill: /mrd

生成市場需求書（Market Requirements Document）。
定義市場機會、目標用戶、競爭格局，為 PRD 提供商業依據。

## 使用方式
```
/mrd --project <name>
/mrd --project <name> --update   ← 更新現有 MRD
```

## 前置條件
建議先完成：`/competitive`、`/persona`、`/market`

## 輸出
路徑：`wiki/business/MRD-{project}.md` + `projects/{name}/output/MRD-{project}.md`

## 文件結構

```markdown
---
type: mrd
project: {name}
version: 1.0
date: YYYY-MM-DD
status: draft
tags: [mrd, business]
---
# 市場需求書（MRD）：{主題}

## 文件資訊
- 版本：1.0
- 建立日期：YYYY-MM-DD
- 最後更新：YYYY-MM-DD
- 知識來源：[[wiki/syntheses/market-opportunity-{project}]]、[[wiki/syntheses/competitive-{project}]]

---

## 1. 執行摘要
（3-5 句，涵蓋：市場機會、目標用戶、差異化方向、市場規模）

## 2. 市場機會

### 2.1 問題陳述
我們正在解決什麼問題？為誰解決？
（引用：[[sources/xxx]]、[[market/personas/xxx]]）

### 2.2 市場規模
- TAM：USD XX 億（來源：[[sources/xxx]]，YYYY年）
- SAM：USD XX 億
- SOM（3年目標）：USD XX 億

### 2.3 市場趨勢
{3-5 個推動此市場成長的趨勢}
（引用：[[wiki/syntheses/market-opportunity-{project}]]）

### 2.4 進入時機
{為什麼現在是進入的好時機}

## 3. 目標客群

### 3.1 主要畫像
（引用：[[market/personas/xxx]]）

| 維度         | 描述                |
|------------|---------------------|
| 角色         |                    |
| 產業         |                    |
| 公司規模      |                    |
| 核心痛點      |                    |
| 付費意願      |                    |

### 3.2 次要畫像
（如有）

### 3.3 目標市場區隔
（引用：[[market/segments/xxx]]）

## 4. 競爭格局

### 4.1 競品概覽
（引用：[[wiki/syntheses/competitive-{project}]]）

| 競品    | 定位      | 主要弱點    | 我們的機會  |
|--------|----------|------------|-----------|
|        |          |            |           |

### 4.2 市場缺口
{從競品分析識別的 3 個最大缺口}

### 4.3 差異化策略
{我們如何在競爭中勝出}

## 5. 市場需求優先級

### 5.1 必須滿足（Must Have）
（影響用戶購買決策的核心需求）

### 5.2 重要（Should Have）
（影響用戶滿意度的需求）

### 5.3 加分（Nice to Have）
（提升競爭力但非必要的需求）

## 6. 成功指標

| 指標          | 6個月目標 | 12個月目標 | 衡量方式 |
|-------------|---------|---------|--------|
| 用戶數        |         |         |        |
| 收入（MRR）   |         |         |        |
| 市場滲透率     |         |         |        |

## 7. 風險與緩解

| 風險       | 可能性 | 影響 | 緩解策略 |
|-----------|------|------|--------|
|           |      |      |        |

## 8. 開放問題
（需要進一步驗證的假設或資料缺口）

## 9. 知識來源
（所有引用的 wiki 頁面）
```

## Agent 執行步驟

1. 讀取所有必要的 wiki 知識（competitive、personas、market 分析）
2. 如果缺少任何關鍵部分，標記為「[資料不足 — 建議執行 /xxx]」
3. 依結構生成完整 MRD
4. 所有主張必須引用 wiki 來源
5. 儲存至兩個位置
6. 更新 wiki/index.md 和 wiki/log.md
7. 回報並建議下一步：`/prd --project {name}`
