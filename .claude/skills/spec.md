# Skill: /spec

從 wiki 所有累積知識產出完整功能規格書（Functional Specification Document, FSD）。
比 PRD 更深一層，定義每個功能的 UI 流程、業務邏輯、邊界條件、驗收標準、資料模型。

## 使用方式
```
/spec --project <name>
/spec --project <name> --update          ← 更新現有規格書（保留版本歷史）
/spec --project <name> --module F001     ← 只重新生成特定功能模組
/spec --project <name> --depth full      ← 完整版（預設）
/spec --project <name> --depth outline   ← 只生成大綱，逐一確認後補全
```

## 與 PRD 的差異
| 文件 | 回答的問題 | 對象 |
|------|-----------|------|
| MRD  | 市場要什麼？ | 商業決策者 |
| PRD  | 做什麼功能、優先級？ | PM、投資人 |
| **SPEC** | **每個功能怎麼運作？** | **開發、設計、QA** |

## 前置條件
建議先完成：`/prd`（功能清單）、`/persona`（用戶行為）

## 輸出
- `wiki/business/SPEC-v{版本}-{project}.md`（帶版本號）
- `wiki/business/SPEC-latest-{project}.md`（永遠指向最新版）
- `projects/{name}/output/SPEC-v{版本}-{project}.md`

並更新 `projects/{name}/config.json`：
```json
{
  "last_spec_date": "YYYY-MM-DD",
  "last_spec_version": "1.0",
  "spec_history": [{"version": "1.0", "date": "YYYY-MM-DD", "feature_count": 5}]
}
```

---

## 格式規範（生成時嚴格遵守）

- 不使用 Emoji（知識缺口警告例外，保留 `⚠️`）
- 業務規則編號：BR-001、BR-002…（每條必須附正常 / 邊界 / 錯誤三種案例）
- 驗證規則編號：VR-001、VR-002…（與 BR 分開管理）
- 驗收標準編號：AC-001、AC-002…
- 錯誤碼編號：E001、E002…
- 資料欄位表格固定欄位：`欄位名稱 | 類型 | 必填 | 長度/格式 | 說明 | 範例`
- API 章節格式：`### [HTTP Method] /api/endpoint`，必須附 JSON Request / Response 範例
- 流程圖使用 Mermaid（flowchart TD）；系統互動使用 Mermaid sequenceDiagram；資料模型使用 Mermaid erDiagram

---

## 文件結構

```markdown
---
type: spec
version: {版本號}
project: {name}
date: YYYY-MM-DD
author: GOD Knowledge System
prd_ref: "[[wiki/business/PRD-{project}]]"
status: draft|review|approved
tags: [spec, functional]
---
# 功能規格書：{產品名稱}
**版本**：{版本號} | **日期**：YYYY-MM-DD | **狀態**：Draft

## 修訂記錄
| 版本 | 日期       | 作者 | 變更摘要      |
|------|------------|------|--------------|
| 1.0  | YYYY-MM-DD | GOD  | 初始版本      |

---

## 一、文件概述

### 1.1 產品願景
（摘自 PRD：[[wiki/business/PRD-{project}]]）

### 1.2 本版範疇

**In Scope（涵蓋）**：
- 功能模組：F001 ~ F0XX

**Out of Scope（不涵蓋）**：
- {明確排除的功能，避免範圍蔓延}

### 1.3 名詞定義
| 術語 | 定義 |
|------|------|
| {術語} | {精確的繁體中文定義} |

### 1.4 知識基礎
本規格書由以下 wiki 知識生成：
- Wiki 頁面數：XX 頁
- 競品分析：[[wiki/syntheses/competitive-{project}]]
- 用戶畫像：[[wiki/market/personas/]]
- 主要來源：XX 篇

---

## 二、系統概覽

### 2.1 架構摘要

```mermaid
flowchart TD
    U[用戶] --> F[前端 / 介面層]
    F --> B[業務邏輯層]
    B --> D[資料層]
    B --> E[外部服務]
```

### 2.2 使用者角色與權限矩陣

| 功能       | {角色A} | {角色B} | 訪客 |
|------------|---------|---------|------|
| F001       | 完整     | 讀取    | 無   |
| F002       | 完整     | 無      | 無   |

### 2.3 核心資料流

```mermaid
sequenceDiagram
    participant U as 用戶
    participant F as 前端
    participant B as 後端
    participant D as 資料庫
    U->>F: 觸發操作
    F->>B: API 請求
    B->>D: 查詢 / 寫入
    D-->>B: 回傳結果
    B-->>F: JSON 回應
    F-->>U: 顯示結果
```

---

## 三、功能規格

<!-- 依 PRD MoSCoW 優先級排序；每完成一個功能暫停確認後再繼續 -->

---

### F001：{功能名稱}
**優先級**：Must Have | **來源**：[[wiki/sources/xxx]]、[[market/personas/xxx]]

#### 3.1 功能描述
（一段話說明這個功能解決什麼問題，從用戶痛點出發）

#### 3.2 用戶場景

**主要場景（Happy Path）**：
> {畫像名稱} 想要 {目標}，所以她 {動作}，系統 {回應}，她因此 {結果}。

**次要場景**：
> ...

**異常場景**：
> 當 {條件} 時，用戶嘗試 {動作}，系統應 {防護行為}。

#### 3.3 業務流程圖

```mermaid
flowchart TD
    A[開始] --> B{條件判斷}
    B -- 是 --> C[執行動作]
    B -- 否 --> D[顯示提示]
    C --> E[完成]
    D --> F[返回]
```

#### 3.4 UI / 操作流程

**進入點**：用戶從 {哪裡} 觸發此功能

```
步驟 1：{描述}
  → 系統顯示：{畫面 / 訊息}
  → 用戶可選擇：[選項A] / [選項B]

步驟 2：填寫資料
  → 輸入欄位（詳見 3.7 驗證規則）：
    - {欄位名稱}（{類型}，{是否必填}）
    - {欄位名稱}（...）
  → 系統回應：{即時驗證回饋}

步驟 3：確認與提交
  → 顯示預覽：{預覽內容}
  → 確認按鈕：「{按鈕文字}」

步驟 4：完成
  → 成功狀態：{顯示什麼}
  → 稽核日誌：記錄 {操作類型}、用戶ID、時間戳記
  → 下一步引導：{引導用戶做什麼}
```

#### 3.5 業務規則

每條規則必須附三種案例：

**BR-001：{規則名稱}**
- 條件：當 {條件} 時
- 行為：系統必須 {動作}
- 依據：[[sources/xxx]]
- 正常案例：用戶輸入 {合法值}，系統 {預期行為}
- 邊界案例：用戶輸入 {邊界值，如最大長度}，系統 {行為}
- 錯誤案例：用戶輸入 {非法值}，系統顯示 E00X 錯誤

**BR-002：{規則名稱}**
- ...

#### 3.6 驗證規則

| 編號  | 欄位     | 類型   | 必填 | 長度/格式      | 說明     | 範例      |
|-------|----------|--------|------|----------------|----------|-----------|
| VR-001 | {欄位}  | string | 是   | 1-100 字元     | {說明}   | {範例}    |
| VR-002 | {欄位}  | email  | 是   | RFC 5322       | {說明}   | a@b.com   |
| VR-003 | {欄位}  | int    | 否   | 1-9999         | {說明}   | 42        |

#### 3.7 邊界條件與錯誤碼

| 錯誤碼 | HTTP 狀態 | 情況         | 系統行為              | 用戶提示              |
|--------|-----------|--------------|----------------------|----------------------|
| E001   | 400       | 必填欄位為空   | 阻止提交              | 「{欄位} 為必填項目」  |
| E002   | 401       | 未登入        | 導向登入頁            | 「請先登入」           |
| E003   | 403       | 權限不足       | 導向說明頁            | 「需要升級至 Pro 方案」|
| E004   | 409       | 重複操作       | 防止重複提交          | 「{操作} 已完成」      |
| E005   | 429       | 超過頻率限制   | 回傳 Retry-After      | 「請稍後再試」         |
| E006   | 503       | 網路 / 服務中斷| 自動重試 3 次後提示   | 「連線失敗，請稍後再試」|

#### 3.8 驗收標準

**AC-001**：
- Given：用戶已登入，且擁有 {權限}
- When：用戶 {動作}
- Then：系統在 {X} 秒內顯示 {結果}，稽核日誌新增一筆記錄

**AC-002**：
- Given：{前置條件不滿足}
- When：用戶嘗試 {動作}
- Then：系統顯示錯誤碼 E00X，不執行任何寫入操作

#### 3.9 API 規格

##### POST /api/{resource}

**Request**：
```json
{
  "field_a": "string",
  "field_b": 123,
  "field_c": true
}
```

**Response 200**：
```json
{
  "id": "uuid",
  "status": "success",
  "data": {
    "field_a": "string",
    "created_at": "2026-01-01T00:00:00Z"
  }
}
```

**Response 400（E001）**：
```json
{
  "error_code": "E001",
  "message": "{欄位} 為必填項目",
  "field": "field_a"
}
```

#### 3.10 資料模型

```mermaid
erDiagram
    ENTITY_A {
        uuid id PK
        string field_a
        int field_b
        datetime created_at
    }
    ENTITY_B {
        uuid id PK
        uuid entity_a_id FK
        string field_c
    }
    ENTITY_A ||--o{ ENTITY_B : "has"
```

#### 3.11 功能依賴
- **前置功能**：F00X 必須先完成才能使用本功能
- **影響功能**：本功能的變更會影響 F00Y
- **共用元件**：C001（{元件名稱}）

---

<!-- 重複上方結構，為每個功能建立 F002, F003…；每完成一個功能暫停等候確認 -->

---

## 四、跨功能互動

### 4.1 功能依賴圖
```mermaid
flowchart LR
    F001 --> F002
    F001 --> F003
    F002 --> F005
    F003 --> F005
    F004
```

### 4.2 共用元件
- C001：{名稱} — 被 F001、F002、F004 使用
- C002：{名稱} — 被 F003 使用

### 4.3 資料共用規則
{哪些功能共用哪些資料，以及一致性要求}

---

## 五、非功能性規格

### 5.1 效能
| 操作            | 目標回應時間 | 最大可承受時間 |
|----------------|------------|--------------|
| 頁面載入         | < 2 秒     | < 5 秒       |
| 資料查詢         | < 1 秒     | < 3 秒       |
| 檔案上傳（10 MB）| < 5 秒     | < 15 秒      |

### 5.2 安全性
- 認證方式：{JWT / Session / OAuth 2.0}
- 授權層級：所有 API 必須驗證 JWT，並檢查 RBAC 角色
- 敏感資料：密碼欄位 bcrypt hash，個資欄位加密儲存
- 最小權限：每個 API 僅開放最低必要範圍

### 5.3 稽核日誌
所有寫入操作（新增 / 修改 / 刪除）必須記錄：
| 欄位        | 說明            |
|------------|----------------|
| action     | 操作類型        |
| user_id    | 操作用戶 ID     |
| resource   | 受影響資源與 ID  |
| before     | 變更前快照       |
| after      | 變更後快照       |
| ip         | 來源 IP         |
| timestamp  | UTC 時間戳記    |

### 5.4 可擴展性
- 同時用戶上限（初期）：{X}
- 資料量上限（初期）：{X}
- 擴展方式：{描述}

### 5.5 無障礙
- 符合 WCAG 2.1 AA 標準
- 所有功能可透過鍵盤操作完成
- 支援 ARIA 標籤，相容主流螢幕閱讀器

---

## 六、外部系統整合

| 整合目標 | 用途     | 方式            | 必要性 | 備註 |
|---------|--------|-----------------|--------|------|
| {服務}   | {用途}   | REST API / Webhook | Must | {說明} |

---

## 七、開放問題
需要在實作前做決策：

| ID   | 問題描述   | 影響功能 | 負責人 | 決策期限 |
|------|-----------|---------|--------|---------|
| Q001 | {問題}    | F00X    |        |         |

---

## 八、知識來源
本規格書引用的 wiki 頁面：
- [[wiki/market/personas/]]（用戶行為基礎）
- [[wiki/syntheses/competitive-{project}]]（功能參考基準）
- [[wiki/business/PRD-{project}]]（功能清單來源）
- [[wiki/sources/]]（具體功能依據，共 XX 篇）
```

---

## Agent 執行步驟

### 0. 角色定位
以「資深系統分析師（SA）」身分執行，以開發、設計、QA 可直接驗收為品質標準。

### 1. 讀取所有必要知識
- `wiki/business/PRD-{project}.md`（功能清單與優先級）
- `wiki/market/personas/`（用戶行為與使用場景）
- `wiki/syntheses/competitive-{project}.md`（競品功能參考）
- `wiki/sources/`（具體功能依據）
- 所有相關 `wiki/concepts/` 和 `wiki/entities/`

### 2. --depth outline 模式
若帶 `--outline` 旗標，只產出各功能的標題 + BR 清單 + 開放問題，暫停等用戶確認後再逐章補全。

### 3. 確認功能清單
從 PRD 提取 Must Have 功能，暫停確認：
「PRD 列出 X 個 Must Have 功能。建議先生成 F001-F003，確認格式後繼續？」

每完成一個功能模組，暫停一次讓用戶審閱，確認後再繼續下一個。

### 4. 為每個功能生成完整規格
每個功能必須：
- 有至少一個 wiki 來源引用（用戶痛點或競品功能）
- 有 Mermaid 業務流程圖
- 有完整的 UI 操作步驟描述
- 每條 BR 附正常 / 邊界 / 錯誤三種案例
- 所有驗證規則使用 VR-XXX 編號
- 每個 API 附 Request / Response JSON 範例
- 有 erDiagram 資料模型
- 有完整的驗收標準（Given/When/Then）

### 5. 標記知識缺口
如果某個功能缺少足夠的 wiki 依據，標記：
```
> ⚠️ 知識不足：此功能規格基於假設，建議執行：
> /collect --mode user + /dialogue --topic "用戶行為"
> 以獲取更多依據
```

### 6. 品質自檢（生成後執行）
以資深 PM 與 QA Lead 雙重視角自我審查：
1. 是否有 BR 描述模糊、缺乏量化條件？
2. 所有 API 是否對應到至少一條驗收標準？
3. 錯誤情境是否完整（網路中斷、併發、權限不足、資料不存在、重複操作）？
4. 是否每個寫入操作都有稽核日誌需求？
5. 列出至少 3 個「未明確、需與利害關係人確認」的事項，新增至開放問題表。

### 7. 生成版本號
- 首次生成：v1.0
- `/spec --update`：v1.1（小版本，內容增量）
- 重大改動（範圍變更、架構調整）：v2.0

### 8. 儲存並記錄
儲存三個位置：
- `wiki/business/SPEC-v{版本}-{project}.md`
- `wiki/business/SPEC-latest-{project}.md`（永遠是最新版）
- `projects/{name}/output/SPEC-v{版本}-{project}.md`

更新 config.json：
```bash
python scripts/update_config.py \
  --project {name} --spec-version {版本} --feature-count {功能數}
```

### 9. 回報
```
功能規格書完成：v{版本}
  功能模組：XX 個（Must: X / Should: X / Could: X）
  業務規則：BR-001 ~ BR-XXX（共 XX 條）
  驗證規則：VR-001 ~ VR-XXX（共 XX 條）
  驗收標準：AC-001 ~ AC-XXX（共 XX 條）
  API 端點：XX 個
  開放問題：XX 個（見第七章）
  知識不足標記：XX 處
  儲存：wiki/business/SPEC-v{版本}-{name}.md

建議：
  確認開放問題後執行 /spec --update 產出 v{版本+1}
  新知識加入後執行 /research + /to-wiki 再重跑 /spec --update
```
