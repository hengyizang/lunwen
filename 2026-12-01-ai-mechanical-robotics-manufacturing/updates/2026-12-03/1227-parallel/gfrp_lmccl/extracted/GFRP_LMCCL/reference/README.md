# Reference results: LMCCL, full grouped validation

These files are **saved outputs** of the full MATLAB run identified in `run_manifest.json`. They can be inspected without refitting a model. The 316 specimens were tested in the authors' earlier experiments; this is configuration-disjoint internal validation of those data, not a new experimental campaign or independent external validation.

| File | Contents |
| --- | --- |
| `lmccl_oof.csv` | One held-out prediction for each of the 316 specimens, with the observed outcomes, outer fold, three fitted load capacities and seven final class probabilities. |
| `model_ranking.csv` | The 10 rows of the full run's pooled model ranking. Rank is by the joint score, not MAE alone. |
| `grouped_shap.csv` | The saved global grouped Shapley summaries: five groups for load, five for each of seven mode probabilities, and five averaged over all mode probabilities (45 rows). |
| `run_manifest.json` | Full-run identifier, software version, enabled and disabled model labels, validation and interpretation options, and SHA-256 fingerprints of the frozen analysis workbook and two source result workbooks. |

## Specimen-level predictions

`record_id` links each specimen to the deposited data; `cfg_id` identifies its configuration. All replicates of a configuration share one `fold` (1–5). The 91 configurations yielded 68, 63, 67, 56 and 62 held-out specimens, respectively. This table comes from `Verified_Test_Predictions.xlsx`, sheet `OOF_Proposed_LMCCL`. No outcome or probability was imputed. No prediction interval is included: this run exported point predictions only.

| Columns | Definition |
| --- | --- |
| `y_true`, `y_pred` | Measured ultimate load (range 6.138–52.636 kN) and final LMCCL prediction, both in kN. |
| `mode_true`, `mode_pred` | Observed and predicted damage-pattern codes, 1–7; the prediction is the class with the highest probability. See the deposited data codebook for the observed labels. |
| `C_bearing_kN`, `C_shear_kN`, `C_net_kN` | Positive fitted bearing, shear-out and net-tension capacities, respectively, from the **load** branch for this held-out specimen. They are not measured mechanism strengths or outputs of the separately fitted mode branch. |
| `p_mode_1` … `p_mode_7` | Final probabilities of modes 1–7, respectively, each between zero and one; each row sums to one up to numerical precision. |

Two checks connect these columns to the paper:

1. The smooth load envelope before the bounded correction is `(C_bearing_kN^(-24) + C_shear_kN^(-24) + C_net_kN^(-24))^(-1/24)` for each row. Its MAE/RMSE are 1.834899/2.534538 kN. The final predictions yield 1.701561/2.287761 kN; the 7.27% reduction in MAE holds the selected capacities fixed. The separately tuned `CapacityOnly` model is a different comparison.
2. Among the 200 specimens with `mode_true=3`, 72 have `min(C_bearing_kN,C_net_kN)<C_shear_kN`, and 65 of those 72 have `mode_pred=3`. Across all classes, 274 of 316 labels were classified correctly.

## Pooled model ranking

All columns retain the names and precision available in the `Model_Ranking` sheet of `Publication_Tables.xlsx`. A `fold` value of **0** here means that the five out-of-fold prediction sets were combined before computing the metric; it is not an additional fold. `N` counts specimens. Each specimen receives equal weight in these pooled metrics.

- **Load:** `MAE`, `RMSE` and `Bias` (mean predicted minus observed) are in kN. `R2` uses the pooled observed mean as its reference. `MAPE_pct` and `sMAPE_pct` are percentages; the symmetric form is the mean of 200 times absolute error divided by the sum of absolute observed and predicted load.
- **Damage classification:** `Accuracy`, `MacroF1` (mean per-class F1) and `BalAcc` (mean recall) are fractions. The unqualified macro metrics average classes with at least one observed specimen; `MacroF1_7` and `BalAcc_7` use all seven classes with zero for absent classes. All seven are observed in the pooled data, so the two variants agree here.
- **Probability quality:** `LogLoss` is mean negative natural log-probability of the observed class. `Brier` is mean summed squared error against the seven-element one-hot class vector (no division by seven). `ECE10` is the frequency-weighted absolute difference between mean confidence and accuracy in ten equal-width top-class confidence bins.
- **Joint rank:** `Score = MAE/median(observed load) + 0.5*(1-MacroF1_7) + 0.05*min(3,LogLoss/log(7))` for the pooled ranking; lower is better. Ranking does not establish statistical significance.

## Grouped Shapley summaries

`grouped_shap.csv` combines the publication workbook sheets `SHAP_Global_Load`, `SHAP_Global_Mode` and `SHAP_Mode_Overall`. Each of the 316 held-out specimens was explained against the background from its own fold's training data. The run evaluated all 32 coalitions of the five input groups with a 64-specimen, configuration-balanced training background per fold.

`output=load_kN` uses kN; `mode_probability` uses the probability scale for the class specified in `mode` (computed on **all** 316 specimens, not only specimens in that class). `all_mode_probabilities` averages across all 2,212 specimen/class pairs. A blank `mode` means the output is not specific to a single class. `mean_abs_shap` is the mean absolute contribution, `mean_shap` the signed mean, and `rank` orders the five groups by decreasing mean absolute contribution within an output. Contributions explain predictions relative to the training background; they are not causal effects.
