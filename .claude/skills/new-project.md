# Skill: /new-project

建立全新的 GOD 商業知識專案，收集完整商業設定。

## 使用方式
```
/new-project
```

## Agent 執行步驟

### 1. 互動式收集專案資訊
依序詢問使用者：

**基本設定**
- 專案名稱（英文無空格，例：`ai-agent-tools`）
- 主題（一句話，繁體中文，例：「AI Agent 開發框架的市場機會」）
- 核心關鍵字（3-5 個，逗號分隔）

**商業設定**
- 已知競品（公司名稱，逗號分隔，可留空）
- 目標市場類型（B2B / B2C / B2B2C / 企業級 / 開發者工具）
- 目標用戶描述（一句話，例：「中小企業的產品經理」）
- 商業模式假設（SaaS 訂閱 / 一次性授權 / 免費增值 / 平台抽成 / 其他）

**收集範圍**
- 搜尋深度（每次搜尋取幾筆，預設 10）
- 語言偏好（預設 zh-TW,en）

### 2. 建立專案資料夾與 config.json

執行：
```bash
python scripts/new_project.py \
  --name "<name>" \
  --topic "<topic>" \
  --keywords "<kw1,kw2,kw3>" \
  --competitors "<comp1,comp2>" \
  --target-market "<market>" \
  --target-users "<users>" \
  --business-model "<model>"
```

config.json 結構：
```json
{
  "name": "",
  "topic": "",
  "keywords": [],
  "competitors": [],
  "target_market": "",
  "target_users": "",
  "business_model_hypothesis": "",
  "notebook_id": null,
  "vault_path": "<由 new_project.py 自動設定為當前專案根目錄>",
  "search_depth": 10,
  "language": "zh-TW,en",
  "stage": "discovery",
  "topics": [],
  "created": "YYYY-MM-DD",
  "last_collect": null,
  "last_ingest": null
}
```

### 3. 初始化 wiki 結構
在 `wiki/` 建立專案首頁：
`wiki/syntheses/overview-{project}.md`

內容包含：主題、目標、初始假設、待驗證問題清單。

### 4. 回報並指引下一步
```
✓ 專案建立：{name}
✓ Config：projects/{name}/config.json
✓ Wiki 首頁：wiki/syntheses/overview-{name}.md

建議下一步：
  /collect --project {name} --mode industry   ← 行業趨勢
  /collect --project {name} --mode competitor ← 競品研究
```
