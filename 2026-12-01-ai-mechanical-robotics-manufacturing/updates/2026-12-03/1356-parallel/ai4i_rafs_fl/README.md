# Candidate: AI4I 2020 + RAFS-FL federated mechanical-fault experiment

## Recommendation

**Recommend conditional inclusion as an old public synthetic dataset paired with a new 2026-12-01 AI paper.** The entry satisfies the minimum evidence gate: an official, downloadable, version-identifiable-enough data artifact with an explicit CC BY 4.0 licence, and a newly published open full-text paper with concrete models, baselines, splits, ablations and test results. It must not be presented as new data, a real multi-device experiment, or a failure-forecasting benchmark.

## Dataset identity, time and licence

- Official UCI record: <https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset>
- DOI: <https://doi.org/10.24432/C5HS5C>
- First donation: **2020-08-29**. UCI exposes no semantic version; this candidate fixes the file observed on 2026-12-03.
- Licence: **CC BY 4.0**.
- Official scale: 10,000 rows, 14 columns, no missing values; one 522,048-byte CSV inside the 522,170-byte official ZIP.
- Nature: synthetic operating records designed to resemble predictive-maintenance data, not measurements from 10,000 machines or 10,000 physical tests.
- Official ZIP SHA-256: `f601f14294bcf190f9d720676b7f0aea46a26cde9ab8ebc7b4f8174d9d26b252`.
- CSV SHA-256: `dc6630cd9b1f0f853922fad78a1b6436570d3f1ec863f1dd5c4340ac56bc8a8e`.

The extracted official CSV is retained in `raw/ai4i2020.csv` under the source CC BY 4.0 terms. The redundant ZIP was downloaded and hashed but is not retained.

## New paper and actual AI experiment

- Di Zhang, Zicheng Ma, Xuefei Jiang and Xinyang Wang, *Risk-Aware and Fair Client Selection for Federated Machine Fault Detection in Edge-Enabled Mechanical Systems*.
- Journal of Dynamics, Monitoring and Diagnostics; published online **2026-12-01**.
- DOI: <https://doi.org/10.37965/jdmd.2026.1716>
- Open PDF: <https://ojs.istp-press.com/dmd/article/download/1716/937/14481>

The paper removes UDI, Product ID and the five failure-mode indicator columns, then uses Type plus air/process temperature, rotational speed, torque and tool wear to classify current `Machine failure`. It explicitly calls the task fault-state detection/classification rather than forecasting.

Protocol:

- stratified row split 64% train / 16% validation / 20% test;
- 20 artificial clients from a class-wise Dirichlet allocation with alpha 0.5;
- six clients selected per round, 20 rounds, two local epochs;
- local MLP hidden layers 64/32/16, AdamW, batch 64;
- validation-only threshold search from 0.05 to 0.95 in steps of 0.01;
- RAFS-FL compared with FedAvg, FedAdam and OortLike, plus five component ablations and weight sensitivities.

Reported test results:

| Method | Macro-F1 | fault F1 | fault recall | PR-AUC | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| RAFS-FL | 0.634 | 0.311 | 0.544 | 0.224 | 0.886 |
| FedAvg | 0.625 | 0.289 | 0.426 | 0.197 | 0.770 |
| FedAdam | 0.491 | 0.000 | 0.000 | 0.034 | 0.500 |
| OortLike | 0.491 | 0.000 | 0.000 | 0.284 | 0.837 |

RAFS-FL's test confusion matrix is TN/FP/FN/TP = 1799/133/31/37. Thus its higher recall comes with more false alarms than FedAvg (133 versus 104). OortLike has the best PR-AUC but predicts no faults at its validation-chosen operating threshold.

## Independent file and split audit

Run `python audit_ai4i.py`. Results are frozen in `audit_summary.json`.

- The official CSV is 10,000 × 14, contains 339 positive labels, 10,000 unique UDI values and no missing cells.
- The target is not literally the OR of the five failure-mode flags in 27 rows: 18 rows have an RNF flag but target 0, while nine target-positive rows have no mode flag. The paper is still right to exclude these flags as near-direct outcome indicators, but “deterministic relationship” is not exact for the deposited CSV.
- A seed-42 stratified 64/16/20 construction reproduces 217/54/68 positives, consistent with the paper's 68 test faults. It is not proven to be the author split because the numeric seed and split manifest are absent.
- In that representative split, **1,736/2,000 test rows (86.8%) have an immediately adjacent UDI row in training**, and 1,926/2,000 (96.3%) have an adjacent row in train or validation. Air/process temperature were generated with sequential random walks, so row-random splitting does not test a future block or unseen machine.
- A fixed 300-tree RF smoke test (not RAFS-FL) gives random-stratified test Macro-F1 0.8055, fault F1 0.6230 and ROC-AUC 0.9702. A chronological 64/16/20 split gives 0.8395/0.6849/0.9589. These are only data-pipeline checks; different class prevalence and a non-federated model make them unsuitable as method comparisons.

## Experimental-unit and reproducibility limits

1. **No physical clients.** The 20 clients are created from one synthetic table with a Dirichlet draw; they are not machines, factories, acquisition sessions or independent domains.
2. **Row-random rather than temporal/device holdout.** Stratification preserves class counts but mixes adjacent synthetic sequence positions across splits.
3. **Unfrozen randomness.** The paper says a fixed seed was used but does not give its value, client assignments or row manifests. Exact scores and the displayed client histograms cannot be reconstructed from the paper and UCI file alone.
4. **Single run.** The paper explicitly states that run-to-run variability and statistical significance over alternative partitions were not evaluated.
5. **No released implementation located.** Architecture and most hyperparameters are described, but no code, environment lock, weights, client manifest or per-round numeric log is linked from the paper page.
6. **Fairness not directly measured.** The method uses a Lyapunov participation queue, but cumulative selection frequencies and Jain's fairness index are left to future work.
7. **Model-selection scope.** Hyperparameters and thresholds use validation, but multiple method/ablation/sensitivity decisions share the same single partition. There is no external confirmation set.
8. **Communication trade-off.** The paper estimates 356.2 kB per round versus 164.4 kB for FedAvg/FedAdam, about 117% additional payload.

## Suggested core wording

> AI4I 2020 is a 2020 CC BY 4.0 synthetic predictive-maintenance table (10,000 rows), newly paired here with the 2026-12-01 RAFS-FL paper. The paper uses a 64/16/20 stratified row split and simulates 20 non-IID clients; RAFS-FL reports Macro-F1 0.634, fault F1 0.311 and ROC-AUC 0.886. The clients are artificial partitions rather than devices, the fixed seed/client manifest and code are absent, and an independent seed-42 audit finds 86.8% of test rows immediately adjacent in UDI order to a training row. Treat the result as a single-partition synthetic proof of concept, not real cross-machine or future-failure validation.
