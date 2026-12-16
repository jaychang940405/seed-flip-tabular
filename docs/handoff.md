# 交接紀錄

> 開工前先讀 `CLAUDE.md` 與本檔。收工前在最上方新增一筆：完成了什麼、結果在哪個檔案、未解決的問題、下一步由誰做。

## 2026-12-16 23:50 — Project

**完成了什麼**
- `docs/experiment-plan.md` v1.1 經 Jay 確認並凍結：補上預先登記的假設 H1–H5（第 2 節）、MVP 與加做的界線（第 8 節）、推翻主張的條件（第 9 節）、全部圖表檔名（第 7 節）
- `paper/main.tex` 的圖檔名同步改為 `fig1_flip_vs_effect.pdf`

**結果在哪個檔案**
- `docs/experiment-plan.md`（**實作唯一依據**）

**未解決的問題**
- OpenML-CC18 suite ID 是否為 99 [待查證]
- XGBoost 確定性檢查待實作後回報
- `paper/main.tex` 尚未編譯

**下一步由誰做**
- **Claude Code**：
  1. `git init`＋首次 commit（不需要 GitHub remote，之後再設）
  2. .gitignore 加入 `~$*`
  3. 依 experiment-plan.md 第 8 節：先用 2 個資料集跑通整條流程，**跑完停下來回報**（實際選中的資料集、執行時間、XGBoost 確定性檢查、有無 ConvergenceWarning）
  4. 編譯 `paper/main.tex` 一次，只回報錯誤，不修改 paper/
- Project：檢查 2 個資料集的試跑結果是否合理，再放行跑完整 15 個

## 2026-12-16（深夜）— Project

**完成了什麼**
- 瀏覽 McElfresh et al. (2023) 全文：用 10 個 OpenML folds、報告跨 fold 標準差，未見量化單次結論翻轉率 → 本研究角度成立
- `paper/references.bib`：10 筆，全部從 arXiv bibtex 或 Crossref 查證
- `paper/main.tex`：Abstract、Introduction、Related Work、Method、Limitations、AI Usage Statement 初稿；Experiments 用 \mock{} 佔位（紅字 [MOCK]）

**結果在哪個檔案**
- `paper/main.tex`、`paper/references.bib`、`docs/literature.md`

**未解決的問題**
- main.tex 尚未編譯（Project 端沒有 LaTeX）
- Dietterich (1998)、Nadeau & Bengio (2003) 的具體主張尚未讀原文，論文中只做中性描述並留 TODO
- Method 中「XGBoost 預設為確定性」待 Claude Code 的確定性檢查證實

**下一步由誰做**
- Claude Code：編譯 `paper/main.tex` 一次並回報錯誤（只回報，不要改 paper/）；其餘同上一筆
- Project：等 2 個資料集的試跑結果，檢查合理性

## 2026-12-16（晚）— Project

**完成了什麼**
- Jay 確認加深題目：新增 RQ4（變異來源拆解）與 RQ5（常見比較流程錯判率）
- Jay 確認設計：sklearn MLP、OpenML-CC18 小資料集 15 個、accuracy 為主、預設超參數、XGBoost 不開子抽樣
- 完成實驗規格 `docs/experiment-plan.md` v1

**結果在哪個檔案**
- `docs/experiment-plan.md`（實作依據）、`docs/topic.md`

**未解決的問題**
- OpenML-CC18 suite ID 是否為 99 [待查證，請 Claude Code 實作時確認]
- McElfresh et al. (2023) 全文尚未讀

**下一步由誰做**
- **Claude Code**：`git init`＋首次 commit；依 `docs/experiment-plan.md` 第 9 節順序實作（先用 2 個資料集跑通）；在 .gitignore 加入 `~$*`；回報 XGBoost 確定性檢查結果、實際選中的資料集、總執行時間
- Project：讀 McElfresh 全文；開始寫 paper/main.tex 的 Introduction 與 Related Work（Experiments 先用 [MOCK]）

## 2026-12-16 — Project

**完成了什麼**
- Jay 選定題目 A：單一 random seed 是否會翻轉 XGBoost vs MLP 在小型表格資料上的比較結論
- 查證 6 篇相關文獻（arXiv 摘要層級），寫入 `docs/literature.md`
- 研究問題草案寫入 `docs/topic.md`

**結果在哪個檔案**
- `docs/topic.md`、`docs/literature.md`

**未解決的問題**
- 待 Jay 確認：MLP 實作（sklearn 或 PyTorch）、seed 數 R、資料集篩選條件、指標、是否做 RQ4（隨機性來源拆解）
- McElfresh et al. (2023) 是否已量化 seed 翻轉，需讀全文確認

**下一步由誰做**
- Project：Jay 確認設計後，寫 `docs/experiment-plan.md`
- Claude Code：先不用動，等 experiment-plan.md 完成；可順便在 .gitignore 加入 Office 暫存檔 `~$*`（Jay 開著 pptx 時會產生）

## 2026-12-15 — Project

**完成了什麼**
- 建立專案初始架構：CLAUDE.md、README.md、ai-log.md、.gitignore、docs/、paper/ 骨架與各資料夾的 .gitkeep
- 確認 arXiv 模板來源：投影片的 Overleaf 模板頁面寫明最新版在 https://github.com/kourgeorge/arxiv-style ，已將 `arxiv.sty` 放入 `paper/`
- 將 hw3.pptx 複製到 `docs/hw3.pptx`（原檔保留在根目錄）

**結果在哪個檔案**
- 作業要求整理：`CLAUDE.md`
- 論文骨架：`paper/main.tex`

**未解決的問題**
- 尚未選題（`docs/topic.md` 空白）
- `paper/main.tex` 尚未實際編譯驗證（建立環境沒有 LaTeX）
- 筆電記憶體大小未填

**下一步由誰做**
- Project：與 Jay 討論選題，填 `docs/topic.md`，再寫 `docs/experiment-plan.md`
- Claude Code：`git init`、首次 commit；編譯一次 `paper/main.tex` 確認骨架可編譯（references.bib 為空時 bibtex 會警告沒有引用，屬正常）
