# Skill: /setup

GOD 系統首次設定引導。安裝依賴、登入 NotebookLM、建立第一個專案。

## 使用方式
```
/setup              ← 完整首次設定（推薦）
/setup --check      ← 只檢查環境，不執行安裝
/setup --login      ← 只重新登入 NotebookLM
```

---

## Agent 執行步驟

### 步驟 1：環境檢查

```bash
python3 --version
```

確認 Python 3.11+。若版本過低：
```
✗ 需要 Python 3.11+
  請先升級：https://www.python.org/downloads/
```

確認 Claude Code：
```bash
claude --version
```

### 步驟 2：安裝 Python 依賴

```bash
pip install notebooklm-py playwright
playwright install chromium
```

顯示：
```
✓ notebooklm-py 安裝完成
✓ playwright + chromium 安裝完成
```

### 步驟 3：NotebookLM 登入

```
⚠ 接下來會開啟瀏覽器，請用 Google 帳號登入 NotebookLM。
  登入後瀏覽器會自動關閉。
```

提示使用者執行：
```
! notebooklm login
```

登入成功後顯示：
```
✓ NotebookLM 登入完成
```

### 步驟 4：確認 Obsidian

提示：
```
建議用 Obsidian 開啟此資料夾作為 Vault：
  /path/to/GOD（當前目錄）

Obsidian 下載：https://obsidian.md
推薦安裝插件：Dataview、Templater、Graph Analysis
```

### 步驟 5：建立第一個專案

```
✓ GOD 環境設定完成！

現在開始你的第一個研究：

  1. 建立專案：
     /new-project

  2. 或一鍵執行完整研究流程：
     /research --project <name> --topic "你的研究主題"

完整工作流說明請見：README.md
```

---

## --check 模式

只顯示環境狀態，不執行安裝：

```
=== GOD 環境檢查 ===

Python：{version} {✓/✗}
notebooklm-py：{installed/未安裝} {✓/✗}
playwright：{installed/未安裝} {✓/✗}
NotebookLM 登入：{已登入/未登入} {✓/✗}

{若有問題：建議執行 /setup 修復}
```
