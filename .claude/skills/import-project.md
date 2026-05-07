# Skill: /import-project

將現有的資料夾、文件、或 Obsidian vault 匯入為 GOD 專案，無需重新收集。

## 使用方式
```
/import-project
/import-project --path /path/to/existing/folder
/import-project --name my-existing-project
```

## 適用情境
- 已有一批收集好的文章或 PDF
- 已有現成的 Obsidian vault 但沒有 GOD 結構
- 從其他工具遷移過來的研究筆記
- 已手動收集競品資訊但尚未整理

## Agent 執行步驟

### 1. 掃描現有資料
詢問使用者現有資料的位置，然後掃描：
- Markdown 檔案（.md）
- PDF 檔案（.pdf）
- 文字檔案（.txt）
- URL 清單（.txt/.json）

列出掃描結果給用戶確認：
```
發現以下資料：
- Markdown 文章：XX 篇
- PDF：XX 份
- URL 清單：XX 個
資料時間範圍：YYYY-MM-DD ~ YYYY-MM-DD
```

### 2. 詢問分類
對每種資料，詢問其類型：
- 行業文章 → `raw/01-articles/`
- 競品資料 → `raw/02-competitors/`
- 市場數據 → `raw/05-market-data/`
- 用戶研究 → `raw/04-user-research/`
- 其他 → 請用戶指定

### 3. 建立專案設定
詢問缺少的 config 欄位（topic、keywords、competitors 等），
然後建立 `projects/{name}/config.json`

### 4. 複製並標準化資料
將現有文件複製到正確的 `raw/` 目錄，
並在每個文件頂部加入標準 frontmatter：
```markdown
---
url: （如有）
date_collected: YYYY-MM-DD
project: {name}
raw_type: article|competitor|user-research|market-data
imported: true
tags: []
---
```

### 5. 建立 wiki 專案首頁
建立 `GOD/wiki/syntheses/overview-{project}.md`：
```markdown
---
type: synthesis
subtype: overview
project: {project}
date: YYYY-MM-DD
imported: true
tags: [overview]
---
# 專案概覽：{topic}

## 主題
{topic}

## 匯入資料摘要
- 行業文章：XX 篇
- 競品資料：XX 份
- 其他：XX 份

## 初始假設
（待補充）

## 待驗證問題
- [ ] （執行 /ingest 後自動產生）
```

### 6. 生成匯入報告
```
✓ 匯入完成：{project}
  - 行業文章：XX 篇 → raw/01-articles/
  - 競品資料：XX 份 → raw/02-competitors/
  - 市場數據：XX 份 → raw/05-market-data/

建議下一步：
  /project-status --project {name}   ← 確認資料完整性
  ! python run.py upload --project {name}   ← 上傳至 NotebookLM
  /dialogue --project {name}         ← 與 NotebookLM 深度對話
  /to-wiki --project {name}          ← 輸出 wiki 頁面
```
