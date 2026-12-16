# 文獻筆記

> 規則：每一篇都必須附可查證的連結（DOI、arXiv、會議頁面）。未確認存在或內容的標 [待查證]。BibTeX 從官方來源複製到 `paper/references.bib`。
> 狀態：「摘要已查證」＝已在 arXiv 確認存在且讀過摘要；「全文已讀」＝讀過正文。

| # | 作者（年份） | 標題 | 發表處 | 可查證連結 | 重點 | 與本研究的關係 | 狀態 |
|---|---|---|---|---|---|---|---|
| 1 | Bouthillier et al. (2021) | Accounting for Variance in Machine Learning Benchmarks | MLSys 2021（arXiv 註記為投稿） | https://arxiv.org/abs/2103.03098 | 資料抽樣、初始化、超參數選擇都會顯著影響結果；分析常見比較方法的錯誤率並提出建議 | 最直接的前人；但實驗是深度學習任務，非表格資料 | 摘要已查證；發表處 [待查證] |
| 2 | McElfresh et al. (2023) | When Do Neural Nets Outperform Boosted Trees on Tabular Data? | NeurIPS 2023 Datasets & Benchmarks | https://arxiv.org/abs/2305.02997 | 19 種演算法、176 個資料集；許多資料集上 GBDT 與 NN 差距可忽略 | 「差距常很小」正是翻轉可能頻繁的理由。全文（arXiv HTML v4，以關鍵字瀏覽）：使用 OpenML 提供的 10 個 folds，報告跨 fold 的標準差；未見量化「單次結論翻轉率」或區分切分／模型 seed | 摘要已查證；全文已瀏覽（關鍵字層級） |
| 3 | Grinsztajn et al. (2022) | Why do tree-based models still outperform deep learning on tabular data? | NeurIPS 2022 Datasets & Benchmarks [待查證] | https://arxiv.org/abs/2207.08815 | 45 個資料集；中型資料上樹模型仍優於 NN | GBDT vs NN 的背景；說明為何選 XGBoost vs MLP 這一對 | 摘要已查證；發表處 [待查證] |
| 4 | Picard (2021) | Torch.manual_seed(3407) is all you need: On the influence of random seeds in deep learning architectures for computer vision | arXiv preprint | https://arxiv.org/abs/2109.08203 | 掃描最多 10^4 個 seed；變異不大但很容易找到表現極端的 seed | seed 影響的動機例子（電腦視覺） | 摘要已查證 |
| 5 | Bischl et al. (2017/2021) | OpenML Benchmarking Suites | NeurIPS 2021 Datasets & Benchmarks | https://arxiv.org/abs/1708.03731 | 提出 OpenML 標準化 benchmark suites（含 OpenML-CC18） | 資料集來源 | 摘要已查證 |
| 6 | Kapoor & Narayanan (2023) | Leakage and the Reproducibility Crisis in ML-based Science | Patterns [待查證] | https://arxiv.org/abs/2207.07048 | 17 個領域、329 篇論文受資料洩漏影響 | 可重現性的廣泛背景，Introduction 可引用 | 摘要已查證；發表處 [待查證] |
| 7 | Pedregosa et al. (2011) | Scikit-learn: Machine Learning in Python | JMLR | https://arxiv.org/abs/1201.0490 | sklearn 套件 | MLP 實作來源 | 存在已查證 |
| 8 | Chen & Guestrin (2016) | XGBoost: A Scalable Tree Boosting System | KDD 2016 | https://doi.org/10.1145/2939672.2939785 | XGBoost 套件 | 模型來源 | 存在已查證 |
| 9 | Dietterich (1998) | Approximate Statistical Tests for Comparing Supervised Classification Learning Algorithms | Neural Computation 10(7) | https://doi.org/10.1162/089976698300017197 | 比較分類器的統計檢定 | RQ5 配對 t 檢定的背景 | 存在已查證（Crossref）；具體主張 [待查證] |
| 10 | Nadeau & Bengio (2003) | Inference for the Generalization Error | Machine Learning 52(3) | https://doi.org/10.1023/A:1024068626366 | 重抽樣下泛化誤差的推論 | RQ5 背景；可能的校正 t 檢定 | 存在已查證（Crossref）；具體主張 [待查證] |
