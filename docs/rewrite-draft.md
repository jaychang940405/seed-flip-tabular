# Introduction、Limitations、Conclusion 改寫草稿

> 本文件提供原文對照與建議稿，尚未套用至 `paper/main.tex`。所有數字均沿用目前 `main.tex` 已有的數字。Exploratory analysis 與 robustness check 均明確標示為 **not pre-registered**。

## Introduction

### 原文

Whether gradient-boosted decision trees or neural networks are the better choice for tabular data remains an active empirical question. Large benchmark studies report that tree-based models remain state of the art on medium-sized tabular data~\citep{grinsztajn2022tree}, while a study across 176 datasets finds that, for a surprisingly high number of datasets, the performance difference between GBDTs and neural networks is negligible~\citep{mcelfresh2023neuralnets}. When the true difference between two methods is small, however, the outcome of any individual comparison becomes sensitive to sources of randomness that are unrelated to the methods themselves, such as how the data are split and how the model is initialized.

This sensitivity matters because many practical comparisons---in course projects, applied papers, and internal model selection---are run once. Prior work has shown that data sampling, parameter initialization, and hyperparameter choice markedly affect benchmark results in deep learning~\citep{bouthillier2021variance}, and that scanning many random seeds makes it easy to find outlier runs that perform much better or worse than average~\citep{picard2021seed}. More broadly, methodological errors are a recognized source of irreproducible conclusions in machine-learning-based science~\citep{kapoor2022leakage}. What remains less quantified is a simple, practitioner-facing question for tabular data: \emph{if I compare a GBDT and an MLP using one random seed, how likely is my conclusion to be reversed?}

We study this question on small tabular classification datasets and make the following contributions:
\begin{itemize}
  \item We measure the \emph{flip rate}: the fraction of single-seed comparisons whose winner disagrees with a 30-run reference verdict (RQ1), and relate it to the standardized gap between the two models (RQ2).
  \item We estimate how many runs are needed for a comparison to agree with the reference verdict at least 95\% of the time (RQ3).
  \item Using a factorial grid of data-split seeds and model seeds, we decompose the variance of the performance difference into split-induced and model-induced components (RQ4).
  \item We simulate common evaluation protocols---a single run, averages over 3 or 5 runs, and a paired $t$-test over 5 runs---and report how often each declares the wrong winner (RQ5).
\end{itemize}

We deliberately keep the setting narrow: one model pair, default hyperparameters, and one benchmark suite. Our goal is not to determine which model family is better, but to quantify how reliable a typical small-scale comparison between them is.

### 改寫稿

Whether gradient-boosted decision trees (GBDTs) or neural networks are preferable for tabular data remains an active empirical question. Large benchmark studies report that tree-based models remain state of the art on medium-sized tabular data~\citep{grinsztajn2022tree}, while a study across 176 datasets finds that the performance difference between GBDTs and neural networks is negligible on many datasets~\citep{mcelfresh2023neuralnets}. When the difference is small, the result of an individual comparison may depend on choices that vary across runs, including the train/test split and model initialization.

This sensitivity matters in settings where a comparison is run only once. Prior work has shown that data sampling, parameter initialization, and hyperparameter choice affect benchmark results in deep learning~\citep{bouthillier2021variance}, and that searching many random seeds can reveal unusually strong or weak runs~\citep{picard2021seed}. Methodological errors also contribute to irreproducible conclusions in machine-learning-based science~\citep{kapoor2022leakage}. For the specific setting studied here---a comparison between a gradient-boosted tree model and an MLP on small tabular classification tasks---we ask: how often does the result of one run disagree with the verdict formed from 30 runs?

We define the reference verdict for each dataset as the sign of the mean paired accuracy difference across its 30 runs. A single-run comparison is counted as a flip when its sign disagrees with that reference verdict; this operational reference is not an external ground truth about which model is truly better.

We study 15 small classification tasks selected by a fixed rule from OpenML-CC18 and make four contributions:
\begin{itemize}
  \item We measure the fraction of single-run comparisons that disagree with the 30-run reference verdict (RQ1), and relate this fraction to the standardized performance gap (RQ2).
  \item We estimate, under the same resampling design, how many runs are needed to agree with the reference verdict at least 95\% of the time (RQ3).
  \item We use a factorial grid of data-split and model seeds to describe the shares of performance-difference variation associated with each factor and their residual (RQ4).
  \item We simulate four specified comparison protocols---one run, means over 3 or 5 runs, and a paired $t$-test over 5 runs---and report their wrong-verdict and inconclusive rates in this setting (RQ5).
\end{itemize}

The analysis is deliberately narrow: it covers one model pair, a fixed hyperparameter configuration, and the 15 tasks selected from one benchmark suite. The results characterize the reliability of comparisons in this sample; they do not establish which model family is generally better or guarantee the same run counts for other tasks.

## Limitations

### 原文

Our conclusions are limited to default hyperparameters; tuning may change both the size of the gap and its variance. The 30 runs per dataset share six data splits and are therefore not fully independent. The reference verdict and the resampled protocols are computed from the same 30 runs, which may make agreement rates optimistic. Finally, we study a single model pair on small datasets from a single benchmark suite, so the results should not be extrapolated to larger datasets or other model families without further evidence.

### 改寫稿

Our conclusions are limited to the model configurations and evaluation design studied here. The MLP uses a maximum of 1000 iterations, increased from the default of 200 after a two-dataset pilot in which 53 of 60 runs failed to converge; in the main experiment, 28 of 450 MLP runs still failed to converge. These runs may affect the estimated comparisons involving the MLP. Hyperparameter tuning could also change both the performance gap and its variability.

The 30 runs per dataset share six data splits and are therefore not fully independent. Moreover, the reference verdict is itself an estimate based on these 30 runs, rather than a known true difference in generalization performance. The resampled protocols reuse the same runs to form and evaluate agreement with that reference, which may make the estimated agreement rates optimistic. Accordingly, the flip and wrong-verdict rates in this paper describe disagreement with the finite-run reference under our resampling design; they should not be interpreted as error rates relative to an external ground truth.

Finally, the study covers 15 rule-selected classification tasks from one benchmark suite, one model pair, one primary metric, and one split strategy. Its conclusions do not directly establish what happens on regression tasks, larger datasets, other model families, or alternative evaluation settings. Further evidence would be needed before extending these findings beyond the studied sample and configuration.

## Conclusion

### 原文

On small tabular classification datasets, a single-seed comparison between XGBoost and an MLP names the wrong winner in about 12\% of cases when the models are distinguishable, and far more often when they are not. The risk is concentrated in datasets where the standardized gap is below one, which in our sample is half of the distinguishable datasets, and it is driven mainly by the choice of data split rather than by model initialization. In an exploratory analysis, the flip rate closely follows the normal approximation $\Phi(-|d|)$, so a rough estimate of this risk can be obtained from a few runs, although with considerable uncertainty. In practice, comparisons of this kind should vary the data split, use at least five runs, and use more---10 to 15 in our sample---or treat the verdict as fragile when the standardized gap is below about 0.5.

### 改寫稿

Among the 12 distinguishable datasets in our sample, a single XGBoost-versus-MLP run disagreed with the 30-run reference verdict in 11.7\% of cases on average. This rate describes disagreement with that finite-run reference, not error relative to a known true winner. Within the sample, datasets with smaller standardized gaps tended to have higher flip rates; all six distinguishable datasets with $|d|<1$ required at least five runs to reach 95\% agreement with the reference under the study's resampling procedure. The variance decomposition also showed that, in this design and sample, the split-seed component accounted for a larger share of variation in the paired difference than the model-seed component.

An exploratory analysis, **not pre-registered**, found that the normal approximation $\Phi(-|d|)$ closely tracked the adjusted observed flip rate. With $d$ estimated from 30 runs, the mean absolute error was 0.024 and Pearson $r$ was 0.98. When $d$ was estimated from five sampled runs, the median prediction had mean absolute error 0.027 and $r=0.98$, while the average 10th--90th percentile interval spanned 0.21. These results support treating the five-run estimate as a rough indication of risk in this sample, rather than a precise prediction for an individual dataset.

A separate robustness check using balanced accuracy was also **not pre-registered**. It retained the direction of all five hypotheses in the reported analysis, but does not remove the study's limits in dataset and model coverage. Taken together, the results suggest varying the data split when comparing these models. Five runs may serve as a starting point for datasets like those studied here, while the observed 10-to-15-run requirements for some small-gap datasets illustrate that the required number depends on the gap and the chosen reference procedure. These run counts should be treated as evidence from this sample, not as a universal guarantee.
