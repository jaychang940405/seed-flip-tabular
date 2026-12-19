# 審稿建議：Introduction、Limitations、Conclusion

以下按重要性排序。建議只調整論述範圍與表述，不涉及新增實驗或數字。

1. **Introduction，RQ1 動機段（「how likely is my conclusion to be reversed?」）**
   - **問題：**「reversed」可能讓讀者以為有外部真值可供反轉；本文實際比較的是單次結果與同一組 30 次執行形成的參考 verdict。
   - **建議：**明確寫成「與 30-run reference verdict 不一致的比例」，並在首次提及時說明 reference verdict 的操作性定義。
   - **原因：**避免把研究中的參考基準誤讀為真實模型優劣或獨立 ground truth。

2. **Conclusion，第一句（「names the wrong winner ... and far more often when they are not」）**
   - **問題：**「wrong winner」暗示知道真正勝者；「far more often when they are not」也沒有說明此時 reference verdict 本身不具確定性。
   - **建議：**改用「與 30-run reference verdict 不一致」；對不可區分資料集，避免稱為錯誤勝者，或將該句限定於可區分資料集。
   - **原因：**與方法中的操作性定義一致，避免對不可區分資料集作過強解讀。

3. **Introduction，研究缺口與貢獻列表**
   - **問題：**「remains less quantified」及「common evaluation protocols」的範圍較廣，可能被理解成涵蓋所有表格資料研究或普遍採用的流程；本研究實際只考察一個模型對、一個 suite 和固定的模擬流程。
   - **建議：**將缺口限定為本文具體場景，並將 protocols 稱為本文所模擬的常見流程，避免暗示它們代表整個領域。
   - **原因：**讓研究貢獻與實際設計範圍相稱，降低過度概括。

4. **Conclusion，最後的實務建議（「use at least five runs」及「10 to 15」）**
   - **問題：**語氣像普遍規則，但 runs-needed 是相對於本研究 30-run reference、在指定資料集與抽樣設計下估計的；不同任務未必有相同門檻。
   - **建議：**明確把五次及 10–15 次描述為本研究樣本中的經驗結果或起始建議，並提醒依 gap 和任務情境判讀。
   - **原因：**避免把有限 benchmark 的觀察寫成跨任務保證。

5. **Limitations，整段**
   - **問題：**目前列出調參、重用 splits、同批資料形成 reference 與 resamples、單一模型對和 suite，但沒有明確說明 reference verdict 是有限次 runs 的估計，並非穩定真值。
   - **建議：**補充指出 30-run reference 本身仍有抽樣不確定性，因此本文衡量的是相對於該 reference 的穩定性，而非相對於未知真實泛化差距的錯誤率。
   - **原因：**這是解讀「wrong verdict」與翻轉率的核心限制，且可直接由目前方法定義說明，不需新實驗或新數字。

6. **Limitations，MLP 收斂與超參數設定**
   - **問題：**結論涵蓋 MLP 與 XGBoost 的比較，但限制段只提「default hyperparameters」；MLP 曾在試跑後提高 `max_iter`，且主實驗仍有部分 runs 未收斂，這會影響可重現範圍與結果解讀。
   - **建議：**簡短指出 MLP 的迭代上限是試跑後調整，並非完全使用套件預設值；也提醒少數未收斂 runs 可能影響該模型的估計。
   - **原因：**讓讀者在限制段看到與模型比較直接相關的實作選擇，不必自行從 Method 推導。

7. **Introduction，最後一段（「one model pair, default hyperparameters, and one benchmark suite」）**
   - **問題：**此處有交代範圍，但沒有清楚說研究的推論單位是「這 15 個按規則選出的 task」，而不是 OpenML-CC18 的全部任務或所有小型表格資料。
   - **建議：**把目的表述為對這個固定抽取樣本中的比較可靠性作量化，並將外推到其他資料集列為後續驗證方向。
   - **原因：**與 Limitations 及 Conclusion 的外部效度界線一致。

8. **Conclusion，中段（「driven mainly by the choice of data split」）**
   - **問題：**「driven」容易被讀成因果機制已被識別；本研究是固定 factorial seed grid 的 eta-squared 變異拆解，證據支持的是此設計下 split component 較大。
   - **建議：**限定為「在本研究設計與資料集內，split seed 解釋的變異份額較大」，避免一般化為所有比較中的因果主因。
   - **原因：**使結論措辭貼合分析所能支持的範圍。

9. **Conclusion，常態近似句**
   - **問題：**「a rough estimate ... can be obtained from a few runs」容易被讀成已有通用的五次估計方法；該分析明確是 exploratory，且五次估計的區間相當分散。
   - **建議：**保留 exploratory／非預先登記的限定，並將用途描述為初步風險提示，不宜作精確或普遍的校準估計。
   - **原因：**與 E1 的研究地位和結果呈現相符。

10. **Limitations，最後一句（外推限制）**
    - **問題：**「larger datasets or other model families」有涵蓋外推限制，但沒有提到研究只含分類任務，也固定了資料切分策略、指標與預設模型設定。
    - **建議：**用一句話列明這些設計邊界，並說明結論不直接涵蓋回歸任務或其他評估設定。
    - **原因：**讀者能更精確判斷本文結論適用在哪些比較情境。
