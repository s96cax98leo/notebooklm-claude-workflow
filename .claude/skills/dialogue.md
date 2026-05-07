# Skill: /dialogue

與 NotebookLM 進行深度對話，逐步挖掘完整結論。
支援自由問答、追問、主題深挖，最終輸出結構化結論存至本機。

## 使用方式
```
/dialogue --project <name>                        ← 開始互動式對話
/dialogue --project <name> --topic "主題"          ← 針對特定主題深挖
/dialogue --project <name> --questions "Q1;Q2;Q3" ← 指定問題清單
/dialogue --project <name> --load                 ← 載入上次未完成的對話
```

---

## Agent 執行步驟

### 步驟 1：確認 NotebookLM 連線

```bash
python scripts/notebooklm_tool.py query \
  --project {name} \
  --question "你好，請確認你可以回應，並簡述這個 notebook 的核心主題是什麼。" \
  --output /tmp/dialogue-ping.md
```

若失敗：提示使用者先執行 `/upload --project {name}` 或 `! notebooklm login`

顯示：
```
✓ NotebookLM 連線正常
  Notebook: {name}（{notebook_id}）
  可以開始對話了。
```

---

### 步驟 2：三段式深度問答（Expert Mental Model Framework）

採用「先建骨架 → 標出爭議邊界 → 高強度自我測驗」的三段式框架，
讓 NotebookLM 扮演「讀過所有文獻的私人家教」，而非「高級螢光筆」。

若有指定 `--topic`，將 `{topic}` 代入問題；若無，則以 notebook 整體主題代入。

---

**問題 1：找出基礎框架（Core Mental Models）**

目標：抽出領域專家共享的認知骨架，不依賴單一文獻。

```bash
python scripts/notebooklm_tool.py query \
  --project {name} \
  --question "關於「{topic}」這個領域，所有頂尖專家共享的 5 個核心心智模型是什麼？\n請針對每個心智模型：\n1. 說明它的核心主張或邏輯結構\n2. 解釋為什麼這個框架在實踐中不可或缺\n3. 舉出一個具體應用案例\n請從所有來源中抽取，不要只依賴單一文獻。" \
  --output /tmp/dlg-A.md
```

---

**問題 2：先找爭論，再找共識（Fundamental Disagreements）**

目標：標出知識地圖邊界，區分定論與開放問題，快速建立學術縱深感。

```bash
python scripts/notebooklm_tool.py query \
  --project {name} \
  --question "關於「{topic}」，請指出專家之間存在根本分歧的 3 個核心問題。\n針對每個分歧點：\n1. 清楚描述這個爭議的核心是什麼\n2. 呈現「支持方」最強的論點與依據\n3. 呈現「反對方」最強的論點與依據\n4. 說明這個分歧對實際應用的影響\n請聚焦在真正的根本分歧，而非細節差異。" \
  --output /tmp/dlg-B.md
```

---

**問題 3：高強度測驗（Deep Understanding vs. Rote Memorization）**

目標：生成能鑑別深度理解與死背知識的測驗題，並附完整解析。

```bash
python scripts/notebooklm_tool.py query \
  --project {name} \
  --question "關於「{topic}」，請生成 10 個能精準區分「深度理解」與「死記硬背」的測驗問題。\n要求：\n- 每個問題都應針對那些「死背定義但不理解原理的人會答錯」的概念\n- 問題不應只是名詞解釋，而是需要應用、比較、或推論的能力\n- 針對每道題，提供完整解答，並說明「常見的錯誤理解是什麼」以及「正確理解的關鍵在哪裡」" \
  --output /tmp/dlg-C.md
```

---

讀取三個回答，整合摘要顯示給使用者，並詢問：

```
=== NotebookLM 三段式深度問答摘要 ===

Q1 核心心智模型：
  1. {model 1}
  2. {model 2}
  ...（5 個）

Q2 主要爭議（3 個分歧點）：
  ① {disagreement 1}：{支持方} vs {反對方}
  ② {disagreement 2}：...
  ③ {disagreement 3}：...

Q3 深度測驗：已生成 10 道鑑別題（附解析）

─────────────────────────────
請選擇下一步：
  [1] 針對某個心智模型深入追問
  [2] 對某個爭議點繼續挑戰
  [3] 測驗自己（回答某題，請 NotebookLM 評分與解析）
  [4] 詢問自定義問題
  [5] 直接整理目前結論 → /to-wiki
```

---

### 步驟 3：深度對話迴圈

根據使用者選擇，進入對話迴圈。每輪：

1. **接收使用者選擇**（或自定義問題）
2. **特殊模式：「測驗自己」**（選項 [3]）
   - 請使用者選擇第 Q3 中的某道題並提交答案
   - 將使用者的答案與題目一同發送 NotebookLM：
     ```
     題目：{question}
     學生答案：{user_answer}
     請評估這個答案是否反映了深度理解。若有錯誤，請解釋：
     1. 錯在哪裡，漏掉了什麼關鍵概念
     2. 正確理解應該是什麼
     3. 一個能幫助記住正確概念的具體類比或案例
     ```
3. **發送至 NotebookLM**：
```bash
python scripts/notebooklm_tool.py query \
  --project {name} \
  --question "{組裝後的問題}" \
  --output /tmp/dlg-round-{n}.md
```
4. **顯示回答**（若為英文先翻譯繁體中文）
5. **Claude 分析回答**，自動建議 2-3 個追問方向：
   ```
   NotebookLM 回答了：{摘要}
   
   建議追問：
     ① {追問 1，針對回答中未展開的點}
     ② {追問 2，挑戰或深化某個心智模型/爭議點}
     ③ 測驗自己（回答一道 Q3 題，請 NotebookLM 評分）
     ④ 自行輸入問題
     ⑤ 這個主題夠了，換下一個
     ⑥ 整理結論 → /to-wiki
   ```
6. 重複直到使用者滿意

---

### 步驟 4：整合結論

當使用者選擇結束對話時，整合所有 `/tmp/dlg-*.md`：

產出結論文件：`raw/03-transcripts/{date}-{name}-dialogue.md`

```markdown
---
project: {name}
date: YYYY-MM-DD
type: dialogue-conclusions
notebook_id: {id}
rounds: {n}
raw_type: transcript
tags: [dialogue, conclusions]
---
# NotebookLM 對話結論：{topic} | {project}

## 對話摘要
- 進行輪數：{n}
- 核心主題：{topic}
- 對話日期：{date}

## 核心結論
（依重要性排序，附 NotebookLM 引用來源）

### 結論 1：{標題}
{內容}
來源支撐：{NotebookLM 引用的原始來源}

### 結論 2：{標題}
...

## 知識邊界與缺口
{哪些問題 NotebookLM 無法完整回答}

## 建議下一步
{還需要收集什麼資料，或可以進入哪個分析階段}
```

---

### 步驟 5：回報

```
✓ /dialogue 完成

對話輪數：{n} 輪
核心結論：{m} 條
知識缺口：{k} 個

結論已存至：raw/03-transcripts/{date}-{name}-dialogue.md

下一步：
  /to-wiki --project {name}   ← 將結論輸出成 wiki 頁面
```

---

## 指定問題模式（--questions）

若指定 `--questions "Q1;Q2;Q3"`，依序向 NotebookLM 詢問每個問題，
不進入互動迴圈，直接整合所有回答成結論文件。

適用：已知要問什麼，想快速批次取得結論。

---

## 注意事項

- 每輪問答之間等待 2-3 秒，避免 API 速率限制
- NotebookLM 回傳英文內容時，自動翻譯繁體中文再顯示
- 對話過程中的所有原始回答暫存於 `/tmp/dlg-*.md`
- 結論文件是整個對話的精華，是後續 `/to-wiki` 的輸入
