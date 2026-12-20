# How Often Does a Single Seed Flip the Verdict? Seed Sensitivity of GBDT-versus-MLP Comparisons on Small Tabular Datasets

HW3 — AI-assisted mini-thesis（科技輔助研究方法與研究程式開發）。

本 repo 包含論文原始碼（`paper/`）與重現論文中所有數字所需的程式、設定與指令。

## 目錄結構

```
.
├── .claude/skills/      # Agent skills：數字稽核、結果重現、引用檢查
├── CLAUDE.md            # 專案規則與協作分工
├── README.md
├── ai-log.md            # AI 使用紀錄
├── docs/                # 選題、文獻、實驗規格、交接
├── paper/               # LaTeX 原始碼（arXiv preprint style）
│   ├── main.tex
│   ├── references.bib
│   ├── arxiv.sty
│   └── figures/         # 由程式產生的圖
├── src/                 # 程式碼
├── configs/             # 實驗設定
├── scripts/             # 重現用指令稿
├── data/                # 資料（大檔不進 git）
└── results/             # 實驗輸出；論文數字只能來自這裡
```

## 環境安裝

- 開發環境：Windows 11、Python 3.11.4、Intel i7-13700H；**只用 CPU**（不需要 GPU）
- 實際版本記錄在 `results/env.txt`

```bash
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt   # Linux/macOS: .venv/bin/python
```

## 資料取得

- 資料集：OpenML-CC18（OpenML suite 99）中，500 ≤ 樣本數 ≤ 10,000、特徵數 ≤ 100、task ID 最小的 15 個（清單見 `configs/datasets.yaml`）
- 來源：https://www.openml.org ，由 `openml` 套件在執行時自動下載到 `data/openml_cache/`，不需手動下載

## 重現主要結果

固定 random seed（全部寫在 `configs/experiment.yaml`）：切分 seed 0–5、模型 seed 0–4、分析用重抽樣 `numpy.random.default_rng(12345)`。
每次訓練固定單執行緒，結果與平行 worker 數無關。

```bash
# 1. 訓練：900 次（15 資料集 × 2 模型 × 30 個 seed 組合）→ results/raw_runs.csv, results/env.txt
.venv/Scripts/python scripts/run_experiments.py
# 2. 分析：只讀 raw_runs.csv → results/table*.csv, paper/figures/fig*.pdf
.venv/Scripts/python scripts/analyze.py
# 3. 穩健性檢查 R1（balanced accuracy，需先跑完第 2 步）→ results/table6_robustness.csv, results/robustness_balacc/
.venv/Scripts/python scripts/robustness.py
```

試跑（2 個資料集，約 1 分鐘；`results/pilot_v1.2/` 是目前設定的試跑，`results/pilot_v1.1/` 是 MLP `max_iter=200` 的舊試跑，論文 Method 引用其未收斂次數）：

```bash
.venv/Scripts/python scripts/run_experiments.py --n-datasets 2 --out results/pilot_v1.2
.venv/Scripts/python scripts/analyze.py --results results/pilot_v1.2 --figures results/pilot_v1.2/figures
```

重現舊試跑（`max_iter=200`）：

```bash
.venv/Scripts/python scripts/run_experiments.py --config configs/pilot_v1.1.yaml --n-datasets 2 --out results/pilot_v1.1
.venv/Scripts/python scripts/analyze.py --config configs/pilot_v1.1.yaml --results results/pilot_v1.1 --figures results/pilot_v1.1/figures
```

| 論文中的結果 | 產生指令 | 輸出檔案 |
|---|---|---|
| Table 1：資料集清單、mean D、d、CI、翻轉率（RQ1） | `scripts/analyze.py` | `results/table1_flip.csv` |
| Figure 1：翻轉率 vs \|d\|（RQ2） | `scripts/analyze.py` | `paper/figures/fig1_flip_vs_effect.pdf` |
| Figure 2：一致率 vs k（RQ3） | `scripts/analyze.py` | `paper/figures/fig2_agreement_vs_k.pdf`（數據：`results/agreement_curves.csv`） |
| Table 2：最小 k（RQ3） | `scripts/analyze.py` | `results/table2_min_k.csv`（附錄全部資料集：`table2_min_k_all.csv`） |
| Table 3：變異拆解（RQ4） | `scripts/analyze.py` | `results/table3_variance.csv`、`table3_variance_summary.csv` |
| Table 4：流程錯判率（RQ5） | `scripts/analyze.py` | `results/table4_protocols.csv`、`table4_protocols_by_dataset.csv` |
| Table 5、Figure 3：常態近似 Φ(−\|d\|) 預測翻轉率（E1，探索性、非預先登記） | `scripts/analyze.py` | `results/table5_normal_approx.csv`、`paper/figures/fig3_normal_approx.pdf` |
| 文中的彙總數字（平均翻轉率、Spearman ρ 等） | `scripts/analyze.py` | `results/summary.json` |（E1 在 `exploratory_E1` 區塊）
| Table 6：改用 balanced accuracy 的穩健性檢查（R1，非預先登記） | `scripts/robustness.py` | `results/table6_robustness.csv`；各表、全部資料集版本與勝者比較在 `results/robustness_balacc/` |
| XGBoost 確定性檢查 | `scripts/run_experiments.py` | `results/xgb_determinism.csv` |
| 原始執行紀錄、環境 | `scripts/run_experiments.py` | `results/raw_runs.csv`、`results/env.txt` |

主結果（平均翻轉率、Spearman ρ、Table 2、Figure 2 中位數、Table 4）只用「可區分」的資料集；全部資料集的版本放附錄（見 `docs/experiment-plan.md` v1.2 第 6 節）。

## Agent skills

`.claude/skills/` 有 3 個 agent skills，把論文的檢查流程包成可重複執行的步驟。在 Claude Code 開啟本 repo 時可直接使用（例如輸入 `/audit-paper-numbers`），也可以不透過 AI 直接跑腳本。三個腳本都不會改動 `results/` 或 `paper/`；結束代碼 0 代表沒有問題。

| Skill | 用途 | 需要的環境 |
|---|---|---|
| `audit-paper-numbers` | 核對 `paper/main.tex` 中 40 個主要數字與 `results/` 一致（清單在 `claims.json`），並找出殘留的 `[MOCK]`、TODO、`[待查證]` | Python 標準函式庫 |
| `reproduce-results` | 在暫存資料夾由 `raw_runs.csv` 重跑分析與 R1，逐格比對 22 個 CSV／JSON（不重新訓練，約 30 秒） | 專案 venv |
| `check-citations` | 比對 `\cite` 與 `references.bib`；加 `--online` 時查 DOI 與 arXiv 標題 | Python 標準函式庫；`--online` 需網路 |

```bash
.venv/Scripts/python .claude/skills/audit-paper-numbers/audit.py
.venv/Scripts/python .claude/skills/reproduce-results/verify_reproduction.py
.venv/Scripts/python .claude/skills/check-citations/check_citations.py --online
```

已知限制：`--online` 可能把 ACM（`chen2016xgboost`）和 MIT Press（`dietterich1998tests`）的 DOI 報為 403，原因是出版社網站拒絕自動連線，不代表 DOI 有誤。

## 編譯論文

```bash
cd paper
pdflatex main && bibtex main && pdflatex main && pdflatex main
```

或上傳 `paper/` 到 Overleaf 編譯。

## 授權與分享

- Repo：公開
- 影片公開分享：不同意
- LaTeX 樣式 `paper/arxiv.sty` 來自 https://github.com/kourgeorge/arxiv-style
