# 交接紀錄

> 開工前先讀 `CLAUDE.md` 與本檔。收工前在最上方新增一筆：完成了什麼、結果在哪個檔案、未解決的問題、下一步由誰做。

## 2026-12-20（繳交前最後確認）— Claude Code

**完成了什麼**
- 影片已錄製：`HW3_seed-flip-tabular_video.mp4` 只在本機，已由 `.gitignore` 排除
- `docs/ai-reflection.md` 開頭的來源說明句已刪除（`03e0178`），沒有個人資訊
- 確認影片、`docs/ai-reflection.pdf`、`paper/figures/*.png` 都被忽略；`docs/video-script.md` 維持只在本機

**下一步由誰做**
- Jay：12/20 23:59 前繳交（註明影片不同意公開分享）

## 2026-12-20（.gitignore 排除影片）— Claude Code

**完成了什麼**
- `.gitignore` 加入 `*.mp4`、`*.mov`、`*.mkv`；影片只在本機，git 歷史中也沒有任何影片檔。依 Jay 指示 commit 並 push

**下一步由誰做**
- Jay：12/20 23:59 前繳交（註明影片不同意公開分享）

## 2026-12-20（反思刪除引言）— Claude Code

**完成了什麼**
- `docs/ai-reflection.md` 刪掉開頭的引言一行，其他內容不變；依 Jay 指示 commit 並 push
- 本機的 `docs/ai-reflection.pdf` 已是刪除後的版本，可直接繳交

**下一步由誰做**
- Jay：12/20 23:59 前繳交

## 2026-12-20（反思段落版 commit）— Claude Code

**完成了什麼**
- 檢查 Project 改成段落式的 `docs/ai-reflection.md`：與列點版相比事實沒有增減，沒有個人資訊、email、金鑰或未填欄位
- `.gitignore` 加入 `docs/ai-reflection.pdf` 與 `paper/figures/*.png`；`docs/video-script.md` 沒有加入 git，維持只在本機
- 依 Jay 指示先 commit，列出 git status 與 diff 摘要，Jay 同意後才 push

**下一步由誰做**
- Jay：錄影片、上傳 YouTube（不公開），12/20 23:59 前繳交

## 2026-12-20（反思改段落式、繳交準備）— Project

**完成了什麼**
- `docs/ai-reflection.md` 從「事實列點＋我的看法」改成段落式，內容與語氣不變，沒有新增或刪除事實
- 產生繳交用的 `docs/ai-reflection.pdf`（3 頁），只用來上傳，不進 repo
- `docs/video-script.md` 改成口語逐字稿（只念 🎤 段落），Jay 已自行微調開場一句
- Canva 簡報加上一致的設計與完整題目（不在 repo 內）

**結果在哪個檔案**
- `docs/ai-reflection.md`、`docs/ai-reflection.pdf`、`docs/video-script.md`

**未解決的問題**
- `paper/figures/` 多了兩張 PNG（fig1、fig2，內容與 PDF 版圖相同，是做簡報用的），論文沒有用到

**下一步由誰做**
- Claude Code：commit `docs/ai-reflection.md`、`docs/handoff.md`、`ai-log.md` 並 push；`docs/ai-reflection.pdf` 與 `paper/figures/*.png` 不要 add（可加進 .gitignore）；`docs/video-script.md` 維持只在本機
- Jay：錄影片、上傳 YouTube（不公開），12/20 23:59 前繳交

## 2026-12-20（反思加入 agent skills 後 push）— Claude Code

**完成了什麼**
- 檢查 Project 更新的 `docs/ai-reflection.md`（第 1、5 節加入 agent skills）：沒有個人資訊、email、金鑰或未填欄位，skills 的描述與實際一致
- 依 Jay 指示 commit 並一般 push 到 origin main

**未解決的問題**
- 論文的 AI Usage Statement 沒有提到 skills；若要加，需重新編譯 `paper/main.pdf`

**下一步由誰做**
- Jay：決定論文是否提到 skills；錄影片並繳交（12/20 23:59 截止，註明不同意公開分享）

## 2026-12-20（修正 DOI 檢查誤報並 push）— Claude Code

**完成了什麼**
- `check_citations.py` 的 DOI 檢查改查 `https://doi.org/api/handles/<DOI>`，`responseCode` 為 1 才算通過，不再連到出版社網站；`SKILL.md` 與 README 的說明同步更新
- 重跑 `--online`：10 筆文獻全過（8 個 arXiv 標題、3 個 DOI），0 problem；反向測試 2 個假 DOI 都判為失敗
- 依 Jay 指示連同 `f9caa99` 一般 push 到 origin main

**未解決的問題**
- DOI 檢查只確認已登記，不比對標題；`dietterich1998tests` 與 `nadeau2003inference` 沒有 arXiv 編號，這次另外用 Crossref 查過標題與作者，都正確
- `reproduce-results/SKILL.md` 寫約 10 秒，本機實測約 30 秒

**下一步由誰做**
- Jay：決定論文與反思是否提到 skills；錄影片並繳交（12/20 23:59 截止）

## 2026-12-20（agent skills 安裝與本機測試）— Claude Code

**完成了什麼**
- 三個 skill 從 `docs/skills-draft/` 搬到 `.claude/skills/`（內容未改，雜湊比對一致），草稿資料夾已刪除；`.gitignore` 沒有擋到
- 在 Jay 的筆電（Windows、`.venv`）測試：
  - `audit.py`：40/40 OK，0 problem
  - `verify_reproduction.py`：22 個資料檔全部一致、3 張圖重新產生，0 problem（約 30 秒）
  - `check_citations.py`：離線 0 problem
  - `check_citations.py --online`：8 個 arXiv 標題全部相符；3 個 DOI 中 2 個回 403（`chen2016xgboost`、`dietterich1998tests`），結束代碼 1
- 403 是誤報：doi.org 登記系統有這兩個 DOI，Crossref 的標題與作者也正確，是 ACM 與 MIT Press 網站拒絕自動連線
- README 新增「Agent skills」一節與目錄結構，並註明上述限制

**未解決的問題**
- `--online` 的 403 誤報尚未修，腳本維持 Project 原稿。建議改查 `https://doi.org/api/handles/<DOI>`，不受出版社網站影響，等 Jay 決定
- `reproduce-results/SKILL.md` 寫約 10 秒，本機實測約 30 秒

**下一步由誰做**
- Jay：看過 commit 後同意 push；決定是否修 403 誤報、論文與反思是否提到 skills

## 2026-12-20 17:40 — Project

**完成了什麼**
- 依 Jay 指示做加分項 agent skills，共 3 個，草稿放在 `docs/skills-draft/`（遠端工具不允許寫入 `.claude/`）：
  - `audit-paper-numbers`：`audit.py` + `claims.json`（40 個論文數字對應 `results/` 的來源），另掃 [MOCK]/TODO/??/[待查證]
  - `reproduce-results`：`verify_reproduction.py` 在暫存資料夾重跑 `analyze.py`、`robustness.py`，逐格比對 `results/` 的 22 個 CSV/JSON（rtol 1e-9），不寫入 `results/`
  - `check-citations`：`check_citations.py` 比對 `\cite` 與 `references.bib`；`--online` 檢查 DOI 與 arXiv 標題
- 已在 Linux（Python 3.11、requirements.txt 的版本）測過：audit 40/40 OK、0 placeholder；reproduction 22 個檔案全部一致（Windows 產生的結果在 Linux 完全重現）；citations 離線 0 問題。故意改錯一個數字與加 [MOCK] 時 audit 會報錯（反向測試通過）
- `--online` 在我的環境連不到 doi.org/arxiv.org，**尚未測過**

**下一步由誰做**
- Claude Code：
  1. 把 `docs/skills-draft/` 底下三個資料夾整個搬到 `.claude/skills/`（腳本用相對路徑找 repo 根目錄，必須放在 `.claude/skills/<name>/` 才對），然後刪除 `docs/skills-draft/`
  2. 在 Jay 的筆電用 `.venv` 跑三個腳本（含 `check_citations.py --online`），回報結果；有失敗先回報，不要改 `results/` 或論文
  3. README 新增「Agent skills」一節：三個 skill 的用途與指令；目錄結構補上 `.claude/skills/`
  4. 確認 `.gitignore` 沒有擋到 `.claude/`，commit 並一般 push（等 Jay 同意）
- Jay：論文 AI Usage Statement 與反思是否要提到 skills，由 Jay 決定

## 2026-12-20（反思定稿、CLAUDE.md 加回 repo）— Claude Code

**完成了什麼**
- commit Project 完成的 `docs/ai-reflection.md` 定稿與 `ai-log.md` 補填
- `CLAUDE.md` 已移除個人背景（Jay 同意），用一般 commit 加回 repo；README 目錄結構補回，歷史沒有再改寫
- `.gitignore`：移除 `CLAUDE.md`、加入 `.history/`（VS Code Local History 的草稿），`AGENTS.md` 仍忽略
- 檢查過 `CLAUDE.md`、反思、`ai-log.md`：沒有系級、GPU 型號等個人背景，也沒有 email、金鑰
- `ai-log.md` 的例外修改範圍：填 24 格 [待填]，另改寫 5 格原有內容（Jay 同意保留）；之後仍只能新增

**未解決的問題**
- GitHub 仍保留改寫歷史前的舊 commit，含個人背景的舊版 `CLAUDE.md` 用舊網址可能還打得開；要徹底清除需由 Jay 聯絡 GitHub Support
- `docs/video-script.md` 沒有加入 git；其中「兩個模型都用預設超參數」不精確，MLP 的 `max_iter` 是 1000

**下一步由誰做**
- Jay：錄影片並繳交（12/20 23:59 截止，註明不同意公開分享）

## 2026-12-19（force push 完成）— Claude Code

**完成了什麼**
- 經 Jay 同意，用 `--force-with-lease` 把改寫後的 `main` 推到 GitHub（`1226fec`）；遠端 `main` 與其歷史都沒有 `CLAUDE.md`，本機檔案不變

**未解決的問題**
- GitHub 仍保留改寫前的 commit，知道舊 hash 的人還能開啟舊檔；要徹底清除需由 Jay 聯絡 GitHub Support
- `docs/ai-reflection.md` 的「我的看法」等欄位待 Jay 撰寫

**下一步由誰做**
- Jay：完成 AI 反思、錄影片；Claude Code：反思完成後 commit 並 push（等 Jay 指示）

## 2026-12-19（從 git 移除 CLAUDE.md）— Claude Code

**完成了什麼**
- 依 Jay 指示改寫 `main` 的全部 18 個 commit，歷史中不再有 `CLAUDE.md`；其他檔案、作者、日期、訊息都沒變
- 本機的 `CLAUDE.md` 保留且內容不變，**兩邊開工前仍要讀它**；備份在 repo 上一層的 `CLAUDE.md.hw3-backup`
- `.gitignore` 加入 `CLAUDE.md`、`AGENTS.md`；README 目錄結構不再列 `CLAUDE.md`

**新舊 hash 對照**（本檔較早紀錄中的 hash 都是舊的）

| 舊 | 新 |
|---|---|
| `e3179ea` | `26bbb2b` |
| `094ce61` | `ecf3fd4` |
| `27a35b7` | `cf8a7bf` |
| `d75537a` | `a08e09e` |
| `dfc2327` | `84f177e` |
| `6f0f53b` | `93600dc` |
| `0b8a51d` | `2e14e90` |
| `768af42` | `b4377f7` |
| `ae3cf6d` | `513552f` |
| `4f651e2` | `decfcea` |
| `31c321a` | `7b4621f` |
| `b7837ad` | `0420c48` |
| `c504682` | `fba87dc` |
| `de7378a` | `457e2d2` |
| `a35b73b` | `83e4239` |
| `d9f78b7` | `7ed0e4d` |
| `f63e934` | `df0e4e4` |
| `03a4d1f` | `c6326d9` |

**未解決的問題**
- force push 需 Jay 同意後才執行

**下一步由誰做**
- Jay：確認後同意 force push；Claude Code：用 `--force-with-lease` 推送並核對遠端

## 2026-12-19 20:40 — Claude Code

**完成了什麼**
- 檢查 20:33 編譯的 `paper/main.pdf`（8 頁），全部通過：由最新 `main.tex` 編譯、Fig 1–3 都是最新版、沒有 TODO 或佔位文字、沒有未解析的引用、數字與 `results/` 一致（含改寫後新增的 28/450 未收斂與 10–15 次）
- 依 Jay 指示 commit 並 push：`main.tex`、`main.pdf`、`docs/ai-reflection.md`、`docs/review-codex.md`、`docs/rewrite-draft.md`

**未解決的問題**
- `docs/ai-reflection.md` 的「我的看法」、第 4 節的「改寫論文段落：[待填]」、第 5 節待 Jay 撰寫；第 1 節的工具還沒列 Codex（論文的 AI Usage Statement 已列）
- `docs/video-script.md` 不在上一筆的 commit 清單內，沒有加入 git；其中「兩個模型都用預設超參數」不精確，MLP 的 `max_iter` 是 1000

**下一步由誰做**
- Jay：完成 AI 反思、錄影片；決定 `video-script.md` 是否公開
- Claude Code：反思完成後 commit 並 push（等 Jay 指示）

## 2026-12-19 20:35 — Project

**完成了什麼**
- 將 Codex 的改寫（`docs/rewrite-draft.md`，Jay 從 `docs/review-codex.md` 挑選套用的建議）放入 `paper/main.tex`：Introduction、Limitations 採用改寫稿；Conclusion 依 Jay 同意精簡（E1 數字縮為一句、補回 P3 2.8%）
- AI Usage Statement：Tools 加入 Codex；寫明 Jay 挑選 Codex 建議；最後一個 TODO 已移除
- 已核對改寫稿所有數字與正文一致

**下一步由誰做**
- Jay：Overleaf 重新上傳 `main.tex`、編譯，存 `paper/main.pdf`；填 `docs/ai-reflection.md` 的「我的看法」
- Claude Code：PDF 更新後檢查並 commit；`docs/review-codex.md`、`docs/rewrite-draft.md`、`docs/ai-reflection.md` 一併 commit；push 等 Jay 指示

## 2026-12-19（第二次檢查 main.pdf）— Claude Code

**完成了什麼**
- 檢查 17:54 重新編譯的 `paper/main.pdf`（8 頁）：Fig 1–3 內嵌的都是 git 最新版，Fig 2 已修正；P2/P3、P1−P3、robustness 數字正確；沒有未解析的引用；編譯時間晚於目前的 `main.tex`
- 已 commit 到本機，**尚未 push**：唯一沒通過的檢查是下面的 TODO，等 Jay 決定

**未解決的問題**
- PDF 第 7 頁的 AI Usage Statement 仍印出 [TODO]（`main.tex` 第 237 行），繳交前必須補上並重新編譯

**下一步由誰做**
- Jay：決定先 push 這版，還是補完 AI Usage Statement 再一起 push
- Project：把確認過的 AI Usage Statement 寫進 `main.tex`

## 2026-12-19（加入 main.pdf）— Claude Code

**完成了什麼**
- 將 Jay 重新編譯的 `paper/main.pdf`（8 頁）加入 git，依 Jay 指示 push `main`
- 檢查過 PDF 文字：P2/P3、P1−P3、robustness 小節都是最新數字，沒有未解析的引用

**未解決的問題**
- **PDF 裡的 Fig 2 是舊版（平手修正前）**，push 後才發現：Overleaf 上的 `figures/fig2_agreement_vs_k.pdf` 沒有更新。要先上傳本機的新檔再編譯。Fig 1、Fig 3 是最新版
- `main.tex` 在這份 PDF 編譯後又改過（加入 `\hypersetup`），也需要重新編譯
- PDF 第 7 頁的 AI Usage Statement 仍印出 [TODO]（`main.tex` 第 237 行），繳交前必須補上並重新編譯

**下一步由誰做**
- Jay／Project：補 AI Usage Statement；Jay：重新編譯 `paper/main.pdf`
- Claude Code：commit 並 push 最終版（等 Jay 指示）

## 2026-12-19（論文更新後 push）— Claude Code

**完成了什麼**
- 用 `results/` 核對 `main.tex` 中與平手修正、R1 有關的數字：14/14 項一致
- Fig 2 圖例移到圖下方，灰線不再穿過文字（數據沒變）
- 依 Jay 指示 commit 並 push `main`，公開版的論文、程式、結果現在一致

**未解決的問題**
- `paper/main.tex` 的 AI Usage Statement 還有 1 個 TODO（第 237 行）
- `paper/main.pdf` 仍是 12/17 的舊版，沒有加入 git；Overleaf 重新編譯時要一併上傳新的 `paper/figures/fig2_agreement_vs_k.pdf`
- `AGENTS.md` 依 Jay 先前指示不加

**下一步由誰做**
- Jay：提供 AI Usage Statement 內容、重新編譯並存 `paper/main.pdf`
- Claude Code：PDF 更新後 commit 並 push（等 Jay 指示）

## 2026-12-19 17:45 — Project

**完成了什麼**
- 獨立重算 R1（balanced accuracy）：可區分 11 個、平均翻轉率 13.9%，與 Claude Code 一致
- `paper/main.tex`：依平手修正更新 P2/P3、P1−P3（9.0）、Abstract、附錄數字；Method 註明平手容許誤差 1e-9；新增「Robustness to the metric (not pre-registered)」小節與 Table（tab:robust），註明 mfeat 4 個資料集兩指標相同、只有 7 個提供獨立證據
- `docs/experiment-plan.md` 變更紀錄補上平手修正

**未解決的問題**
- AI Usage Statement 的 TODO（待 Jay 提供內容）
- Fig 2 圖例被灰線穿過（可選，Claude Code）

**下一步由誰做**
- Jay：Overleaf 重新編譯並存 `main.pdf`；決定何時 push
- Claude Code：commit `paper/main.tex`、docs、ai-log；（可選）Fig 2 圖例移到圖下方；push 等 Jay 指示

## 2026-12-19（平手修正）— Claude Code

**完成了什麼**
- Jay 同意修正平手判定：`configs/experiment.yaml` 的 `tie_tol` 改成 `1.0e-9`，重新產生主結果和 R1（沒有重跑訓練）
- 驗證：accuracy 版改用整數精確運算重算，一致率、平手率、P1–P3 全部與新結果**完全相同**。容許誤差也不會誤判：被當成平手的 |平均差| 最大約 1e-16，非平手的最小約 6e-6
- 已 commit，**尚未 push**（Jay 指示先不要 push）

**論文要改的數字**（`paper/main.tex`，Project 負責）

| 位置 | 量 | 舊 | 新 |
|---|---|---|---|
| 第 43、169 行 | P3 錯判率 | 3.0% | **2.8%** |
| 第 181 行（流程表 P2） | 錯判／答對／無勝者 | 5.6／93.5／0.9% | **5.2／93.1／1.7%** |
| 第 182 行（流程表 P3） | 錯判／答對／無勝者 | 3.0／96.9／0.1% | **2.8／96.6／0.6%** |
| 第 199 行 | P1 − P3 | 8.7 個百分點 | **9.0 個百分點** |
| Figure 2 | 個別曲線 | — | 已重新產生；中位數線不變 |

**R1 要改的數字**（上一筆 R1 表格中的 H5 以這裡為準；`table6_robustness.csv` 已更新）

| 量 | accuracy 舊 → 新 | balanced accuracy 舊 → 新 |
|---|---|---|
| P2 錯判率 | 5.63% → 5.23% | 6.45% → 6.25% |
| P3 錯判率 | 3.03% → 2.78% | 3.41% → 3.31% |
| P1 − P3 | 8.73 → 8.97 個百分點 | 10.56 → 10.66 個百分點 |
| 全部 15 個：P2 錯判率 | 10.99% → 10.45% | 15.54% → 15.37% |
| 全部 15 個：P3 錯判率 | 8.61% → 8.18% | 12.75% → 12.65% |
| 全部 15 個：P1 − P3 | 7.89 → 8.32 個百分點 | 8.71 → 8.81 個百分點 |

**沒有改變**：Table 1、Table 2（最小 k）、Table 3、Table 5、Fig 1、Fig 3、P1、P4、H1–H4 的所有數字、一致率中位數曲線；勝者與可區分判定；五個假設的結論。R1 也一樣

**未解決的問題**
- 兩個試跑資料夾（`pilot_v1.1/`、`pilot_v1.2/`）沒有重新產生，裡面的 table4 和一致率仍是舊算法。論文只引用 `pilot_v1.1/raw_runs.csv` 的 53/60，不受影響
- Fig 2 有一條不可區分資料集的灰線穿過圖例文字（原本就有），需要的話可把圖例移到圖下方

**下一步由誰做**
- Project：照上表更新 `main.tex`，並寫 robustness 小節
- Jay：論文更新後決定何時 push（本機目前領先遠端，遠端仍是修正前的數字）

**完整清單：CSV 中所有改變的數字**（`*` 為不可區分資料集；`summary.json` 改變的只有上面的 P2、P3、P1 − P3）

**主結果：`results/table4_protocols.csv`**（%，舊 → 新）

| 範圍 | 流程 | 錯判率 | 答對率 | 無勝者率 |
|---|---|---|---|---|
| 可區分（12） | P2 | 5.63 → 5.23 | 93.48 → 93.06 | 0.89 → 1.71 |
| 可區分（12） | P3 | 3.03 → 2.78 | 96.86 → 96.61 | 0.12 → 0.61 |
| 全部（15） | P2 | 10.99 → 10.45 | 87.13 → 86.26 | 1.88 → 3.29 |
| 全部（15） | P3 | 8.61 → 8.18 | 90.73 → 89.75 | 0.66 → 2.07 |

**主結果：`results/table4_protocols_by_dataset.csv`**（%，舊 → 新）

| 資料集 | 流程 | 錯判率 | 答對率 | 無勝者率 |
|---|---|---|---|---|
| kr-vs-kp * | P2 | 不變 | 64.20 → 58.80 | 9.10 → 14.50 |
| kr-vs-kp * | P3 | 不變 | 72.70 → 64.50 | 2.70 → 10.90 |
| mfeat-fourier | P2 | 不變 | 79.60 → 78.30 | 0.00 → 1.30 |
| mfeat-fourier | P3 | 不變 | 88.40 → 87.40 | 0.00 → 1.00 |
| breast-w * | P2 | 42.30 → 39.40 | 51.70 → 49.90 | 6.00 → 10.70 |
| breast-w * | P3 | 43.40 → 40.40 | 52.20 → 49.20 | 4.40 → 10.40 |
| mfeat-karhunen | P2 | 不變 | 94.80 → 94.70 | 0.90 → 1.00 |
| mfeat-karhunen | P3 | 1.10 → 1.00 | 98.90 → 98.80 | 0.00 → 0.20 |
| cmc * | P2 | 28.30 → 27.80 | 69.30 → 68.50 | 2.40 → 3.70 |
| cmc * | P3 | 24.80 → 24.30 | 73.80 → 73.20 | 1.40 → 2.50 |
| credit-approval | P2 | 23.80 → 22.50 | 72.80 → 72.10 | 3.40 → 5.40 |
| credit-approval | P3 | 16.30 → 14.60 | 82.90 → 82.50 | 0.80 → 2.90 |
| credit-g | P2 | 不變 | 92.00 → 91.60 | 1.60 → 2.00 |
| credit-g | P3 | 不變 | 97.10 → 96.80 | 0.20 → 0.50 |
| diabetes | P2 | 不變 | 92.20 → 89.60 | 1.80 → 4.40 |
| diabetes | P3 | 不變 | 97.30 → 96.10 | 0.10 → 1.30 |
| tic-tac-toe | P2 | 5.80 → 2.40 | 不變 | 2.50 → 5.90 |
| tic-tac-toe | P3 | 1.80 → 0.70 | 不變 | 0.30 → 1.40 |

**主結果：`results/agreement_curves.csv`**（%，舊 → 新）

| 資料集 | k | 一致率 | 平手率 |
|---|---|---|---|
| kr-vs-kp * | 2 | 56.40 → 51.70 | 15.50 → 20.20 |
| kr-vs-kp * | 3 | 66.70 → 61.60 | 8.40 → 13.50 |
| kr-vs-kp * | 5 | 73.60 → 65.00 | 2.90 → 11.50 |
| kr-vs-kp * | 10 | 83.80 → 77.40 | 0.10 → 6.50 |
| kr-vs-kp * | 15 | 92.50 → 88.00 | 0.00 → 4.50 |
| mfeat-fourier | 2 | 73.90 → 73.30 | 1.50 → 2.10 |
| mfeat-fourier | 3 | 80.10 → 78.50 | 0.10 → 1.70 |
| mfeat-fourier | 5 | 88.60 → 87.10 | 0.00 → 1.50 |
| mfeat-fourier | 10 | 96.20 → 95.90 | 0.00 → 0.30 |
| mfeat-fourier | 15 | 99.10 → 99.00 | 0.00 → 0.10 |
| breast-w * | 2 | 47.90 → 43.50 | 10.70 → 19.00 |
| breast-w * | 3 | 49.60 → 46.20 | 5.50 → 11.80 |
| breast-w * | 5 | 53.80 → 49.90 | 3.00 → 9.10 |
| breast-w * | 10 | 54.30 → 50.90 | 2.70 → 9.10 |
| breast-w * | 15 | 59.50 → 56.70 | 1.60 → 6.20 |
| cmc * | 3 | 65.90 → 65.40 | 1.80 → 2.90 |
| cmc * | 5 | 72.60 → 71.90 | 1.00 → 2.10 |
| cmc * | 10 | 81.70 → 80.70 | 0.30 → 1.50 |
| cmc * | 15 | 91.60 → 91.40 | 0.20 → 0.40 |
| credit-approval | 2 | 67.10 → 65.90 | 5.40 → 7.60 |
| credit-approval | 3 | 74.80 → 74.00 | 2.60 → 5.00 |
| credit-approval | 5 | 83.80 → 83.30 | 1.40 → 3.50 |
| credit-approval | 10 | 93.80 → 93.40 | 0.40 → 1.10 |
| credit-approval | 15 | 不變 | 0.00 → 0.10 |
| credit-g | 2 | 84.60 → 84.30 | 2.90 → 3.20 |
| credit-g | 3 | 92.70 → 92.40 | 1.00 → 1.30 |
| credit-g | 5 | 98.00 → 97.70 | 0.30 → 0.60 |
| diabetes | 2 | 85.10 → 82.80 | 3.10 → 5.40 |
| diabetes | 3 | 92.70 → 91.00 | 1.20 → 2.90 |
| diabetes | 5 | 97.40 → 96.70 | 0.30 → 1.00 |
| diabetes | 10 | 100.00 → 99.90 | 0.00 → 0.10 |
| tic-tac-toe | 2 | 不變 | 8.20 → 12.30 |
| tic-tac-toe | 3 | 不變 | 2.50 → 6.90 |
| tic-tac-toe | 5 | 不變 | 0.40 → 1.80 |
| tic-tac-toe | 10 | 不變 | 0.00 → 0.20 |

**R1（balanced accuracy）：`results/robustness_balacc/table4_protocols.csv`**（%，舊 → 新）

| 範圍 | 流程 | 錯判率 | 答對率 | 無勝者率 |
|---|---|---|---|---|
| 可區分（11） | P2 | 6.45 → 6.25 | 93.36 → 93.25 | 0.18 → 0.50 |
| 可區分（11） | P3 | 3.41 → 3.31 | 96.57 → 96.54 | 0.02 → 0.15 |
| 全部（15） | P2 | 15.54 → 15.37 | 84.05 → 83.91 | 0.41 → 0.73 |
| 全部（15） | P3 | 12.75 → 12.65 | 87.07 → 87.01 | 0.19 → 0.34 |

**R1（balanced accuracy）：`results/robustness_balacc/table4_protocols_by_dataset.csv`**（%，舊 → 新）

| 資料集 | 流程 | 錯判率 | 答對率 | 無勝者率 |
|---|---|---|---|---|
| kr-vs-kp * | P3 | 不變 | 65.70 → 65.60 | 2.30 → 2.40 |
| mfeat-fourier | P2 | 21.60 → 20.40 | 不變 | 0.10 → 1.30 |
| mfeat-fourier | P3 | 12.60 → 11.60 | 不變 | 0.00 → 1.00 |
| breast-w * | P2 | 49.80 → 49.50 | 48.80 → 47.90 | 1.40 → 2.60 |
| breast-w * | P3 | 47.30 → 47.00 | 52.40 → 52.00 | 0.30 → 1.00 |
| mfeat-karhunen | P2 | 5.00 → 4.30 | 94.80 → 94.70 | 0.20 → 1.00 |
| mfeat-karhunen | P3 | 1.10 → 1.00 | 98.90 → 98.80 | 0.00 → 0.20 |
| credit-approval | P2 | 17.40 → 17.30 | 不變 | 0.10 → 0.20 |
| credit-g | P2 | 22.30 → 22.00 | 77.60 → 77.50 | 0.10 → 0.50 |
| tic-tac-toe | P2 | 不變 | 95.30 → 94.30 | 1.50 → 2.50 |
| tic-tac-toe | P3 | 不變 | 99.10 → 98.80 | 0.10 → 0.40 |

**R1（balanced accuracy）：`results/robustness_balacc/agreement_curves.csv`**（%，舊 → 新）

| 資料集 | k | 一致率 | 平手率 |
|---|---|---|---|
| kr-vs-kp * | 5 | 66.90 → 66.80 | 1.70 → 1.80 |
| mfeat-fourier | 2 | 不變 | 1.10 → 2.10 |
| mfeat-fourier | 3 | 不變 | 0.30 → 1.70 |
| mfeat-fourier | 5 | 不變 | 0.10 → 1.50 |
| mfeat-fourier | 10 | 不變 | 0.00 → 0.30 |
| mfeat-fourier | 15 | 不變 | 0.00 → 0.10 |
| breast-w * | 2 | 49.40 → 45.60 | 5.40 → 11.30 |
| breast-w * | 3 | 53.70 → 52.60 | 0.70 → 2.30 |
| breast-w * | 5 | 54.80 → 54.50 | 0.10 → 0.50 |
| breast-w * | 10 | 58.70 → 58.60 | 0.00 → 0.20 |
| mfeat-karhunen | 2 | 不變 | 1.90 → 2.30 |
| mfeat-karhunen | 3 | 94.70 → 94.50 | 0.40 → 0.90 |
| mfeat-karhunen | 5 | 99.30 → 99.20 | 0.20 → 0.40 |
| credit-approval | 2 | 不變 | 0.50 → 0.80 |
| credit-approval | 3 | 不變 | 0.30 → 0.50 |
| credit-g | 3 | 不變 | 0.20 → 0.70 |
| credit-g | 5 | 不變 | 0.10 → 0.40 |
| credit-g | 10 | 不變 | 0.00 → 0.10 |
| diabetes * | 10 | 79.30 → 79.20 | 0.00 → 0.10 |
| tic-tac-toe | 3 | 94.10 → 92.40 | 0.90 → 2.60 |

## 2026-12-19（R1）— Claude Code

**完成了什麼**
- 依 v1.4 第 14 節完成 R1（balanced accuracy），沒有重跑訓練；主結果的所有檔案都沒變
- 計算表格的程式移到 `src/seedflip/report.py`，主結果和 R1 共用同一套；新增 `scripts/robustness.py`
- R1 的翻轉率、平手率、d、ρ、eta² 另寫程式獨立重算，結果一致
- 已 commit，**尚未 push**

**R1 結果**（可區分資料集；accuracy → balanced accuracy）

| 量 | accuracy | balanced accuracy |
|---|---|---|
| 可區分資料集數 | 12/15 | 11/15 |
| H1 平均翻轉率（平均平手率） | 11.7%（5.6%） | 13.9%（0.6%） |
| H2 Spearman ρ [95% CI] | −0.94 [−0.99, −0.78] | −0.94 [−0.99, −0.75] |
| H3 \|d\| < 1 且需要 k ≥ 5 | 6/6 | 5/5 |
| H4 eta² 切分／模型／殘差 | 0.825／0.038／0.137 | 0.847／0.035／0.117 |
| H5 錯判率 P1／P2／P3／P4 | 11.75／5.63／3.03／0.12% | 13.97／6.45／3.41／0.08% |
| H5 P1 − P3 | 8.7 個百分點 | 10.6 個百分點 |
| P4 無結論率 | 45.3% | 43.5% |

- **勝者改變**：breast-w（XGB → MLP），兩種指標下都是不可區分，不影響主結果
- **可區分判定改變**：diabetes（可區分 → 不可區分），勝者仍是 MLP
- 五個假設的方向都與 accuracy 版相同，也都仍達到第 2 節的門檻
- **解讀時請注意**：4 個 mfeat 資料集各類樣本數相同，balanced accuracy 和 accuracy 完全相等，R1 對它們沒有提供新證據；11 個可區分資料集中只有 7 個是真正的檢驗

**結果在哪個檔案**
- `results/table6_robustness.csv`（論文用）
- `results/robustness_balacc/`：table1–4、`summary.json`、`table6_robustness_all.csv`（全部 15 個）、`verdict_comparison.csv`（逐資料集比較）

**未解決的問題：主結果有一個平手判定的 bug（需要 Jay 決定）**
- 原因：k > 1 時，有些抽樣的平均差應該剛好是 0，但浮點誤差使它變成約 ±1e-18，沒有依規格算成平手。這是 Claude Code 先前程式的錯
- 修正後會變的主結果：P2 錯判率 5.63% → 5.23%，**P3 3.03% → 2.78%**，**P1 − P3 8.7 → 9.0 個百分點**；一致率曲線在可區分資料集最多差 0.023（中位數曲線不變）
- 不變：Table 1、Table 2（最小 k）、Table 3、Table 5、P1、P4、H1–H4，所有結論
- R1 也有同樣影響：P2 6.45% → 6.25%，P3 3.41% → 3.31%，P1 − P3 10.6 → 10.7
- 論文受影響處：`main.tex` 第 43、169 行的 3.0%（→ 2.8%）、第 199 行的 8.7（→ 9.0），以及引用 P2、P3 的表格
- 目前兩欄都用舊算法，可以互相比較。修正方法：`configs/experiment.yaml` 的 `tie_tol` 改成 `1.0e-9`，重跑 `analyze.py` 和 `robustness.py`（不需重新訓練）

**下一步由誰做**
- Jay：決定是否修正平手判定、是否 push
- Project：寫 robustness 小節；若修正，同步更新上述數字

## 2026-12-19 17:30 — Project

**完成了什麼**
- Jay 決定加入穩健性檢查 R1（balanced accuracy），規格 `docs/experiment-plan.md` **v1.4 第 14 節**已經 Jay 確認
- `paper/main.tex` 已填入 repo 網址

**下一步由誰做**
- **Claude Code**：
  1. 依第 14 節實作 R1：只讀 `raw_runs.csv` 的 `balanced_accuracy`，**不重跑訓練**，不覆蓋主結果檔案
  2. 輸出 `results/robustness_balacc/` 與 `results/table6_robustness.csv`；README 對照表加入
  3. commit（是否 push 先問 Jay）；回報第 14 節列出的所有量，以及勝者或可區分判定有改變的資料集
- Project：依第 14 節的解讀規則寫論文的 robustness 小節

## 2026-12-19（push）— Claude Code

**完成了什麼**
- README 標題改成論文標題
- Jay 同意後，將 `main` push 到 https://github.com/jaychang940405/seed-flip-tabular （公開）；`main.tex` 作者欄信箱由 Jay 決定保留
- 已公開，之後不要再改寫 `main` 的歷史

**未解決的問題**
- `paper/main.tex` 的 AI Usage Statement 還有 1 個 TODO
- `paper/main.pdf` 需用最新 `main.tex` 重新編譯後再加入 git

**下一步由誰做**
- Project：補 AI Usage Statement；Jay：重新編譯 PDF
- Claude Code：PDF 更新後 commit 並 push（需 Jay 指示）

## 2026-12-19 17:25 — Claude Code

**完成了什麼**
- 設定 `origin` = https://github.com/jaychang940405/seed-flip-tabular （遠端目前是空的，**尚未 push**，等 Jay 同意）
- 依 Jay 指示，把 `main` 全部 commit 的 author／committer email 改成 GitHub noreply（只設本 repo，global 未改）；檔案內容、日期、訊息都沒變
- 檢查過全部歷史：沒有 data/ 大檔、.venv、pptx、金鑰

**commit hash 對照**（本檔較舊的紀錄仍寫舊 hash，以下表為準）

| 舊 | 新 |
|---|---|
| `8a4ffa1`（更早已 amend 成 `5092e8a`） | `e3179ea` |
| `5092e8a` | `e3179ea` |
| `3ce8f9c` | `094ce61` |
| `f6da25b` | `27a35b7` |
| `8f1395d` | `d75537a` |
| `e39f626` | `dfc2327` |
| `d43c031` | `6f0f53b` |

**未解決的問題**
- `paper/main.tex` 作者欄寫的是 Jay 的個人信箱，push 後會公開；要不要改由 Jay 決定
- `paper/main.tex` 還有 1 個 TODO：AI Usage Statement（repo 網址已填）
- `paper/main.pdf` 比 `main.tex` 舊，重新編譯後再加入 git；`AGENTS.md` 依 Jay 指示不加
- README 標題仍是 [待填]

**下一步由誰做**
- Jay：決定作者欄信箱，同意後由 Claude Code push `main`
- Project：填 AI Usage Statement 的 TODO

## 2026-12-17 00:45 — Project

**完成了什麼**
- 從 `table5_normal_approx.csv` 核對 E1 的 MAE、Pearson r、區間寬度，與 `summary.json` 一致
- `paper/main.tex`：Experiments 新增「Exploratory: predicting the flip rate (not pre-registered)」小節與 Figure 3；Abstract、Conclusion 各加一句並標明為探索性。論文中不另設 Table 5（數字已在正文）

**結果在哪個檔案**
- `paper/main.tex`

**未解決的問題**
- Overleaf 編譯與版面檢查（Jay）
- 附錄（全部 15 個資料集版本）、AI Usage Statement 細節待寫
- Fig 3 在 x≈0 附近有點重疊，暫不處理

**下一步由誰做**
- Jay：Overleaf 編譯、通讀
- Project：附錄、AI Usage Statement、修稿
- Claude Code：目前無待辦

## 2026-12-17 01:05 — Claude Code

**完成了什麼**（依上一筆 Project 的 1–3 步）
1. 依 v1.3 第 13 節實作 E1a、E1b（只做分析，沒有重跑訓練）：`src/seedflip/analysis.py` 的 `normal_approx_table`／`normal_approx_summary`，`plots.py` 的 `fig_normal_approx`
2. Fig 1：balance-scale 與 splice 兩點重疊，加了一個「balance-scale & splice」標籤和指引線，數據沒有改
3. 已 commit；Table 1–4 的 csv 重新產生後內容完全相同，`summary.json` 只多了 `exploratory_E1`

**E1 結果（主結果：可區分的 12 個資料集）**
- E1a，p̂₃₀ = Φ(−|d|)：MAE **0.024**（最大誤差 0.077），Pearson r **0.980**
- E1b，5 次估計的 p̂₅ 中位數：MAE **0.027**（最大誤差 0.074），Pearson r **0.978**
- E1b 的 p̂₅ 分位數範圍：10% 分位數介於 0.000–0.140，90% 分位數介於 0.004–0.466；每個資料集 10–90% 區間寬度平均 **0.21**
- 附錄（全部 15 個）：E1a MAE 0.022、r 0.985；E1b MAE 0.035、r 0.987
- 解讀提示：常態近似在 30 次的層級很準，但只用 5 次時，單一資料集的 p̂₅ 不確定性很大（區間寬約 0.2）

**結果在哪個檔案**
- `results/table5_normal_approx.csv`、`results/summary.json`（`exploratory_E1`）、`paper/figures/fig3_normal_approx.pdf`
- README 對照表已加入 Table 5／Figure 3

**未解決的問題**
- 「Table 5」這個編號是我依檔名取的，論文裡要不要另外編號由 Project 決定
- Fig 3 中 x = 0 附近有幾個點重疊（balance-scale、splice、mfeat-morphological 的預測值都接近 0），沒有另外加標籤

**下一步由誰做**
- Project：用 E1 結果寫論文的 exploratory 小節（須標明 not pre-registered）

## 2026-12-17 00:40 — Project

**完成了什麼**
- Jay 決定加入探索性分析 E1（翻轉率 ≈ Φ(−|d|)），規格 `docs/experiment-plan.md` **v1.3 第 13 節**已經 Jay 確認

**下一步由誰做**
- **Claude Code**：
  1. 依第 13 節實作 E1a、E1b（只做分析，不重跑訓練），輸出 `results/table5_normal_approx.csv`、`paper/figures/fig3_normal_approx.pdf`，並在 `summary.json` 新增 `exploratory_E1`
  2. Fig 1：balance-scale 與 splice 兩點重疊，加上資料集標籤或微調標籤位置（不改數據）
  3. commit；回報 E1 的 MAE、Pearson r 與 p̂₅ 分位數範圍
- Project：用 E1 結果寫論文的 exploratory 小節

## 2026-12-17 00:35 — Project

**完成了什麼**
- 從 `results/raw_runs.csv` 獨立重算關鍵數字（翻轉率、平手率、d、Spearman、eta²），與 Claude Code 的表格完全一致
- 對照第 9 節：**沒有任何推翻條件成立**；H1–H5 全部支持（H1 僅以 11.7% 略高於 10% 門檻）
- Claude Code 提出的未決事項 1–3（RQ5 只用可區分資料集、RQ5 平手算「沒有勝者」、RQ5 抽樣同 RQ3）：Project 同意，維持現狀
- `paper/main.tex`：Abstract、Experiments（Table 1、Table 2、Fig 1、Fig 2、H1–H5 對照）、Conclusion 填入真實數字；Method 補上 cmc 未收斂、確定性與可重現性檢查；已無 [MOCK]

**結果在哪個檔案**
- `paper/main.tex`

**未解決的問題**
- 尚未在 Overleaf 編譯檢查版面（Jay）
- Fig 1 的 balance-scale 與 splice 兩點重疊（Claude Code 提出）
- 待 Jay 決定：是否加入探索性分析「翻轉率 ≈ Φ(−|d|)」（非預先登記，需標明）
- 附錄（全部 15 個資料集版本）尚未寫入論文

**下一步由誰做**
- Jay：在 Overleaf 編譯並通讀；決定上面的探索性分析
- Claude Code：Fig 1 重疊的兩點加上資料集標籤或微調位置（不改數據）；等 Jay 指示再設 GitHub remote
- Project：寫附錄、AI Usage Statement 細節、通讀修稿

## 2026-12-17 00:50 — Claude Code

**完成了什麼**（依上一筆 Project 的 1–5 步）
1. `.gitignore` 加 `*.pptx`；兩份 `hw3.pptx` 已 `git rm --cached` 並 amend 首次 commit（新 hash `5092e8a`，歷史中已無 pptx）。硬碟上的檔案都還在
2. 程式依 v1.2 修改並 commit（`3ce8f9c`）：MLP `max_iter=1000`；平手算不一致並回報平手率；RQ1 平均、RQ3、H2、Fig 2 中位數只用可區分資料集；全部資料集版本另存；Fig 1 用不同標記。同時實作 RQ4、RQ5
3. v1.2 試跑（2 個資料集，`results/pilot_v1.2/`）：**MLP 未收斂 0/60**（≤ 20%，放行）
4. 完整 15 個資料集＋RQ1–RQ5 全部完成
5. 回報如下

**回報**
- **總執行時間**：900 次訓練 209.6 秒（18 個 worker，i7-13700H）；分析＋畫圖數秒
- **收斂**：MLP 未收斂 **28/450（6.2%）**，其中 **cmc 27/30**、mfeat-morphological 1/30，其餘 13 個資料集全部收斂。cmc 屬於不可區分資料集，不進主結果
- **XGBoost 確定性**：90/90 個 (task, s) 格子成立
- **可區分資料集：12/15**。不可區分：kr-vs-kp、breast-w、cmc
- 對照第 2 節預先登記的門檻（只列數字，是否推翻請 Project 依第 9 節判斷）：
  - H1：可區分資料集的平均翻轉率 **11.7%**（門檻 ≥ 10%）；平均平手率 5.6%
  - H2：Spearman ρ(|d|, 翻轉率) = **−0.94**，95% CI [−0.99, −0.78]，n = 12（附錄全部 15 個：−0.94 [−0.99, −0.76]）
  - H3：|d| < 1 的可區分資料集有 6 個，**6/6** 需要 k ≥ 5（mfeat-fourier 10、credit-approval 15）
  - H4：D 的 eta²：切分 **0.825**、模型 0.038、殘差 0.137（12 個平均）；12/12 個資料集切分 > 模型。MLP accuracy：切分 0.723、模型 0.064
  - H5：錯判率 P1 **11.75%**、P2 5.63%、P3 **3.03%**、P4 0.12%（P4 無結論率 45.3%）；P1 − P3 = **8.7 個百分點**

**結果在哪個檔案**
- 第 7 節的檔案：`results/table1_flip.csv`、`table2_min_k.csv`、`table3_variance.csv`、`table4_protocols.csv`、`raw_runs.csv`、`env.txt`；`paper/figures/fig1_flip_vs_effect.pdf`、`fig2_agreement_vs_k.pdf`
- 額外檔案：`results/summary.json`（文中彙總數字，主結果＋附錄版）、`table2_min_k_all.csv`（附錄）、`agreement_curves.csv`（Fig 2 數據，含每個 k 的平手率）、`table3_variance_summary.csv`、`table4_protocols_by_dataset.csv`、`xgb_determinism.csv`
- 試跑：`results/pilot_v1.1/`（max_iter=200，論文 Method 的「53 of 60」出自這裡的 `raw_runs.csv`；重現用 `configs/pilot_v1.1.yaml`）、`results/pilot_v1.2/`
- README 已補完環境、指令、論文結果與檔案的對照表

**未解決的問題（規格沒寫、我先這樣做，請確認）**
1. **RQ5 的範圍**：v1.2 沒提到 RQ5，我比照 v1.2 原則，主結果只用可區分資料集（`subset = distinguishable`），全部資料集版本放附錄（`subset = all`）。RQ4 也兩版都有
2. **RQ5 的平手**：P1–P3 平均差剛好為 0 時算「沒有選出勝者」，不算錯判，另外回報在 `mean_no_winner_rate`。P4 的 5 個 D 完全相同（變異數為 0）時，t 檢定沒有 p 值，算無結論
3. **RQ5 的抽樣方式**：和 RQ3 一樣，從 30 個 (s, m) 組合不放回抽 k 個
4. Fig 1 中 balance-scale（|d| = 3.58）和 splice（3.60）兩點幾乎重疊
5. 論文 Method 要提到 cmc 的 MLP 在 max_iter=1000 時仍 27/30 未收斂

**下一步由誰做**
- Project：用 `results/` 填 Experiments，對照第 9 節推翻條件，確認上面 1–3
- Claude Code：等待；需要時可加 GitHub remote 並 push（需 Jay 指示）

## 2026-12-17 00:25 — Project

**完成了什麼**
- Jay 回覆 Claude Code 試跑提出的問題（全部照 Project 推薦），規格更新為 `docs/experiment-plan.md` **v1.2**（變更見第 12 節）：
  - MLP `max_iter` 200 → 1000（試跑 53/60 未收斂）
  - 平手算「不一致」，另報平手率
  - RQ1 平均翻轉率、RQ3、H2 Spearman 主結果、Fig 2 中位數只用可區分資料集；全部資料集版本放附錄（`summary` 可保留兩版）
  - Fig 1 用不同標記區分可區分／不可區分

**結果在哪個檔案**
- `docs/experiment-plan.md` v1.2

**未解決的問題**
- LaTeX 編譯：Jay 將用 Overleaf（上傳 `paper/`），Claude Code 不需處理

**下一步由誰做**
- **Claude Code**（依序）：
  1. `.gitignore` 加入 `*.pptx`；把根目錄與 `docs/` 的 `hw3.pptx` 從 git 移除但**保留在硬碟**（`git rm --cached`），並修改首次 commit 讓歷史中也沒有投影片（尚未 push，可安全 amend）。不要刪除硬碟上的檔案
  2. 依 v1.2 修改程式，commit 目前所有程式
  3. 用 max_iter=1000 重跑 2 個資料集試跑；**若 MLP 未收斂比例 > 20% 就停下來回報**
  4. 未收斂比例 ≤ 20%：放行跑完整 15 個資料集與 RQ1–RQ3（MVP），再依第 8 節做 RQ5、RQ4
  5. 回報：收斂比例、可區分資料集數量、總執行時間；所有圖表依第 7 節檔名輸出
- Project：拿到 `results/` 後填寫論文 Experiments，並對照第 9 節推翻條件

## 2026-12-17 00:20 — Claude Code

**完成了什麼**
- `git init`（branch `main`）＋首次 commit `8a4ffa1`；`.gitignore` 加入 `~$*`。尚未設 remote
- 建立 `.venv`（Python 3.11.4），套件版本凍結在 `requirements.txt`
- 實作 experiment-plan v1.1 的 MVP 程式（RQ1–RQ3）：
  - `src/seedflip/`：`data.py`（選資料集、載入）、`experiment.py`（訓練）、`analysis.py`（Table 1/2、Spearman）、`plots.py`（Fig 1/2）
  - `configs/experiment.yaml`（所有 seed 與參數）、`configs/datasets.yaml`（程式產生的 15 個資料集）
  - `scripts/run_experiments.py`、`scripts/analyze.py`
- **2 個資料集試跑完成**（第 8 節 MVP-1），尚未跑完整 15 個；RQ4/RQ5（加做）尚未實作

**[待查證] 項目的結果**
- OpenML suite 99 = **OpenML-CC18**（72 個 task）✔
- 篩選後選中的 15 個 task ID：3, 11, 14, 15, 16, 18, 22, 23, 28, 29, 31, 37, 43, 45, 49（共 47 個通過篩選，取前 15）。特徵數以「不含目標欄」計算；改成含目標欄，選出的 15 個也完全相同
- **XGBoost 確定性檢查：成立**。同一個 s 下 5 個 m 的 accuracy 與 predict_proba（md5）完全相同，12/12 個 (task, s) 格子（`results/pilot/xgb_determinism.csv`）
- 可重現性：用不同 worker 數（18 vs 2）重跑，`raw_runs.csv` 除 fit_time 外逐位元相同（每次訓練都固定單執行緒）

**試跑結果（`results/pilot/`，只用來檢查流程，不放進論文）**
- 資料集：kr-vs-kp（task 3，3196×36，2 類）、balance-scale（task 11，625×4，3 類）
- 執行時間：120 次訓練 41.5 秒（18 個 worker，i7-13700H）
- **ConvergenceWarning：MLP 53/60 次未收斂**（balance-scale 30/30、kr-vs-kp 23/30），依規格只記錄、未改 max_iter
- kr-vs-kp：mean D = +0.0006，CI [−0.0003, 0.0016] → 不可區分；翻轉率 0.30，**平手率 0.27**
- balance-scale：mean D = −0.091，d = −2.42 → 可區分（MLP 較好）；翻轉率 0，k = 1 即達 95%
- 圖：`results/pilot/figures/`（試跑的圖不輸出到 `paper/figures/`）

**未解決的問題（需要 Jay 決定）**
1. **平手（D = 0）怎麼算一致率**：規格沒寫 k 次平均差剛好為 0 時算不算一致。目前算「不一致」，所以 kr-vs-kp 在 k = 1 只有 0.43。小資料、accuracy 是離散值，平手會常出現
2. **H2 的 Spearman 用哪些資料集**：目前主結果用全部資料集，另外在 `summary_rq1_rq3.json` 附只用可區分資料集的版本
3. **Figure 2 的中位數線**：目前含不可區分的資料集；要不要排除或分開畫
4. MLP 大量未收斂：依規格不改，但 Limitations 應該提到
5. `paper/main.tex` **無法編譯**：本機沒有 LaTeX（pdflatex/bibtex 都沒有）。選項：安裝 MiKTeX，或上傳 Overleaf
6. `hw3.pptx`（根目錄與 `docs/`）已進首次 commit；repo 之後要公開，課程投影片是否該移出 repo

**下一步由誰做**
- Jay／Project：檢查試跑結果是否合理，回覆上面 1–3，放行完整 15 個資料集
- Claude Code：放行後跑 `python scripts/run_experiments.py` 與 `python scripts/analyze.py`，完成 README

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
