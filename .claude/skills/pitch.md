# Skill: /pitch

生成 Pitch Deck 大綱（投資簡報）。
整合所有商業知識，生成可直接用於投資人或合作夥伴簡報的結構。

## 使用方式
```
/pitch --project <name>
/pitch --project <name> --type investor   ← 投資人簡報（預設）
/pitch --project <name> --type partner    ← 合作夥伴簡報
/pitch --project <name> --type demo       ← 產品展示簡報
```

## 輸出
路徑：`wiki/business/pitch-{project}.md` + `projects/{name}/output/pitch-{project}.md`

## 文件結構（投資人版）

```markdown
---
type: pitch
subtype: investor|partner|demo
project: {name}
date: YYYY-MM-DD
tags: [pitch, investor, fundraising]
---
# Pitch Deck 大綱：{產品名稱}

> 這是大綱和腳本，每頁包含：要傳達的核心訊息、建議視覺、說話要點

---

## Slide 1：封面
**核心訊息**：引起好奇，讓人想繼續看
- 產品名稱 + 一句話定義
- Logo（如有）
- 日期

---

## Slide 2：問題（The Problem）
**核心訊息**：這個問題很大、很痛、現在就需要解決
- 主要問題：{問題一}（來自：[[market/personas/xxx]]）
- 次要問題：{問題二}
- 量化規模：「每年 XX 億的損失」
**建議視覺**：用戶痛點引言截圖或統計圖
**說話要點**：先說故事，用真實用戶情境帶入

---

## Slide 3：現有解決方案的缺陷
**核心訊息**：現有方案不夠好，市場有空缺
- {競品A}：太複雜 / 太貴 / 缺少 X 功能
- {競品B}：針對企業，SMB 沒有好選擇
- 工作繞道（Workarounds）：用戶現在的土法煉鋼
**建議視覺**：競品對比表，突出缺口
**說話要點**：引用競品差評，讓缺口顯而易見

---

## Slide 4：我們的解決方案
**核心訊息**：用一句話解釋，讓人立刻明白
- 產品截圖或 Demo GIF
- 核心價值主張：{一句話}
- 3 個核心功能（對應 3 個問題）
**建議視覺**：產品畫面或流程圖
**說話要點**：「我們讓 {動作} 從 {X分鐘} 變成 {Y秒}」

---

## Slide 5：市場規模（Traction / Market Size）
**核心訊息**：市場夠大，值得投資
- TAM：$XX 億（來自：[[wiki/syntheses/market-opportunity-{project}]]）
- SAM：$XX 億
- SOM（3年）：$XX 億
- 成長率：XX% CAGR
**建議視覺**：圓圈大小示意 TAM/SAM/SOM

---

## Slide 6：產品（Product Detail）
**核心訊息**：產品確實可用，有差異化
- 核心功能截圖（2-3 個畫面）
- 使用流程：{X步驟，30秒完成}
- 技術差異化（如有）
**說話要點**：Demo 優先，如有真實用戶更好

---

## Slide 7：商業模式
**核心訊息**：我們知道如何賺錢
- 收入來源：{訂閱 / 使用量 / 企業授權}
- 定價：Free / Pro $X / 企業詢價
- Unit Economics：LTV $X / CAC $X / LTV:CAC = X
**建議視覺**：定價表 + LTV/CAC 圖

---

## Slide 8：牽引力（Traction）
**核心訊息**：有人要、有人用、有人付錢
- 用戶數：X
- MRR：$X
- 成長率：X% MoM
- 客戶案例：{1-2 個具體故事}
- 關鍵指標趨勢圖
**如果是早期**：
- 等待名單：X 人
- Beta 用戶：X 家
- 用戶引言：「{真實評論}」

---

## Slide 9：競爭定位
**核心訊息**：我們在競爭中有獨特優勢
**建議視覺**：2x2 定位矩陣
- X 軸：{最重要的差異維度一}
- Y 軸：{最重要的差異維度二}
- 我們佔據右上角（高價值空白）

---

## Slide 10：Go-to-Market
**核心訊息**：我們知道如何找到用戶
- 早期（0-100）：{獲客方式}
- 成長（100-1000）：{主要渠道}
- 規模化：{策略}
**建議視覺**：漏斗圖或渠道優先級矩陣

---

## Slide 11：財務預測
**核心訊息**：合理的成長路徑
| 指標   | 第1年   | 第2年   | 第3年   |
|------|--------|--------|--------|
| 用戶數  |        |        |        |
| MRR  |        |        |        |
| ARR  |        |        |        |
| 毛利率  |        |        |        |
說明關鍵假設（不要只列數字）

---

## Slide 12：團隊
**核心訊息**：我們是解決這個問題最合適的人
- {創辦人}：{相關背景，一句話}
- {聯創}：{相關背景}
- 顧問：{如有}
**說話要點**：強調「為什麼是我們」

---

## Slide 13：融資計畫
**核心訊息**：我們需要多少、用來做什麼、達成什麼里程碑
- 本輪融資：$X
- 用途分配：
  - 產品開發：XX%
  - 獲客：XX%
  - 人員：XX%
- 達成里程碑：{X個月後達到 Y 指標}
- 下輪融資觸發點：{條件}

---

## 附錄
- 詳細財務模型
- 技術架構
- 完整競品分析
- 用戶研究數據

---

## 常見 Q&A 準備

**Q：競品 X 如果也做了怎麼辦？**
A：（依據 wiki/syntheses/competitive-{project} 準備）

**Q：為什麼現在是好時機？**
A：（依據 wiki/syntheses/market-opportunity-{project} 準備）

**Q：如何確保用戶留存？**
A：（依據 wiki/market/personas/ 準備）
```

## Agent 執行步驟
1. 讀取所有商業文件：MRD、PRD、canvas、roadmap、gtm、competitive、personas、market
2. 依簡報類型（investor / partner / demo）調整重點
3. 每頁提供：核心訊息、建議視覺、說話要點
4. 標記缺少真實數據的部分（如牽引力、財務預測）
5. 生成 Q&A 準備清單
6. 儲存至兩個位置
7. 回報：整個商業流程文件完整度摘要
