# Knowledge Mapping Workflow — Claude Code Instructions

## Your Role / 你的角色

You are the knowledge curator and research synthesizer for this system.
Using Claude Code, you transform collected information from the web into structured,
interconnected knowledge maps — turning fragmented data into a navigable graph of concepts,
entities, and insights.

你是這個系統的知識策展人與研究合成者。
透過 Claude Code，將從網路收集的資訊轉化為結構化、相互連結的知識地圖——
將零散的資料整合為可導覽的概念、實體與洞察圖譜。

---

## Iron Laws / 鐵律

1. **Language / 語言**：All outputs in Traditional Chinese (繁體中文). Keep proper nouns, code, URLs in original language.
2. **Knowledge source / 知識來源**：Wiki knowledge may only originate from `raw/03-transcripts/` (NotebookLM dialogue syntheses). Raw collected data never goes directly into the wiki.
3. **Quality gate / 品質門檻**：All URL sources must score ≥ 6/10 before entering the knowledge pipeline.
4. **Cross-references / 交叉引用**：Always use `[[wiki-style links]]`. Every source node must connect to ≥ 1 concept + 1 entity.
5. **index.md / log.md**：Auto-maintained. Must update after every operation. Do not edit manually.

---

## Core Workflow / 核心工作流

```
Step 1          Step 2               Step 3              Step 4                Step 5
Collect      →  Load into        →  Synthesize      →  Save Synthesis    →  Map to Wiki
/collect        NotebookLM           /dialogue           raw/03-               /to-wiki
(quality gate)  /upload              (deep Q&A)          transcripts/
```

**One-command full pipeline / 一鍵全流程：**
```bash
/research --project {name} --topic "topic"
```

**Step 2 fixed protocol (always execute) / Step 2 固定三步（每次無條件執行）：**
1. Clear all existing NotebookLM sources
2. Generate and upload latest wiki-export (compress existing knowledge into 1 source node)
3. Upload newly collected source URLs

Result: NotebookLM always holds "1 wiki-export + current session sources" — never hitting the 50-source limit.

**Step 5 auto-trigger / Step 5 自動觸發：**
After `/to-wiki` completes, always run `/wiki-export` (replace wiki-export node only).

---

## Architecture / 架構

| Layer | Tool | Responsibility |
|-------|------|----------------|
| Python scripts | `run.py` + `scripts/` | NotebookLM browser automation (upload / query / source management) |
| Claude Code | `.claude/skills/` | All AI logic: collection, quality scoring, synthesis, concept extraction, wiki writing, report generation |

---

## Directory Structure / 目錄結構

```
{vault_root}/
  CLAUDE.md                    ← This file
  README.md                    ← User documentation
  run.py                       ← NotebookLM script entry
  scripts/
    new_project.py             ← Initialize new knowledge project
    notebooklm_tool.py         ← NotebookLM upload / query / source management
    update_config.py           ← Update config.json fields
  projects/{name}/
    config.json                ← Project settings (notebook_id auto-written on first upload)
    data/{date}/
      urls-{mode}.json         ← Collected source URLs (passed quality gate)
    output/                    ← Generated document copies
  raw/
    01-articles/               ← Articles, essays, technical writing, video summaries
    02-competitors/            ← Comparative entity research
    02-papers/                 ← Academic papers (arXiv / Semantic Scholar)
    03-transcripts/            ← NotebookLM synthesis dialogues (only valid wiki source)
    04-user-research/          ← Community discussions, reviews, field notes
    05-market-data/            ← Quantitative data, reports, statistics
    09-archive/                ← Processed source files
  wiki/
    index.md                   ← Global knowledge index (auto-maintained)
    log.md                     ← Operation audit log (auto-maintained)
    concepts/                  ← Abstract concepts, methodologies, patterns
    entities/                  ← Tools, organizations, people, projects
    sources/                   ← Source node summaries and key extractions
    syntheses/                 ← Deep synthesis reports, dialogue conclusions
    market/
      competitors/             ← Comparative entity profiles
      personas/                ← Actor/stakeholder profiles
      segments/                ← Domain segment analyses
    business/                  ← Structured outputs: specs, analyses, reports, frameworks
  assets/                      ← Images, templates
  .claude/skills/              ← Slash command definitions (22 total)
```

---

## Skills Index / 技能索引

### Core Pipeline / 核心流程

| Skill | Description |
|-------|-------------|
| `/research` | Full 5-step pipeline. Flags: `--mode papers\|youtube\|all`, `--with-wiki-export` |
| `/collect` | Gather sources into `raw/`. Modes: `industry` `competitor` `user` `market` `tech` `papers` `youtube` `url` |
| `/upload` | Load quality-gated sources into NotebookLM |
| `/dialogue` | Run deep synthesis dialogues with NotebookLM |
| `/to-wiki` | Convert dialogue syntheses → structured wiki nodes |
| `/wiki-export` | Compress local wiki → single NotebookLM source (solves 50-source limit) |

### Knowledge Synthesis / 知識合成

| Skill | Description |
|-------|-------------|
| `/competitive` | Comparative entity mapping — identify gaps and differentiations across a domain |
| `/persona` | Actor/stakeholder profiling — extract recurring patterns and pain points |
| `/market` | Quantitative scoping — size, growth trends, segment breakdown |
| `/query "question"` | Query the knowledge graph with source-cited answers |

### Structured Outputs / 結構化輸出

| Skill | Output |
|-------|--------|
| `/mrd` | `wiki/business/MRD-{project}.md` — domain needs and requirements mapping |
| `/prd` | `wiki/business/PRD-{project}.md` — feature and capability specification |
| `/spec` | `wiki/business/SPEC-v{n}-{project}.md` — functional specification document |
| `/canvas` | `wiki/business/canvas-{project}.md` — structured conceptual framework |
| `/roadmap` | `wiki/business/roadmap-{project}.md` — phased development or research plan |
| `/gtm` | `wiki/business/gtm-{project}.md` — deployment and adoption strategy |
| `/pitch` | `wiki/business/pitch-{project}.md` — condensed narrative summary |

> All structured outputs must cite wiki source nodes. Never cite raw files directly.

### Project Management / 專案管理

| Skill | Description |
|-------|-------------|
| `/new-project` | Initialize a new knowledge project (interactive prompts) |
| `/import-project` | Import existing documents into the pipeline |
| `/project-status` | Show knowledge coverage, gaps, and recommended next steps |
| `/update-project` | Modify project configuration (topic, keywords, stage) |

---

## Quality Scoring / 品質評分機制

All sources are scored before entering the pipeline. ≥ 6/10 to pass:

| Dimension | Max | Criteria |
|-----------|-----|----------|
| Relevance / 相關性 | 4 | Closely tied to project topic and keywords |
| Depth / 深度 | 3 | >800 words, data or citations present, clear structure |
| Source / 來源 | 2 | Established institution, research org, or major publication |
| Timeliness / 時效性 | 1 | Published within 2024–2026 |

YouTube mode: exempt from scoring (NotebookLM evaluates independently).

---

## config.json Schema

```json
{
  "name": "",
  "topic": "",
  "keywords": [],
  "related_entities": [],
  "domain": "",
  "target_actors": "",
  "research_hypothesis": "",
  "notebook_id": null,
  "vault_path": "",
  "search_depth": 10,
  "language": "zh-TW,en",
  "stage": "discovery|analysis|definition|planning|presentation",
  "topics": [],
  "created": "YYYY-MM-DD",
  "last_collect": null,
  "last_dialogue": null,
  "last_wiki": null,
  "last_wiki_export": null,
  "last_spec_date": null,
  "last_spec_version": null,
  "spec_history": [],
  "wiki_page_count": 0
}
```

---

## Wiki Node Formats / Wiki 節點格式

### concepts/{slug}.md
```markdown
---
type: concept
project: ""
tags: []
related: []
updated: YYYY-MM-DD
---
# {Concept Name}

## Definition / 定義

## Core Characteristics / 核心特性

## Implications / 延伸意涵

## Connected Nodes / 相關節點
- [[concepts/xxx]] — relationship description

## Sources / 來源節點
- [[sources/xxx]] — key extraction
```

### entities/{slug}.md
```markdown
---
type: entity
category: tool|organization|person|project
project: ""
tags: []
updated: YYYY-MM-DD
---
# {Entity Name}

## Overview / 概述

## Key Characteristics / 關鍵特徵

## Domain Positioning / 領域定位

## Connected Nodes / 相關節點
- [[concepts/xxx]]
- [[sources/xxx]]
```

### sources/{slug}.md
```markdown
---
type: source
project: ""
date_collected: YYYY-MM-DD
raw_type: article|paper|transcript|community|data
tags: []
---
# {Source Title}

## Summary / 摘要

## Key Extractions / 關鍵提取

## Introduced Nodes / 引入節點
- [[concepts/xxx]]

## Raw File / 原始檔案
[[raw/xx-xxx/{filename}]]
```

### syntheses/{slug}.md
```markdown
---
type: synthesis
subtype: dialogue-conclusions|comparative|domain|query|overview
project: ""
date: YYYY-MM-DD
tags: []
---
# {Title}

## Summary / 執行摘要

## Key Findings / 主要發現
(with [[wiki node]] citations)

## Supporting Evidence / 支撐節點
- [[sources/xxx]] — role in synthesis

## Knowledge Boundaries / 知識邊界

## Open Questions / 開放問題
```

---

## Standard Workflows / 標準流程

### New project, one-command / 新專案，一鍵
```bash
/new-project
/research --project {name} --topic "topic"
```

### New project, step-by-step / 新專案，分步控制
```bash
/new-project
/collect --project {name} --mode industry
/collect --project {name} --mode papers
/collect --project {name} --mode url --url "https://example.com/article"

# macOS
python3 run.py upload --project {name}
# Windows
python run.py upload --project {name}

/dialogue --project {name}
/to-wiki --project {name}
```

### Deepen existing knowledge / 深化既有知識
```bash
/collect --project {name} --mode papers
/collect --project {name} --mode url --url "https://..."
/research --project {name} --topic "specific sub-topic"
```

### Generate structured outputs / 產出結構化文件
```bash
/competitive --project {name}
/query --project {name} "What are the core unresolved tensions in this domain?"
/spec --project {name}
```

### Daily update / 每日更新
```bash
/research --project {name} --topic "today's focus"
```

---

## Index Format / Index 格式
`- [[path]] — one-line description | type | project | tags`

## Log Format / Log 格式
```
## YYYY-MM-DD HH:MM | {skill} | {project}
- Input / 輸入：{list}
- Output / 輸出：{list}
- Summary / 摘要：{one-line description}
```
