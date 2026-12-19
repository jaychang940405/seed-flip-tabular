# HW3 — AI-assisted mini-thesis

> 本檔案修改前須經 Jay 同意。題目與進度以本檔與 `docs/handoff.md` 為準。

## 設定
- 論文語言：英文
- 影片公開分享：**不同意**（繳交時須註明）
- Repo：公開

## 截止與比重
- 截止：**2026/12/20 23:59**（投影片寫 23:59:59）
- 占學期成績 45%

## 繳交項目（依 docs/hw3.pptx）
1. 論文：LaTeX 原始碼與編譯後 PDF
   - 單欄，使用 arXiv preprint template（`paper/arxiv.sty`，來源 https://github.com/kourgeorge/arxiv-style ，即投影片指定的 Overleaf 模板）
   - 本文 3–10 頁，超過 10 頁的內容放附錄
   - 結構：Abstract、Introduction、Related Work、Method、Experiments、Limitations、Conclusion（部分章節可合併）
   - 含簡短 AI usage statement：用了哪些工具、用在哪些部分、自己改了什麼
2. 實驗 repo：README、程式、scripts、configs，能重現論文中每一個數字
   - README 要讓陌生人照著做：環境、資料、重現主要結果（表格、圖）的確切指令
   - 固定並回報 random seed
3. AI 使用反思：怎麼用 AI、哪裡有幫助、哪裡不足
4. 5 分鐘 YouTube 影片：3 分鐘講論文做了什麼、發現什麼；2 分鐘講怎麼用 AI 工具完成
5. 加分 +10%：把論文或實驗流程包成 agent skills（例如文獻搜尋、圖表重產、引用檢查、結果稽核）

## 評分
| 項目 | 比重 | 重點 |
|---|---|---|
| 研究問題 | 30% | 不必改變世界，但要緊（tight） |
| 方法與工程 | 35% | 實驗是否合理、能回答研究問題；他人能否重現主要結果 |
| 論文品質與學術慣例 | 20% | 標準單欄 LaTeX、正式學術寫作、明確的 AI 邊界 |
| AI 使用 | 15% | AI 是否真的加速了工作、如何加速 |

## 工作規則
- 用繁體中文討論；論文以正式學術英文撰寫
- 範圍以 5 天做得完為準，先完成最小可行版本（one clear claim, one dataset, one baseline）
- 不可捏造文獻、數據或結果，不確定就標 [待查證]
- 論文數字只能來自 `results/`，假數據一律標 [MOCK]
- 固定並記錄 random seed
- 重要決定先給 Jay 選項與取捨，由 Jay 決定
- 每次工作結束更新 `ai-log.md`

## 協作分工
Jay 同時使用 Claude Project 與 Claude Code，兩邊共用本資料夾。

| 負責方 | 範圍 |
|---|---|
| Project | `docs/`、`paper/`（選題、文獻、實驗規格、論文寫作） |
| Claude Code | `src/`、`configs/`、`scripts/`、`results/`、`README.md`、`.gitignore`、git 操作 |

- 不修改對方負責的檔案；需要對方改動時，寫進 `docs/handoff.md`
- 唯一例外：論文圖檔由 Claude Code 的程式輸出到 `paper/figures/`
- `CLAUDE.md` 須先經 Jay 同意才能修改
- `ai-log.md` 兩邊都只能新增紀錄，不修改舊紀錄
- 實驗規格寫在 `docs/experiment-plan.md`，Claude Code 依此實作；要偏離規格必須先問 Jay

## 交接流程
- 開工前：先讀 `CLAUDE.md` 和 `docs/handoff.md`
- 收工前：更新 `docs/handoff.md`（完成了什麼、結果在哪個檔案、未解決的問題、下一步由誰做），並在 `ai-log.md` 新增一筆
