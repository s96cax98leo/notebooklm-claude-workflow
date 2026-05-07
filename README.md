# notebooklm-claude-workflow

**English** | [繁體中文](#繁體中文)

A knowledge workflow system powered by Claude Code + NotebookLM. Transform daily web research into structured Obsidian knowledge maps and actionable business documents through 22 slash commands.

```
WebSearch → Quality Gate → NotebookLM → Deep Dialogue → Obsidian Wiki → Business Docs
```

---

## Table of Contents

- [How It Works](#how-it-works)
- [Requirements](#requirements)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Commands Reference](#commands-reference)
- [Configuration](#configuration)
- [FAQ](#faq)

---

## How It Works

```
┌─────────────┐    ┌──────────────┐    ┌─────────────────┐
│  WebSearch  │───▶│  NotebookLM  │───▶│  Obsidian Wiki  │
│  /collect   │    │  /dialogue   │    │  /to-wiki       │
│ quality ≥6  │    │  deep Q&A    │    │  structured     │
└─────────────┘    └──────────────┘    └─────────────────┘
                                                │
                                                ▼
                                     ┌─────────────────────┐
                                     │  Business Documents  │
                                     │  MRD / PRD / SPEC   │
                                     └─────────────────────┘
```

**Key design principles:**
- **Quality gate**: URLs scored ≥ 6/10 before entering NotebookLM (relevance + depth + source + timeliness)
- **Source hygiene**: NotebookLM always has exactly "1 wiki-export + current session URLs" — never hits the 50-source limit
- **Wiki as single truth**: All knowledge flows through `raw/03-transcripts/` (NotebookLM conclusions). Raw search data never goes directly to wiki.

---

## Requirements

### macOS

| Requirement | Version | Notes |
|-------------|---------|-------|
| [Claude Code](https://claude.ai/code) | Latest | CLI or Desktop App |
| Python | 3.11+ | `python3 --version` |
| Google Account | — | For NotebookLM |
| [Obsidian](https://obsidian.md) | Latest | Optional, for wiki browsing |

### Windows

| Requirement | Version | Notes |
|-------------|---------|-------|
| [Claude Code](https://claude.ai/code) | Latest | CLI or Desktop App |
| Python | 3.11+ | [python.org](https://www.python.org/downloads/). Add to PATH during install |
| Google Account | — | For NotebookLM |
| [Obsidian](https://obsidian.md) | Latest | Optional |
| PowerShell | 5.1+ or 7+ | Pre-installed on Windows 10/11 |

> **Windows users**: Use `python` instead of `python3`, and `pip` instead of `pip3` throughout this guide.

---

## Installation

### macOS

```bash
# 1. Clone this repo
git clone https://github.com/YOUR_USERNAME/notebooklm-claude-workflow.git
cd notebooklm-claude-workflow

# 2. Install Python dependencies
pip3 install -r requirements.txt

# 3. Install Playwright browser (for NotebookLM automation)
playwright install chromium

# 4. Log in to NotebookLM (opens browser, sign in with Google)
notebooklm login
```

### Windows (PowerShell)

```powershell
# 1. Clone this repo
git clone https://github.com/YOUR_USERNAME/notebooklm-claude-workflow.git
cd notebooklm-claude-workflow

# 2. Install Python dependencies
pip install -r requirements.txt

# 3. Install Playwright browser
playwright install chromium

# 4. Log in to NotebookLM (opens browser, sign in with Google)
notebooklm login
```

> If `playwright` is not found, try: `python -m playwright install chromium`

---

## Quick Start

### 1. Create a new project

```bash
# In Claude Code
/new-project
```

Follow the prompts to enter: project name, research topic, keywords, competitors, target market.

### 2. Run the full workflow (one command)

```bash
/research --project {your-project-name} --topic "your research topic"
```

This executes all 5 steps automatically:
1. WebSearch + quality scoring
2. Upload to NotebookLM (clear → wiki-export → new URLs)
3. Deep dialogue with NotebookLM
4. Save conclusions to `raw/03-transcripts/`
5. Generate structured wiki pages

### 3. Generate business documents

```bash
/spec --project {name}    # Functional Specification
/prd  --project {name}    # Product Requirements Document
/mrd  --project {name}    # Market Requirements Document
```

### 4. Upload new URLs manually

```bash
# macOS
python3 run.py upload --project {name}

# Windows
python run.py upload --project {name}
```

---

## Commands Reference

### Core Workflow

| Command | Description |
|---------|-------------|
| `/research` | Full 5-step pipeline. Flags: `--mode papers\|youtube\|all`, `--with-wiki-export` |
| `/collect` | Collect data to `raw/`. Modes: `industry` `competitor` `user` `market` `tech` `papers` `youtube` `url` |
| `/upload` | Upload quality-gated URLs to NotebookLM |
| `/dialogue` | Interactive deep dialogue with NotebookLM |
| `/to-wiki` | Convert dialogue conclusions → structured wiki pages |
| `/wiki-export` | Merge wiki → single NotebookLM source (solves 50-source limit) |

### Analysis

| Command | Description |
|---------|-------------|
| `/competitive` | Competitor matrix, market gaps, differentiation opportunities |
| `/persona` | User personas, pain points |
| `/market` | TAM/SAM/SOM + SWOT |
| `/query "question"` | Query wiki knowledge base with source citations |

### Business Documents

| Command | Output File |
|---------|-------------|
| `/mrd` | `wiki/business/MRD-{project}.md` |
| `/prd` | `wiki/business/PRD-{project}.md` |
| `/spec` | `wiki/business/SPEC-v{n}-{project}.md` |
| `/canvas` | `wiki/business/canvas-{project}.md` |
| `/roadmap` | `wiki/business/roadmap-{project}.md` |
| `/gtm` | `wiki/business/gtm-{project}.md` |
| `/pitch` | `wiki/business/pitch-{project}.md` |

### Project Management

| Command | Description |
|---------|-------------|
| `/new-project` | Create project (interactive prompts) |
| `/import-project` | Import existing documents into a project |
| `/project-status` | Show progress, knowledge gaps, recommended next steps |
| `/update-project` | Modify project settings |

---

## Configuration

Each project has a `projects/{name}/config.json`. Copy from `projects/_template/config.json`:

```json
{
  "name": "my-project",
  "topic": "Your research topic",
  "keywords": ["keyword1", "keyword2"],
  "competitors": ["CompetitorA", "CompetitorB"],
  "target_market": "Your target market",
  "target_users": "Your target users",
  "business_model_hypothesis": "SaaS / Marketplace / etc.",
  "notebook_id": null,
  "vault_path": "/path/to/this/folder",
  "search_depth": 10,
  "language": "zh-TW,en",
  "stage": "discovery"
}
```

**Key fields:**
- `notebook_id`: Auto-filled on first `python3 run.py upload`. Do not set manually.
- `vault_path`: Absolute path to this repo folder. macOS: `/Users/you/...`, Windows: `C:\Users\you\...`
- `stage`: `discovery` → `analysis` → `definition` → `planning` → `presentation`

**Update config via CLI:**
```bash
# macOS
python3 scripts/update_config.py --project {name} --field stage --value analysis

# Windows
python scripts/update_config.py --project {name} --field stage --value analysis
```

---

## Python Scripts Reference

```bash
# macOS (python3) / Windows (python)

# Create new project
python3 scripts/new_project.py --name <name> --topic "<topic>" --keywords "kw1,kw2"

# Upload to NotebookLM (first run creates notebook automatically)
python3 run.py upload --project <name>
python3 run.py upload --project <name> --date <YYYY-MM-DD>

# Query NotebookLM directly
python3 scripts/notebooklm_tool.py query \
  --project <name> --question "<question>" --output raw/03-transcripts/<date>-query.md

# Wiki export → NotebookLM
python3 scripts/notebooklm_tool.py upload-wiki \
  --project <name> --file projects/<name>/data/wiki-export-<date>.md

# Manage NotebookLM sources
python3 scripts/notebooklm_tool.py list-sources --project <name>
python3 scripts/notebooklm_tool.py clean-sources --project <name> --dry-run

# Show project config
python3 scripts/update_config.py --project <name> --show
```

---

## FAQ

**Q: NotebookLM login fails / browser doesn't open**

macOS:
```bash
playwright install chromium
notebooklm login
```

Windows:
```powershell
python -m playwright install chromium
notebooklm login
```

---

**Q: `notebook_id` is null after first upload**

The first `upload` creates the NotebookLM notebook and writes the ID back to `config.json` automatically. If it's still null, check:
1. You're logged in: `notebooklm login`
2. Your Google account has access to [notebooklm.google.com](https://notebooklm.google.com)

---

**Q: Windows path issues in config.json**

Use forward slashes or escaped backslashes:
```json
"vault_path": "C:/Users/yourname/notebooklm-claude-workflow"
```

---

**Q: Can I use this without Obsidian?**

Yes. Obsidian is only used to browse the `wiki/` folder as a visual knowledge map. The workflow works entirely in Claude Code + terminal.

---

**Q: How do I add a URL I found manually?**

```bash
/collect --project {name} --mode url --url "https://example.com/article"
```
The URL is quality-scored automatically. If ≥ 6/10, it enters the queue for the next upload.

---

**Q: What's the difference between `/research` and running steps manually?**

`/research` runs all 5 steps in sequence with default settings. Manual steps give you control over each stage — e.g., running multiple `/collect` passes before a single `/dialogue`.

---

## License

MIT

---

---

# 繁體中文

由 Claude Code + NotebookLM 驅動的知識工作流系統。透過 22 個 slash commands，將每日網路研究轉化為結構化的 Obsidian 知識地圖與可執行的商業文件。

```
WebSearch → 品質評分 → NotebookLM → 深度對話 → Obsidian Wiki → 商業文件
```

---

## 目錄

- [系統原理](#系統原理)
- [系統需求](#系統需求)
- [安裝](#安裝)
- [快速開始](#快速開始)
- [指令總覽](#指令總覽)
- [設定說明](#設定說明)
- [常見問題](#常見問題)

---

## 系統原理

**三大設計原則：**
- **品質門檻**：URL 評分 ≥ 6/10 才進入 NotebookLM（相關性 + 深度 + 來源 + 時效性）
- **來源管理**：NotebookLM 永遠維持「1 wiki-export + 本次 URLs」，永不觸及 50 個上限
- **Wiki 為單一真相**：所有知識必須流經 `raw/03-transcripts/`（NotebookLM 對話結論），原始搜尋資料禁止直接寫入 wiki

---

## 系統需求

### macOS

| 需求 | 版本 | 說明 |
|------|------|------|
| [Claude Code](https://claude.ai/code) | 最新版 | CLI 或桌面 App |
| Python | 3.11+ | `python3 --version` 確認 |
| Google 帳號 | — | 用於 NotebookLM |
| [Obsidian](https://obsidian.md) | 最新版 | 選配，用於瀏覽 wiki |

### Windows

| 需求 | 版本 | 說明 |
|------|------|------|
| [Claude Code](https://claude.ai/code) | 最新版 | CLI 或桌面 App |
| Python | 3.11+ | [python.org](https://www.python.org/downloads/)，安裝時勾選「Add to PATH」 |
| Google 帳號 | — | 用於 NotebookLM |
| [Obsidian](https://obsidian.md) | 最新版 | 選配 |
| PowerShell | 5.1+ 或 7+ | Windows 10/11 已內建 |

> **Windows 用戶**：本文件所有 `python3` 請改為 `python`，`pip3` 請改為 `pip`。

---

## 安裝

### macOS

```bash
# 1. Clone 本 repo
git clone https://github.com/YOUR_USERNAME/notebooklm-claude-workflow.git
cd notebooklm-claude-workflow

# 2. 安裝 Python 套件
pip3 install -r requirements.txt

# 3. 安裝 Playwright 瀏覽器
playwright install chromium

# 4. 登入 NotebookLM（開啟瀏覽器，用 Google 帳號登入）
notebooklm login
```

### Windows（PowerShell）

```powershell
# 1. Clone 本 repo
git clone https://github.com/YOUR_USERNAME/notebooklm-claude-workflow.git
cd notebooklm-claude-workflow

# 2. 安裝 Python 套件
pip install -r requirements.txt

# 3. 安裝 Playwright 瀏覽器
playwright install chromium

# 4. 登入 NotebookLM
notebooklm login
```

> 若 `playwright` 找不到，改用：`python -m playwright install chromium`

---

## 快速開始

### 1. 建立新專案

```bash
# 在 Claude Code 中輸入
/new-project
```

### 2. 一鍵執行完整工作流

```bash
/research --project {專案名稱} --topic "研究主題"
```

自動依序執行全部 5 步驟：
1. WebSearch + 品質評分
2. 上傳至 NotebookLM（清空 → wiki-export → 新 URLs）
3. 與 NotebookLM 深度對話
4. 將結論存至 `raw/03-transcripts/`
5. 生成結構化 wiki 頁面

### 3. 產出商業文件

```bash
/spec --project {name}    # 功能規格書
/prd  --project {name}    # 產品需求文件
/mrd  --project {name}    # 市場需求文件
```

---

## 指令總覽

### 核心流程

| 指令 | 說明 |
|------|------|
| `/research` | 一鍵五步驟。支援 `--mode papers\|youtube\|all`、`--with-wiki-export` |
| `/collect` | 多模式收集資料。模式：`industry` `competitor` `user` `market` `tech` `papers` `youtube` `url` |
| `/upload` | 上傳通過品質評分的 URLs 至 NotebookLM |
| `/dialogue` | 與 NotebookLM 深度互動對話 |
| `/to-wiki` | 將對話結論轉換為結構化 wiki 頁面 |
| `/wiki-export` | 將本地 wiki 合併為單一來源上傳 NotebookLM |

### 分析

| 指令 | 說明 |
|------|------|
| `/competitive` | 競品矩陣分析、市場缺口、差異化機會 |
| `/persona` | 用戶畫像、共同痛點 |
| `/market` | TAM/SAM/SOM + SWOT 分析 |
| `/query "問題"` | 對 wiki 知識庫提問，回答附來源引用 |

### 商業文件

| 指令 | 輸出檔案 |
|------|---------|
| `/mrd` | `wiki/business/MRD-{project}.md` |
| `/prd` | `wiki/business/PRD-{project}.md` |
| `/spec` | `wiki/business/SPEC-v{n}-{project}.md` |
| `/canvas` | `wiki/business/canvas-{project}.md` |
| `/roadmap` | `wiki/business/roadmap-{project}.md` |
| `/gtm` | `wiki/business/gtm-{project}.md` |
| `/pitch` | `wiki/business/pitch-{project}.md` |

### 專案管理

| 指令 | 說明 |
|------|------|
| `/new-project` | 建立新專案（互動式提示） |
| `/import-project` | 將現有文件匯入為專案 |
| `/project-status` | 顯示進度、知識缺口、建議下一步 |
| `/update-project` | 修改專案設定 |

---

## 設定說明

每個專案有獨立的 `projects/{name}/config.json`。從 `projects/_template/config.json` 複製：

**重要欄位：**
- `notebook_id`：首次執行 `upload` 後自動寫入，勿手動填寫
- `vault_path`：本 repo 資料夾的絕對路徑。macOS：`/Users/你的名字/...`，Windows：`C:\Users\你的名字\...`
- `stage`：`discovery` → `analysis` → `definition` → `planning` → `presentation`

**透過 CLI 更新設定：**

```bash
# macOS
python3 scripts/update_config.py --project {name} --field stage --value analysis

# Windows
python scripts/update_config.py --project {name} --field stage --value analysis
```

---

## 品質評分機制

所有 URL 在進入 NotebookLM 前自動評分，≥ 6/10 才通過：

| 維度 | 滿分 | 標準 |
|------|------|------|
| 相關性 | 4 | 緊扣 topic 與 keywords |
| 深度 | 3 | 字數 >800、有數據/引用、有清晰結構 |
| 來源 | 2 | 知名機構 / 研究機構 / 主要媒體 |
| 時效性 | 1 | 2024–2026 年內 |

---

## 常見問題

**Q：NotebookLM 登入失敗 / 瀏覽器沒有開啟**

macOS：
```bash
playwright install chromium
notebooklm login
```

Windows：
```powershell
python -m playwright install chromium
notebooklm login
```

---

**Q：第一次 upload 後 `notebook_id` 仍是 null**

1. 確認已登入：`notebooklm login`
2. 確認 Google 帳號有 [notebooklm.google.com](https://notebooklm.google.com) 存取權

---

**Q：Windows 的 `vault_path` 路徑怎麼填？**

建議使用正斜線：
```json
"vault_path": "C:/Users/yourname/notebooklm-claude-workflow"
```

---

**Q：不使用 Obsidian 可以嗎？**

可以。Obsidian 只用於視覺化瀏覽 `wiki/` 資料夾。整個工作流在 Claude Code + 終端機中完整運作。

---

**Q：如何手動新增一個找到的 URL？**

```bash
/collect --project {name} --mode url --url "https://example.com/article"
```

會自動品質評分，≥ 6/10 進入待上傳佇列。

---

## 授權

MIT
