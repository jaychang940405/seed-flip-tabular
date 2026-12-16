# [待填：論文標題]

HW3 — AI-assisted mini-thesis（科技輔助研究方法與研究程式開發）。

本 repo 包含論文原始碼（`paper/`）與重現論文中所有數字所需的程式、設定與指令。

## 目錄結構

```
.
├── CLAUDE.md            # 專案背景、規則與協作分工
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

- 作業系統：[待填]
- Python 版本：[待填]
- 硬體：NVIDIA GeForce RTX 4060 Laptop GPU（或 Google Colab）；CUDA 版本 [待填]

```bash
[待填：例如 python -m venv .venv && pip install -r requirements.txt]
```

## 資料取得

- 資料集：[待填]
- 來源與授權：[待填]
- 下載指令：

```bash
[待填]
```

## 重現主要結果

所有實驗使用固定 random seed：[待填]

```bash
[待填：產生論文中表格的指令]
[待填：產生論文中圖表的指令（輸出到 paper/figures/）]
```

| 論文中的結果 | 產生指令 | 輸出檔案 |
|---|---|---|
| [待填] | [待填] | [待填] |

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
