# 研究題目（Jay 已於 2026-12-16 確認）

> 題型：重新評估（re-evaluation）／現象發現。選定日期：2026-12-16。
> 原則：one clear claim, one dataset suite, one baseline pair。所有數字待實驗，目前不寫任何結果。

## 工作標題
How Often Does a Single Random Seed Flip the Verdict? Seed Sensitivity of GBDT-vs-MLP Comparisons on Small Tabular Datasets

## 研究問題
**RQ1（主問題）**：在小型表格分類資料集上比較 XGBoost 與 MLP 時，只用單一 random seed 得到的「誰比較好」結論，有多大比例與多 seed 平均的結論相反？

**RQ2**：翻轉率與兩模型之間的平均差距（effect size）有什麼關係？

**RQ3**：要用多少個 seed，單次比較的結論才能與多 seed 結論一致到可接受的程度（例如 ≥ 95%）？

**RQ4（原因）**：翻轉主要來自資料切分的隨機性，還是模型本身的隨機性（MLP 初始權重與 mini-batch 順序；XGBoost 子抽樣）？

**RQ5（建議）**：實務上常見的比較流程（單一 seed、3 或 5 個 seed 取平均、5 個 seed 做配對檢定），各有多大比例給出與 30-seed 參考結論不同的判斷？（用既有執行結果重抽樣模擬，不需重跑）

### 設計草案：seed 網格
- 切分 seed s ∈ {0..5}（6 個）× 模型 seed m ∈ {0..4}（5 個）＝ 每個資料集、每個模型 30 次執行
- 同一份 30 次結果可同時用於：RQ1–RQ3（30 個組合當 30 次獨立執行）、RQ4（雙因子變異數分解）、RQ5（重抽樣模擬）
- 注意：XGBoost 預設 subsample=1、colsample_bytree=1，給定資料時是確定性的，模型 seed 對它沒有作用。Jay 決定（12/16）：維持預設，不開子抽樣；論文如實說明 XGBoost 的變異只來自資料切分

## 核心主張（待實驗驗證的假設，不是結果）
單一 seed 的 GBDT-vs-MLP 比較在差距小的資料集上不可靠；不可靠性主要來自哪一種隨機性可以量化；而常見的少量 seed 流程有可量測的錯判率，據此提供一個可照做的比較流程建議。

## 與前人的差別（待讀全文確認）
- Bouthillier et al. (2021) 建模了基準測試的變異來源，但實驗是 5 個深度學習任務，不是表格資料。
- McElfresh et al. (2023) 發現許多資料集上 GBDT 與 NN 的差距可忽略，但（就摘要所見）沒有直接量化「單 seed 結論被翻轉的機率」。[待查證：需讀全文]
- 本研究的角度：把「翻轉率」當成主要量測指標，並給出 seed 數量對差距大小的實用建議。新意屬於小幅、實證型。

## 資料集
- OpenML-CC18 benchmark suite（Bischl et al.）中的小型二元／多類分類資料集
- 篩選規則：500 ≤ 樣本數 ≤ 10,000、特徵數 ≤ 100，依 task ID 取前 15 個（見 experiment-plan.md）
- 透過 `openml` Python 套件下載，記錄 dataset ID 與版本

## Baseline（比較的兩個模型）
- XGBoost（預設超參數）
- MLP（sklearn `MLPClassifier`，預設超參數）
- 不做超參數調整（限制，寫進 Limitations）

## 評估指標
- 每次執行：測試集 accuracy（另記錄 balanced accuracy）
- 主要指標：翻轉率 = 單一 seed 下的勝者與 R 個 seed 平均下的勝者不同的比例
- 次要：翻轉率對平均差距的曲線；達到 95% 一致所需的 seed 數
- Seed 設計：6 個切分 seed × 5 個模型 seed（見上方網格）
- RQ4 指標：切分 seed 與模型 seed 各自解釋的變異比例
- RQ5 指標：各常見流程相對 30-seed 參考結論的錯判率
