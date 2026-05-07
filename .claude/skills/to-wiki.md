# Skill: /to-wiki

將 NotebookLM 對話結論（`raw/03-transcripts/`）轉換為結構化 Obsidian wiki 頁面。

## 使用方式
```
/to-wiki --project <name>                          ← 處理最新的 dialogue 結論
/to-wiki --project <name> --file <filename>        ← 指定特定結論檔案
/to-wiki --project <name> --all                    ← 處理所有未轉換的結論
```

---

## Agent 執行步驟

### 步驟 1：找到來源檔案

若指定 `--file`，直接讀取該檔案。
否則，掃描 `raw/03-transcripts/` 找出最新的 `*-{name}-dialogue.md`：

```
最新來源：raw/03-transcripts/{date}-{name}-dialogue.md
```

若無任何結論檔案，提示：
```
⚠ 找不到 {name} 的對話結論。
  請先執行：/dialogue --project {name}
```

---

### 步驟 2：分析結論內容

讀取結論檔案，識別其中包含的知識類型：

| 知識類型 | 判斷依據 | 輸出目標 |
|---------|---------|---------|
| 抽象概念、方法論、技術模式 | 可定義、有層次結構 | `wiki/concepts/` |
| 具體工具、公司、人物 | 有名稱、可識別實體 | `wiki/entities/` |
| 競品資訊 | 涉及競品分析 | `wiki/market/competitors/` |
| 用戶畫像 | 涉及用戶痛點與行為 | `wiki/market/personas/` |
| 市場數據 | 涉及 TAM/SAM/市場規模 | `wiki/market/segments/` |
| 深度研究報告 | 跨主題綜合分析 | `wiki/syntheses/` |

列出識別結果：
```
識別到的知識類型：
  concepts：{list}
  entities：{list}
  competitors：{list}
  synthesis：是/否
```

---

### 步驟 3：建立 wiki 頁面

#### 3a. Concepts 頁面（`wiki/concepts/{slug}.md`）

每個核心概念建立一頁：

```markdown
---
type: concept
project: {name}
tags: []
related: []
updated: {date}
---
# {概念名稱}

## 定義
{從結論中提取的清晰定義}

## 核心特性
{從結論中提取的要點，以 bullet 列出}

## 商業意涵
{此概念對產品或市場的影響}

## 相關概念
- [[concepts/xxx]] — 關聯說明

## 來源
- [[sources/{slug}]] — 來自 NotebookLM 對話結論
```

#### 3b. Entities 頁面（`wiki/entities/{slug}.md`）

每個工具、公司、人物建立一頁：

```markdown
---
type: entity
category: tool|company|person|project
project: {name}
tags: []
updated: {date}
---
# {實體名稱}

## 概述
{從結論中提取的描述}

## 關鍵特色
{要點列表}

## 市場定位
{公司/工具適用}

## 相關
- [[concepts/xxx]]
```

#### 3c. Synthesis 頁面（`wiki/syntheses/{date}-{slug}.md`）

整個對話的綜合結論頁面（必建）：

```markdown
---
type: synthesis
subtype: dialogue-conclusions
project: {name}
date: {date}
source: raw/03-transcripts/{filename}
rounds: {n}
tags: []
---
# {主題}：對話結論彙整 | {project}

## 執行摘要
{2-3 句核心發現}

## 主要結論
（依重要性排序，附 wiki 連結引用）

### 結論 1：{標題}
{內容}
相關頁面：[[concepts/xxx]]、[[entities/xxx]]

### 結論 2：{標題}
...

## 知識邊界
{NotebookLM 無法完整回答的問題}

## 建議下一步
{還需要收集什麼資料，或可執行哪個後續指令}
```

---

### 步驟 4：建立 Sources 頁面

為本次對話建立來源記錄（`wiki/sources/{date}-{name}-dialogue.md`）：

```markdown
---
type: source
project: {name}
date_collected: {date}
raw_type: transcript
source_file: raw/03-transcripts/{filename}
tags: [dialogue, notebooklm]
---
# NotebookLM 對話：{主題} | {date}

## 摘要
{對話的核心主題與目的}

## 關鍵洞察
{3-5 條最重要的洞察}

## 引入概念
{列出所有建立的 concept 連結}

## 原始檔案
[[raw/03-transcripts/{filename}]]
```

---

### 步驟 5：更新交叉引用

1. **更新 `wiki/index.md`**：加入所有新建頁面的索引條目
2. **更新相關現有頁面**：在相關 concepts/entities 頁面中加入反向連結
3. **Synthesis 頁面**連結至所有相關 concepts + entities

交叉引用規則：
- 每個 source 必須連結至少 1 個 concept + 1 個 entity
- 每個 concept 頁面至少有 3 個相關頁面加入反向連結
- Synthesis 必須引用 wiki sources，不引用 raw 檔

---

### 步驟 6：寫入 Log 並回報

寫入 `wiki/log.md`：
```
## {date} {time} | /to-wiki | {project}
- 輸入：raw/03-transcripts/{filename}
- 輸出：{list of created pages}
- 摘要：建立 {n} 個 wiki 頁面（{x} concepts, {y} entities, {z} syntheses）
```

回報：
```
✓ /to-wiki 完成

來源：{filename}
建立頁面：
  concepts/：{list}
  entities/：{list}
  syntheses/：{synthesis filename}
  sources/：{source filename}

index.md 已更新，交叉引用已建立。

下一步：
  /competitive --project {name}   ← 生成競品對比分析
  /query --project {name} "..."   ← 查詢知識庫
  /mrd --project {name}           ← 生成市場需求文件
```

---

## 注意事項

- 所有頁面內容必須以**繁體中文**撰寫
- 專有名詞、程式碼、URL 保持原文
- 若同名頁面已存在，**合併**新內容而非覆蓋（保留原有內容，追加新洞察）
- 合併時標記更新日期與來源，不刪除既有內容
- 一次對話可能產生多個 concepts 和 entities 頁面，全部建立
