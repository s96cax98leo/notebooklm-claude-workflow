# Skill: /research

一鍵執行完整知識工作流：WebSearch → NotebookLM → 深度對話 → Wiki 輸出。

## 使用方式
```
/research --project <name> --topic "主題"                        ← 完整五步驟自動執行
/research --project <name> --topic "主題" --mode competitor      ← 指定收集模式
/research --project <name> --topic "主題" --mode papers          ← 學術論文模式
/research --project <name> --topic "主題" --mode youtube         ← YouTube 影片模式
/research --project <name> --topic "主題" --mode industry,papers,youtube ← 多模式組合
/research --project <name> --topic "主題" --with-wiki-export     ← 含 wiki 知識上傳
/research --project <name> --topic "主題" --stop-after collect   ← 只執行到 Step 1
/research --project <name> --topic "主題" --stop-after upload    ← 只執行到 Step 2
/research --project <name> --topic "主題" --stop-after dialogue  ← 只執行到 Step 3
/research --project <name> --topic "主題" --interactive          ← Step 3 進入互動對話模式
```

支援的 `--mode`（可多個，逗號分隔）：
- `industry`（預設）：行業文章、技術趨勢
- `competitor`：競品資料、定價、功能
- `user`：用戶評論、痛點
- `market`：市場規模、產業報告
- `papers`（新增）：arXiv / Semantic Scholar / 學術期刊論文
- `youtube`（新增）：YouTube 教學影片、演講、演示
- `all`：全模式收集（含 papers + youtube）

`--with-wiki-export` 旗標：在 Step 2（upload）後自動執行 `/wiki-export`，將最新 wiki 知識合併上傳 NotebookLM，確保對話時 NotebookLM 同時擁有「最新網頁來源」+「本地 wiki 知識」。

**自動 Wiki Export 觸發條件（無需旗標，自動生效）：**
- Step 2 中，NotebookLM 現有來源數 > 50，或本次 WebSearch 收集 URL 數 > 50 → 自動觸發 `/wiki-export`（clean + upload wiki）
- Step 5（/to-wiki）完成後 → 自動觸發 `/wiki-export`，將本次新增 wiki 頁面同步上傳至 NotebookLM

---

## Agent 執行步驟

### 開始前：確認專案

讀取 `projects/{name}/config.json`，確認專案存在。
若不存在，提示：
```
⚠ 找不到專案 {name}。
  請先執行：/new-project
```

顯示執行計畫：
```
=== /research 執行計畫 ===

專案：{name}
主題：{topic}
收集模式：{modes}

將依序執行：
  Step 1  /collect       → 搜尋並收集相關資料
  Step 2  /upload        → 上傳至 NotebookLM
          （若來源 > 50 或收集 URL > 50 → 自動 /wiki-export）
  Step 3  /dialogue      → 與 NotebookLM 深度對話
  Step 4                 → 結論存至 raw/03-transcripts/
  Step 5  /to-wiki       → 輸出 wiki 頁面
          （完成後 → 自動 /wiki-export 同步最新知識）

開始執行⋯
```

---

### Step 1：收集資料（/collect）

針對 `--topic` 用 WebSearch 搜尋相關資料。

每個指定模式各執行一次收集：

**Industry 模式**（行業文章）：
搜尋詞：`{topic} industry trends 2025`、`{topic} technology overview`、`{topic} market analysis`
目標：找 5-10 篇高品質的行業分析文章、技術部落格、研究報告

**Competitor 模式**（競品）：
搜尋詞：`{topic} top tools comparison`、`{topic} best platforms`、`{topic} alternatives`
目標：找 5-8 個主要競品或替代方案的官方頁面、評測文章

**User 模式**（用戶研究）：
搜尋詞：`{topic} reddit problems`、`{topic} user reviews pain points`、`{topic} community discussion`
目標：找 Reddit、HN、G2、Product Hunt 等平台的真實用戶討論

**Market 模式**（市場數據）：
搜尋詞：`{topic} market size 2025`、`{topic} TAM growth forecast`、`{topic} industry report`
目標：找市場規模估算、成長率、產業報告

收集結果存入：
```
projects/{name}/data/{date}/urls-{mode}.json
```

每個模式完成後顯示：
```
✓ [industry] 收集 {n} 個 URLs
✓ [competitor] 收集 {n} 個 URLs
...
合計：{total} 個 URLs
```

---

### Step 2：上傳至 NotebookLM（/upload）

若 `notebook_id` 為 null（首次執行），提示：
```
⚠ 此專案尚未連結 NotebookLM。
  NotebookLM 將自動建立新 notebook。
  請確認已執行 notebooklm login（若未登入，執行：! notebooklm login）
```

**上傳流程（固定三步，每次無條件執行）：**

**Step 2-1：清空 NotebookLM 全部來源**

```python
# 刪除 NotebookLM 中的全部現有來源
async with await NotebookLMClient.from_storage() as client:
    sources = await client.sources.list(notebook_id)
    for s in sources:
        await client.sources.delete(notebook_id, s.id)
```

顯示：
```
🗑 清空 NotebookLM：刪除 {n} 個舊來源
```

**Step 2-2：生成並上傳最新 wiki-export**

```bash
# 生成合併文件
python3 -c "..." > projects/{name}/data/{date}/wiki-export-{date}.md

# 上傳至 NotebookLM
python scripts/notebooklm_tool.py upload-wiki \
  --project {name} \
  --file projects/{name}/data/{date}/wiki-export-{date}.md \
  --title "Wiki Export — {name} ({date})"
```

顯示：
```
📚 上傳 wiki-export：{p} 頁 / {size} KB
  ✓ source_id: {id}
```

**Step 2-3：上傳本次收集的新 URLs**

```bash
python run.py upload --project {name} --date {date}
```

顯示：
```
✓ 上傳完成
  NotebookLM 現有來源：1（wiki-export）+ {n}（新 URLs）= {total} 個
  notebook_id：{id}
```

> **設計原則**：NotebookLM 永遠維持「1 個 wiki-export + 本次 URLs」的乾淨狀態，
> 不積累舊來源，永不觸發 50 個上限。

---

### Step 3：與 NotebookLM 深度對話（/dialogue）

若指定 `--interactive`：進入互動式對話模式（使用者主導問答）
否則：執行三段式深度問答框架（Expert Mental Model Framework）

**三段式深度問答框架**（非 interactive 模式）：

設計理念：先建立認知骨架（心智模型）→ 再標出知識地圖的爭議邊界 → 最後用高強度測驗逼出真理解。
這三個問題能在最短時間內讓 NotebookLM 扮演「讀過所有文獻的私人家教」，而非「高級螢光筆」。

---

**問題 1：找出基礎框架（Core Mental Models）**

目標：抽出領域內所有專家共享的認知基礎，建立知識骨架。

```
關於「{topic}」這個領域，所有頂尖專家共享的 5 個核心心智模型是什麼？
請針對每個心智模型：
1. 說明它的核心主張或邏輯結構
2. 解釋為什麼這個框架在實踐中不可或缺
3. 舉出一個具體應用案例
請從所有來源中抽取，不要只依賴單一文獻。
```

---

**問題 2：先找爭論，再找共識（Fundamental Disagreements）**

目標：標出知識地圖的邊界，區分定論與開放問題，快速建立學術縱深感。

```
關於「{topic}」，請指出專家之間存在根本分歧的 3 個核心問題。
針對每個分歧點：
1. 清楚描述這個爭議的核心是什麼
2. 呈現「支持方」最強的論點與依據
3. 呈現「反對方」最強的論點與依據
4. 說明這個分歧對實際應用的影響
請聚焦在真正的根本分歧，而非細節差異。
```

---

**問題 3：高強度測驗（Deep Understanding vs. Rote Memorization）**

目標：生成能鑑別深度理解與死背知識的測驗題，並對每題提供完整解析。

```
關於「{topic}」，請生成 10 個能精準區分「深度理解」與「死記硬背」的測驗問題。
要求：
- 每個問題都應針對那些「死背定義但不理解原理的人會答錯」的概念
- 問題不應只是名詞解釋，而是需要應用、比較、或推論的能力
- 針對每道題，提供完整解答，並說明「常見的錯誤理解是什麼」以及「正確理解的關鍵在哪裡」
```

---

每個問題執行：
```bash
python scripts/notebooklm_tool.py query \
  --project {name} \
  --question "{question}" \
  --output /tmp/research-{n}.md
```

顯示每題摘要（前 300 字），並在結束後：
- 整合所有回答 → `raw/03-transcripts/{date}-{name}-dialogue.md`
- 更新 config：`python scripts/update_config.py --project {name} --field last_dialogue --value {date}`

---

### Step 4：結論儲存（自動）

結論已儲存至：`raw/03-transcripts/{date}-{name}-dialogue.md`

顯示：
```
✓ 結論已儲存
  路徑：raw/03-transcripts/{date}-{name}-dialogue.md
  問答輪數：3 輪（Expert Mental Model Framework）
```

---

### Step 5：輸出 wiki（/to-wiki）

讀取 `raw/03-transcripts/{date}-{name}-dialogue.md`，執行知識分類與 wiki 頁面建立。

（完整邏輯見 `/to-wiki` skill）

**Step 5 完成後：自動執行 /wiki-export**

/to-wiki 輸出所有 wiki 頁面後，**無條件**自動觸發：

```bash
/wiki-export --project {name}
```

執行內容：
1. 合併所有本地 wiki 頁面（含本次新建頁面）為單一 Markdown 文件
2. 上傳至 NotebookLM，取代舊版 Wiki Export 來源

顯示：
```
✓ /wiki-export 完成
  合併頁面：{n} 個
  NotebookLM 來源已更新（Wiki Export — {name} {date}）
```

更新 config：`last_wiki_export = {date}`

---

### 完成回報

```
╔══════════════════════════════════════════╗
║  ✓ /research 完成                        ║
╚══════════════════════════════════════════╝

專案：{name}
主題：{topic}
執行時間：{duration}

產出摘要：
  收集 URLs：{total_urls} 個
  對話輪數：{rounds} 輪（Expert Mental Model Framework）
  wiki 頁面：{n} 個新建 / {m} 個更新

新建頁面：
  {list of created wiki pages}

對話結論：raw/03-transcripts/{date}-{name}-dialogue.md

下一步：
  /competitive --project {name}   ← 競品對比分析
  /query --project {name} "..."   ← 查詢知識庫
  /mrd --project {name}           ← 生成市場需求文件
  /dialogue --project {name}      ← 繼續深度對話
```

---

## --stop-after 中途暫停

若指定 `--stop-after collect`：完成 Step 1 後暫停，顯示收集結果，等待使用者確認再繼續。
若指定 `--stop-after upload`：完成 Step 2 後暫停，提示可執行 `/dialogue` 繼續。
若指定 `--stop-after dialogue`：完成 Step 3 後暫停，提示可執行 `/to-wiki` 繼續。

---

## 注意事項

- 每步驟之間自動確認前步驟成功才繼續，若失敗則暫停並說明原因
- WebSearch 若找不到足夠資料，會顯示警告但繼續執行後續步驟
- NotebookLM 若尚未登入，Step 2 會暫停並提示 `! notebooklm login`
- 所有暫存問答檔於完成後自動整合，`/tmp/research-*.md` 不會保留
- 若同日已有對話結論（`raw/03-transcripts/{date}-{name}-dialogue.md` 存在），詢問是否覆蓋或追加
