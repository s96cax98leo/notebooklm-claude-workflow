# Skill: /update-project

修改現有專案的設定。建立後隨時可用。

## 使用方式
```
/update-project --project <name>
/update-project --project <name> --add-competitor "NewCo"
/update-project --project <name> --add-keyword "new-term"
/update-project --project <name> --stage analysis
/update-project --project <name> --topic "修改後的主題"
```

## 可修改的欄位

| 欄位 | 說明 | 範例 |
|------|------|------|
| `topic` | 修改主要主題 | 「AI Agent 工具的 B2B 市場機會」 |
| `keywords` | 新增關鍵字 | `--add-keyword "crewai"` |
| `competitors` | 新增競品 | `--add-competitor "LangChain Inc"` |
| `target_market` | 修改目標市場 | `B2B` → `B2B2C` |
| `target_users` | 修改目標用戶 | 更具體的用戶描述 |
| `business_model_hypothesis` | 更新商業模式假設 | 驗證後更新 |
| `stage` | 推進研究階段 | `discovery` → `analysis` → `definition` → `planning` → `presentation` |
| `search_depth` | 修改搜尋深度 | 5 ~ 20 |

## Agent 執行步驟

### 1. 顯示現有設定
```bash
python run.py status --project {name}
```

### 2. 互動式選擇（無參數時）
詢問使用者要修改哪個欄位，顯示目前值，確認新值。

### 3. 執行更新

**新增到清單（competitors / keywords）**：
```bash
python scripts/update_config.py \
  --project {name} --field competitors --append "NewCo"
```

**更新單一欄位**：
```bash
python scripts/update_config.py \
  --project {name} --field stage --value analysis
```

### 4. 若更新了 competitors
提示：
```
✓ 新增競品：{CompanyName}
建議執行：/collect --project {name} --mode competitor
以收集此競品的詳細資料
```

### 5. 若更新了 stage
顯示對應階段的建議下一步：
- `analysis`：`/competitive` + `/persona` + `/market`
- `definition`：`/mrd` + `/prd` + `/canvas`
- `planning`：`/roadmap` + `/gtm`
- `presentation`：`/pitch` + `/spec`

### 6. 回報
```
✓ 更新完成：{project}
  修改欄位：{field} = {new_value}
  Config：projects/{name}/config.json
```
