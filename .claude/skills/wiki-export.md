# Skill: /wiki-export

將本地 wiki 知識庫合併為單一結構化文件，上傳至 NotebookLM 作為一個「pasted_text」來源，解決 NotebookLM 來源數量上限問題。每次執行會移除前一次的 Wiki Export 並替換為最新版。

## 使用方式

```
/wiki-export --project <name>                    ← 匯出所有 wiki 頁面（預設）
/wiki-export --project <name> --types concepts,syntheses  ← 只匯出指定類型
/wiki-export --project <name> --dry-run          ← 只生成文件，不上傳
```

支援的 `--types`：
- `concepts` — 概念頁面（預設包含）
- `entities` — 實體頁面（預設包含）
- `market` — 市場分析（預設包含）
- `syntheses` — 深度分析（預設包含）
- `sources` — 來源精華（預設包含）
- `business` — 商業文件，如 PRD、SPEC（預設不包含，按需加入）

---

## 問題背景

NotebookLM 每個 Notebook 的來源數量上限約為 50 個。隨著 wiki 頁面累積（agent-harness 已有 31 頁），若每頁作為一個 URL 來源上傳將快速撞上上限。

解決方案：將所有本地 wiki 頁面合併為一個 pasted_text 來源（`notebooklm-py` 支援 `client.sources.add_text()`），等效地將 N 個頁面「壓縮」為 1 個來源，同時保留所有內容供 NotebookLM 索引和對話。

---

## Agent 執行步驟

### Step 1：讀取專案設定

讀取 `projects/{name}/config.json`，確認 `notebook_id` 存在。
若不存在，提示先執行 `/upload --project {name}`。

```
專案：{name}
Notebook ID：{notebook_id}
```

### Step 2：掃描 wiki 頁面

掃描以下目錄，收集屬於本專案的所有 wiki 頁面：

```
wiki/concepts/        → type: concept
wiki/entities/        → type: entity
wiki/market/          → type: competitor / segment / persona
wiki/syntheses/       → type: synthesis
wiki/sources/         → type: source
wiki/business/        → type: prd / spec（需明確指定 --types business 才包含）
```

**過濾規則**：
- 讀取每個 `.md` 檔案的 YAML frontmatter
- 若 `project` 欄位符合 `{name}` 或 frontmatter 不含 project 欄位（通用頁面）→ 納入
- 排除 `wiki/index.md`、`wiki/log.md`、`wiki/dataview-queries.md`（系統維護文件）

顯示掃描結果：
```
掃描完成：
  concepts/   {n} 頁
  entities/   {n} 頁
  market/     {n} 頁
  syntheses/  {n} 頁
  sources/    {n} 頁
  合計：{total} 頁 / 預估 {token_estimate} 個字元
```

### Step 3：生成合併文件

將所有頁面合併為一個結構化 Markdown 文件。

**合併規則**：
1. 移除每頁的 YAML frontmatter（`---...---` 區塊）
2. 將 `[[wiki-style 連結]]` 轉換為純文字（移除雙括號，保留連結文字）
3. 移除 HTML 實體（`&lt;` → `<`，`&amp;` → `&` 等）
4. 每頁之間加入分隔線 `---`

**輸出格式**：

```markdown
# Wiki Knowledge Export — {project}
生成時間：{date}
頁面數量：{n}
---

## 一、核心概念（Concepts）

### {頁面標題}
{頁面內容（已清理格式）}

---

### {頁面標題}
...

---

## 二、實體（Entities）

### {頁面標題}
...

---

## 三、市場分析（Market）

### {頁面標題}
...

---

## 四、綜合分析（Syntheses）

### {頁面標題}
...

---

## 五、來源精華（Sources）

### {頁面標題}
...
```

**儲存路徑**：`projects/{name}/data/wiki-export-{date}.md`

顯示：
```
✓ 合併文件生成
  路徑：projects/{name}/data/wiki-export-{date}.md
  大小：{size} KB / {chars:,} 字元
```

### Step 4：上傳至 NotebookLM

```bash
python scripts/notebooklm_tool.py upload-wiki \
  --project {name} \
  --file projects/{name}/data/wiki-export-{date}.md \
  --title "Wiki Export — {project} ({date})"
```

**注意**：若本次上傳成功，但 NotebookLM 中已有舊版 Wiki Export 來源，請提示用戶手動移除舊版（NotebookLM UI → 刪除舊的「Wiki Export」來源），避免重複知識導致 NotebookLM 混淆。

若指定 `--dry-run`：跳過此步驟，只生成文件。

顯示：
```
✓ Wiki Export 已上傳至 NotebookLM
  來源標題：Wiki Export — {project} ({date})
  NotebookLM 現在包含最新 wiki 知識，可進行深度對話。
```

### Step 5：更新 config.json

```bash
python scripts/update_config.py \
  --project {name} \
  --field last_wiki_export \
  --value {date}
```

### Step 6：回報

```
╔══════════════════════════════════════╗
║  ✓ /wiki-export 完成                  ║
╚══════════════════════════════════════╝

專案：{name}
合併頁面：{total} 頁
  concepts: {n} / entities: {n} / market: {n}
  syntheses: {n} / sources: {n}
文件大小：{size} KB

NotebookLM 來源：
  "Wiki Export — {project} ({date})" 已加入

建議：
  若 NotebookLM 中有舊版 Wiki Export，請手動移除
  /dialogue --project {name}  ← 基於最新 wiki 開始對話
  /research --project {name} --with-wiki-export  ← 研究時自動包含 wiki 上下文
```

---

## 整合點

### 何時執行 /wiki-export

- **定期更新**（推薦：每 5 次 `/to-wiki` 後執行一次）
- **大型 /research 前**：確保 NotebookLM 有最新 wiki 背景知識
- **NotebookLM 來源數接近上限前**：作為整合策略

### 整合至 /research

`/research --project {name} --with-wiki-export` 會在 Step 2（upload）之後，自動追加執行 `/wiki-export`，確保 NotebookLM 同時擁有「最新網頁來源」+「本地 wiki 知識」。

---

## 注意事項

- pasted_text 來源不計入 URL 來源數量上限，但有字元上限（約 500,000 字元 / ~125,000 Token）
- 若 wiki 已超過字元上限，自動分割為「Wiki Export Part 1/2」上傳
- `--types business` 加入 SPEC/PRD 時，文件較大，建議單獨確認大小再上傳
