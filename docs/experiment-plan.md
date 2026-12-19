# 實驗規格 v1.4

> 狀態：**v1.4 已確認（Jay，2026-12-19 17:30）；v1.3 已確認（Jay，2026-12-17 00:37）；v1.2 於 00:17 確認。** 第 2 節假設與第 9 節推翻條件自 v1.1 起凍結、未曾修改；任何變更需 Jay 同意並記錄於第 12 節。
> 由 Project 撰寫，Claude Code 依此實作。**要偏離規格必須先問 Jay。** 標 [待查證] 的項目請 Claude Code 實作時確認，並寫回 `docs/handoff.md`。
> 已確認的設計決定（2026-12-16，Jay）：sklearn MLP；OpenML-CC18 小資料集；accuracy 為主要指標；兩個模型都用預設超參數；XGBoost 不開子抽樣；加入 RQ4 與 RQ5。
> 第 2 節的假設和第 9 節的推翻條件，必須在看到完整結果**之前**確認並凍結（預先登記），之後不得依結果修改。

## 1. 研究問題
- **RQ1**：在小型表格分類資料上，單一 seed 的 XGBoost-vs-MLP 結論，有多大比例與 30 次執行的參考結論相反？
- **RQ2**：翻轉率與兩模型的標準化差距 d 有什麼關係？
- **RQ3**：需要幾次執行（k），結論才能與參考結論一致至少 95%？
- **RQ4**：差值 D 的變異主要來自切分 seed，還是模型 seed？
- **RQ5**：常見比較流程（1 次、3 次平均、5 次平均、5 次加配對 t 檢定）的錯判率各是多少？

## 2. 假設（預先登記）
- **H1**：在可區分的資料集上，平均翻轉率明顯大於 0（≥ 10%）。
- **H2**：翻轉率隨 |d| 增加而下降。檢定方式：跨資料集的 Spearman ρ(|d|, 翻轉率) < 0，且 bootstrap 95% CI 不含 0。
- **H3**：在 |d| < 1 的資料集中，過半數需要 k ≥ 5 才能達到 95% 一致。
- **H4**：切分 seed 解釋的 D 變異比例大於模型 seed。理由是 XGBoost 唯一的隨機性來自切分。
- **H5**：P1（1 次）的錯判率高於 P3（5 次平均）至少 5 個百分點。

## 3. 資料集來源與切分
- 來源：OpenML-CC18 benchmark suite（`openml.study.get_suite(99)`）[待查證：suite ID 是否為 99]
- 篩選規則是固定的，不人工挑選：
  1. 500 ≤ 樣本數 ≤ 10,000
  2. 特徵數 ≤ 100
  3. 依 OpenML task ID 由小到大排序，取前 15 個
- 選中的資料集寫入 `configs/datasets.yaml` 與 `results/datasets.csv`，欄位包含 task_id、dataset_id、name、n_samples、n_features、n_classes。
- 切分：`train_test_split(test_size=0.2, stratify=y, random_state=s)`，s ∈ {0..5}。不使用 OpenML 內建的 folds。
- 前處理放在 sklearn Pipeline 內，**只在訓練集上 fit**：
  - 數值特徵：中位數補值，再做 StandardScaler
  - 類別特徵：眾數補值，再做 OneHotEncoder(handle_unknown="ignore")
  - 目標變數：LabelEncoder
  - 兩個模型使用完全相同的輸入

## 4. 比較的模型（皆用預設值，不調參）
- XGBoost：`XGBClassifier(random_state=m, n_jobs=1)`。預設 subsample=1、colsample_bytree=1，所以預期模型 seed 對它沒有作用。
- MLP：sklearn `MLPClassifier(random_state=m, max_iter=1000)`，其餘用預設值：hidden_layer_sizes=(100,)、adam。（v1.2：max_iter 由預設 200 改為 1000，原因見第 12 節）
- 只用 CPU。若出現 ConvergenceWarning，記錄在 `converged` 欄位；不再進一步修改 max_iter。
- 本研究沒有「新方法 vs baseline」。被比較的對象就是這兩個模型。

## 5. Random seed
| 用途 | 值 |
|---|---|
| 切分 seed s | 0, 1, 2, 3, 4, 5 |
| 模型 seed m | 0, 1, 2, 3, 4 |
| 分析重抽樣 RNG（numpy `default_rng`） | 12345 |
| bootstrap CI 次數 | 2000 |
| 重抽樣次數 B | 1000 |

- 執行量：15 個資料集 × 2 個模型 × 30 個 (s, m) = 900 次訓練
- 確定性檢查：XGBoost 在同一個 s 下，5 個 m 的結果應該完全相同。請在 handoff 回報是否成立。

## 6. 評估指標與分析定義
以 (s, m) 配對計算差值 D = acc_XGB − acc_MLP。每個資料集有 30 個 D。

- **參考結論**：sign(mean D)。如果 mean D 的 95% bootstrap CI 跨過 0，該資料集標為「不可區分」，在所有表格中分開報告。
- **翻轉率（RQ1）**：sign(D) ≠ 參考結論的比例。D = 0 的組合另計為平手，並回報平手率。跨資料集的平均翻轉率只用**可區分**的資料集計算；不可區分的資料集另列。
- **標準化差距（RQ2）**：d = mean D / sd D。H2 的 Spearman 主結果**只用可區分的資料集**；用全部資料集的版本放附錄（理由：不可區分資料集的 |d|≈0、翻轉率≈50%，會人為拉高相關）。
- **一致率（RQ3）**：k ∈ {1, 2, 3, 5, 10, 15}。每次不放回抽 k 個組合，取平均差的正負號，看是否與參考結論相同，重複 B 次。**平手（k 次平均差剛好為 0）算不一致**（保守規則：沒有選出正確勝者就不算做對），另外回報各 k 的平手率。只對**可區分**的資料集計算一致率與最小 k；不可區分的資料集的參考結論無意義，只在附錄列出。
- **變異拆解（RQ4）**：把 D 排成 6×5 表（列為 s、欄為 m），計算切分、模型、殘差各占總平方和的比例（eta²）。MLP 的 accuracy 另外做一次相同拆解。
- **流程錯判率（RQ5）**：每種流程重抽 B 次。
  - P1：1 次
  - P2：3 次平均
  - P3：5 次平均
  - P4：5 次加配對 t 檢定（α = 0.05），結果分為 XGB 較好、MLP 較好、無顯著差異
  - 錯判率的定義：宣稱的勝者與參考結論相反。P4 另外回報無結論率。
- 次要指標：balanced accuracy 只記錄在 raw_runs，正文分析不使用。

## 7. 要產生的圖表與檔名
| 編號 | 內容 | 對應 RQ | 產生的檔案 | 屬於 |
|---|---|---|---|---|
| Table 1 | 資料集清單，加上每個資料集的 mean D、sd D、d、CI、是否可區分、翻轉率 | RQ1 | `results/table1_flip.csv` | MVP |
| Figure 1 | 翻轉率 vs \|d\| 散佈圖，一個點代表一個資料集；可區分與不可區分用不同標記；標示只用可區分資料集算出的 Spearman ρ | RQ2 | `paper/figures/fig1_flip_vs_effect.pdf` | MVP |
| Figure 2 | 一致率 vs k 曲線：可區分資料集各一條淡色線，中位數粗線只用可區分資料集計算；不可區分資料集畫成灰色細線、不計入中位數；畫 95% 參考線 | RQ3 | `paper/figures/fig2_agreement_vs_k.pdf` | MVP |
| Table 2 | 每個資料集的最小 k | RQ3 | `results/table2_min_k.csv` | MVP |
| Table 3 | 切分、模型、殘差的變異比例 | RQ4 | `results/table3_variance.csv` | 加做 |
| Table 4 | P1 到 P4 的錯判率與無結論率 | RQ5 | `results/table4_protocols.csv` | 加做 |
| 原始資料 | 每次執行一列，欄位見下方 | 全部 | `results/raw_runs.csv` | MVP |
| 環境 | Python 和套件版本、作業系統、CPU、日期 | — | `results/env.txt` | MVP |

`raw_runs.csv` 的欄位：task_id, dataset_id, dataset_name, n_samples, n_features, n_classes, split_seed, model_seed, model, accuracy, balanced_accuracy, fit_time_sec, converged

所有表格和圖都只從 `raw_runs.csv` 產生，不重新訓練。

## 8. 最小可行版本與加做項目的界線
**MVP（必須完成，目標 12/17 晚上）**
1. 先用 2 個資料集跑通整條流程，回報給 Jay 檢查（v1.1 已完成）
1b. v1.2：以 max_iter=1000 用同樣 2 個資料集重新試跑；若 MLP 未收斂比例仍 > 20%，**停下來回報**，不要自行再改
2. 跑完 15 個資料集，產生 `raw_runs.csv`
3. 完成 RQ1 到 RQ3：Table 1、Table 2、Figure 1、Figure 2
4. 一條指令就能重現：`scripts/run_experiments.*` 和 `scripts/analyze.*`，並寫好 README

**加做（MVP 完成後依序進行；12/18 晚上前沒做完就砍）**
1. RQ5，Table 4：只做分析，不需重跑
2. RQ4，Table 3：只做分析，不需重跑
3. （需要 Jay 另外批准）P5：Nadeau-Bengio 校正版 t 檢定

**不做（超出範圍）**
超參數調整、其他模型、其他 benchmark suite、GPU 訓練、更多 seed。

## 9. 什麼結果會推翻主張
核心主張是：「單一 seed 的 GBDT-vs-MLP 比較在小型表格資料上不可靠，需要的 seed 數量可以由差距大小推估。」

| 觀察到的結果 | 代表的意義 | 論文怎麼處理 |
|---|---|---|
| 可區分資料集的平均翻轉率 < 5%，且 ≥ 80% 的資料集 k = 1 就達到 95% 一致 | **核心主張被推翻**：單次比較其實可靠 | 照實報告為負面結果，主張改成「在此設定下單一 seed 已足夠」 |
| 15 個資料集中 ≥ 12 個「不可區分」 | 無法回答 RQ2 和 RQ3；兩個模型在這些資料上本來就分不出好壞 | 主張改成「多數小型資料上兩者無法區分，單 seed 結論基本上是雜訊」，並在 Limitations 說明 |
| Spearman ρ ≥ 0，或 CI 含 0 | H2 被推翻：差距大小無法預測翻轉 | 刪除「可由差距推估 seed 數」這部分主張 |
| 模型 seed 的變異比例 ≥ 切分 seed | H4 被推翻 | 照實報告，並討論 MLP 初始化的影響 |
| P1 與 P3 的錯判率差距 < 2 個百分點 | H5 被推翻：多跑幾次幫助有限 | 刪除流程建議，或改寫成「需要更多次」 |
| XGBoost 確定性檢查失敗 | Method 的描述錯誤 | 修正 Method 的描述，並重新解讀 RQ4 |

## 10. 重現指令（建議）
- `scripts/run_experiments.*`：下載資料，產生 `raw_runs.csv` 和 `env.txt`
- `scripts/analyze.*`：產生第 7 節所有表格和圖
- README 寫出完整指令和預估時間

## 11. 已知限制（論文的 Limitations 會寫）
- 只用預設超參數
- 30 個組合共用 6 個切分，彼此並不獨立
- 參考結論與重抽樣用的是同一批 30 次執行
- 只比較一組模型，只用一個 benchmark suite
- MLP 的 max_iter 是在試跑後調整的（見第 12 節）

## 12. 變更紀錄
| 版本 | 日期 | 變更 | 理由 |
|---|---|---|---|
| v1.1 | 2026-12-16 | 補上假設、MVP 界線、推翻條件；凍結第 2、9 節 | — |
| v1.2 | 2026-12-17 | MLP max_iter 200 → 1000 | 試跑中 MLP 53/60 次未收斂，比較的會是未訓練完成的模型；此為試跑發現的設計缺陷，非依結果調整假設。論文 Method 須揭露 |
| v1.4 | 2026-12-19 | 平手判定加入數值容許誤差 1e-9（`tie_tol`），P2/P3 與一致率曲線小幅改變 | Claude Code 發現 k>1 時浮點誤差使部分平手漏算，與第 6 節規則不符；Jay 同意修正 |
| v1.4 | 2026-12-19 | 新增第 14 節穩健性檢查 R1（balanced accuracy） | Jay 選擇在截止前加一項不需重跑的穩健性檢查 |
| v1.3 | 2026-12-17 | 新增第 13 節探索性分析 E1（常態近似預測翻轉率） | 主結果出來後，Project 指出 H2 在常態近似下部分為數學必然；Jay 決定加入並標明非預先登記 |
| v1.2 | 2026-12-17 | 平手算不一致並回報平手率；RQ1 平均、RQ3、H2 主結果、Fig 2 中位數只用可區分資料集 | 規格原本未定義；不可區分資料集的參考結論無意義，納入會人為支持 H2 |

## 13. 探索性分析 E1：常態近似預測翻轉率（v1.3，**非預先登記**）
> Jay 於 2026-12-17 決定加入。論文中必須標明為 exploratory / not pre-registered。只做分析，不重跑訓練。

**動機**：若 D 近似常態，單次翻轉機率 ≈ Φ(−|d|)。因此 H2 的強相關部分是數學上預期的；E1 檢驗這個近似在實際資料上準不準，以及實務上能否用少量執行預測「單次比較有多不可靠」。

**定義**
- 觀察值：flip_adj = flip_rate + tie_rate / 2（常態近似沒有平手，平手各算一半）；另外也報 flip_rate 原值
- E1a（30 次估計）：p̂ = Φ(−|d|)，d 用全部 30 次計算。回報每個資料集的 p̂ 與 flip_adj，以及平均絕對誤差 MAE、Pearson r
- E1b（實務情境）：從 30 個組合不放回抽 k = 5 個，用這 5 個算 d̂₅（sd 用 ddof=1；若 sd = 0，p̂ 記為 0），得 p̂₅ = Φ(−|d̂₅|)；重複 B = 1000 次（RNG seed 12345）。回報每個資料集 p̂₅ 的中位數與 10%/90% 分位數，以及 |p̂₅ 中位數 − flip_adj| 的 MAE
- 主結果用可區分的 12 個資料集；全部 15 個的版本放附錄

**輸出**
- `results/table5_normal_approx.csv`：task_id, name, distinguishable, abs_d, flip_rate, tie_rate, flip_adj, p_hat_30, p_hat5_median, p_hat5_q10, p_hat5_q90
- `results/summary.json` 新增 `exploratory_E1` 區塊（MAE、Pearson r，主結果與附錄兩版）
- `paper/figures/fig3_normal_approx.pdf`：x = 預測（p̂_30 與 p̂₅ 中位數，後者加 10–90% 誤差線），y = flip_adj，畫 y = x 參考線；可區分／不可區分用不同標記

## 14. 穩健性檢查 R1：改用 balanced accuracy（v1.4，**非預先登記**）
> Jay 於 2026-12-19 決定加入。只讀 `results/raw_runs.csv` 的 `balanced_accuracy` 欄，**不重跑訓練**。論文中標明為 robustness check, not pre-registered。

**做法**：把第 6 節的所有定義中的 accuracy 換成 balanced_accuracy，其餘（seed、B、RNG 12345、bootstrap 2000、平手規則、只用可區分資料集）完全不變。「可區分」依 balanced accuracy 的 CI **重新判定**。

**要算的量**（主結果；全部資料集版本另存）
- 可區分資料集數；平均翻轉率、平均平手率
- H2：Spearman ρ(|d|, 翻轉率) 與 95% CI
- H3：|d| < 1 的可區分資料集中需要 k ≥ 5 的比例
- H4：D 的 eta²（切分、模型、殘差）
- H5：P1–P4 錯判率與 P4 無結論率
- 與 accuracy 版的比較：各資料集參考結論是否相同（XGB/MLP 勝者是否改變）、可區分判定是否改變

**輸出**
- `results/robustness_balacc/`：與主結果同名的 table1–table4 csv 與 `summary.json`
- `results/table6_robustness.csv`：一列一個量，欄位 quantity, accuracy, balanced_accuracy（論文 Table 用）
- 不產生新圖；不覆蓋主結果任何檔案

**解讀規則（事先寫定）**：若五個假設在 balanced accuracy 下的方向皆與 accuracy 版相同，論文寫「結論不依賴指標選擇」；若有任何一項方向相反，照實報告並在 Limitations 說明。
