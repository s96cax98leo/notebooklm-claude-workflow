# Skill: /upload

將收集的 URLs 上傳到 NotebookLM notebook。

**設計原則**：每次上傳前先清空 NotebookLM 全部來源，再依序：wiki-export → 新 URLs。
永遠維持「1 個 wiki-export + 本次 URLs」的乾淨狀態，不積累舊來源，不觸發 50 個上限。

## 使用方式
```
/upload --project <project_name>
/upload --project <project_name> --date 2026-04-29
```

## Agent 執行步驟

### Step 1：確認收集資料存在

自動搜尋：`projects/<project_name>/data/<date>/urls-*.json`（所有模式）
如果找不到任何檔案，提示先執行 `/collect`

### Step 2：清空 NotebookLM 全部現有來源

```python
python3 -c "
import asyncio, json
from pathlib import Path
from notebooklm import NotebookLMClient

async def delete_all():
    config = json.loads(Path('projects/<project_name>/config.json').read_text())
    notebook_id = config['notebook_id']
    if not notebook_id:
        print('首次執行，略過清空步驟')
        return
    async with await NotebookLMClient.from_storage() as client:
        sources = await client.sources.list(notebook_id)
        for s in sources:
            await client.sources.delete(notebook_id, s.id)
        print(f'🗑 已刪除 {len(sources)} 個舊來源')

asyncio.run(delete_all())
"
```

顯示：
```
🗑 清空 NotebookLM：刪除 {n} 個舊來源（0 個表示首次執行）
```

### Step 3：生成並上傳最新 wiki-export

掃描 `wiki/` 下所有頁面，合併為單一 Markdown，上傳至 NotebookLM。

```python
# 生成合併文件（strip frontmatter, clean wiki links）
python3 -c "
import os, re, glob

wiki_dir = 'wiki'
output_path = 'projects/<project_name>/data/<date>/wiki-export-<date>.md'
categories = [
    ('概念（Concepts）', 'concepts'),
    ('實體（Entities）', 'entities'),
    ('市場（Market）', 'market'),
    ('綜合分析（Syntheses）', 'syntheses'),
    ('來源（Sources）', 'sources'),
    ('商業文件（Business）', 'business'),
]

def strip_frontmatter(content):
    if content.startswith('---'):
        end = content.find('---', 3)
        if end != -1:
            return content[end+3:].lstrip('\n')
    return content

def clean_wiki_links(content):
    content = re.sub(r'\[\[([^\]]+)\]\]', lambda m: m.group(1).split('/')[-1], content)
    for old, new in [('&lt;','<'),('&gt;','>'),('&amp;','&')]:
        content = content.replace(old, new)
    return content

sections = []
total_pages = 0
for cat_title, cat_dir in categories:
    cat_path = os.path.join(wiki_dir, cat_dir)
    if not os.path.exists(cat_path):
        continue
    files = sorted(glob.glob(os.path.join(cat_path, '**/*.md'), recursive=True))
    if not files:
        continue
    parts = [f'# {cat_title}\n']
    for f in files:
        content = strip_frontmatter(open(f).read())
        content = clean_wiki_links(content).strip()
        if content:
            parts.append(content)
            parts.append('\n---\n')
            total_pages += 1
    sections.append('\n'.join(parts))

full = '\n\n'.join(sections)
open(output_path, 'w').write(full)
size_kb = os.path.getsize(output_path) / 1024
print(f'✓ wiki-export：{total_pages} 頁，{size_kb:.1f} KB，{len(full):,} 字元')
"
```

```bash
python scripts/notebooklm_tool.py upload-wiki \
  --project <project_name> \
  --file projects/<project_name>/data/<date>/wiki-export-<date>.md \
  --title "Wiki Export — <project_name> (<date>)"
```

顯示：
```
📚 wiki-export 上傳完成：{p} 頁 / {size} KB（source_id: {id}）
```

### Step 4：上傳本次收集的新 URLs

```bash
python run.py upload --project <project_name> --date <date>
```

腳本會自動找到當日所有 `urls-{mode}.json` 並合併上傳（去重）。

### Step 5：確認 notebook_id 已寫入 config

讀取 `projects/<project_name>/config.json` 確認 `notebook_id` 已更新。

### Step 6：更新 config.json

```bash
python scripts/update_config.py --project <project_name> --field last_wiki_export --value <date>
```

### Step 7：回報結果

```
✓ /upload 完成
  NotebookLM 來源：
    📚 Wiki Export — <project_name> (<date>)  [1 個]
    🔗 新 URLs：{n} 個
    合計：{total} 個（上限 50，目前 {pct}%）
  notebook_id：{id}
  下一步：/dialogue --project <project_name>
```
