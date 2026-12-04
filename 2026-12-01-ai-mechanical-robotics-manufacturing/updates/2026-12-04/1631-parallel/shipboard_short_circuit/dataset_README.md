# Supplementary Dataset S1 — revised preview

Manuscript applsci-4681564. This is a locally verified revision preview; no upload or publication is implied.

## What is included

- `fresh_cohort/`:2,200 raw three-phase current records, complete simulation metadata,26,400 original frozen-model predictions,summary and retained bootstrap scores.
- `original_cohort/`:canonical352-record clean reference,raw-current AWGN predictions and six-condition frequency/phase-offset predictions. Grid treatments reuse the352base-record identities.
- `aligned_control/`:20,416 predictions from two contemporaneous arms and four folds on the existing352/2,200record cohorts; all scores and retained sampling indices. This is supplementary reuse of previously inspected targets,not a new independent confirmation.
- `awgn_uncertainty/`:the six paired KD-minus-CE contrasts,point estimates,record ordering and retained10,000sampling indices.
- `figure_source_data/`:source data for all11PDF figures. `figure_06_independent_source_data.csv` is the revised condition/combined-grid source. Also includes the black-interval endpoints.
- `supporting_results/`:representation-screen and backbone confusion matrices,source-validation results,model complexity,and timing repeats.
- `provenance/`:simulator/training configuration,source/original record metadata,one EWT raw anchor,and numerical-verification summaries.
- `code/recompute_revision.py`:portable current-analysis entry point. `code/recompute_results.py` is the retained older original-only helper; it does not calculate the added revision intervals.

## Recalculate

Install NumPy,pandas and scikit-learn in a compatible Python environment,then run from any extracted directory:

```bash
python code/recompute_revision.py
```

This writes `recomputed_revision_results.json`,recalculating original/fresh/noise/grid/aligned metrics and all original-fresh,AWGN and aligned paired intervals. `--skip-intervals` computes point estimates only. It needs no original checkout,model weights,image caches,network,or private filesystem path. Complete sampling indices are retained for both aligned cohorts. Newly produced files are intentionally outside the immutable input manifest.

## Definitions and scope

Scores in CSV/JSON are fractions; multiply by100 for percentages. Differences and interval bounds multiplied by100 are percentage points. Domain-balanced scores calculate each fold/domain metric before equal averaging; fold predictions do not create new independent records. Macro-F1 includes all11labels,with absent-denominator class F1set to zero.

The revised heatmap calculates each condition separately within each fold/domain. The combined-grid score pools six conditions within each fold/domain before scoring. Their Macro-F1 values need not agree,even with equal record counts. The independent-grid treatments are paired changes of the same base records.

The original fresh-cohort analysis uses2,000paired stratified base-record resamples(seed2026102301);AWGN uses10,000(seed2026111901);the aligned control uses5,000per cohort(seed2026112001). Models/folds and relevant AWGN levels share each base-record draw. Intervals are marginal percentile95%,not simultaneous or multiplicity-adjusted intervals,and condition on retained models and simulator. A zero-containing interval does not prove equivalence or non-inferiority.

Raw data are synthetic outputs of the specified reduced circuit,not vessel/laboratory/HIL measurements. The2,200fresh records were generated after the original12checkpoints/protocol were locked and did not augment source training. The later aligned-control models reuse this existing cohort; their results remain separately named. Representation-screen EWT models and continued primary EWT models have different training histories;their scores must not be substituted for one another.

No model weights or1.3GBimage cache is included. Full training/simulation code and checkpoints remain available from the corresponding author on reasonable request. The included scripts recompute reported principal metrics and uncertainty from saved predictions;they do not retrain the models.

Input file identities are recorded in `SHA256SUMS.json`. The corrected figure and analysis-source metadata replace the outdated grid-heatmap export. Historical manuscripts/ZIPs outside this revision preview are retained separately.
