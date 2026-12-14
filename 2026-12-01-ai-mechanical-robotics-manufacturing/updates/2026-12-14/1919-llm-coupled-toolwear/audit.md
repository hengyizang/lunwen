# P266 — LLM-coupled interpretable tool wear monitoring

## Identity and date
- Yuntong Chen, Yingqi Li, Qiwen Shen, Guobin Zhao, Xitian Tian, Lijiang Huang.
- *LLM-coupled interpretable tool wear monitoring with multi-evidence reasoning in CNC machining*.
- arXiv:2611.34270v1; first submitted 2026-11-25 12:32:30 UTC; DOI 10.48550/arXiv.2611.34270 (arXiv DOI, not journal DOI).
- Source: https://arxiv.org/abs/2611.34270

## Actual AI experiments
1. Diagnostic layer: PCA-Loading feature selection + IPSO-SA hyperparameter optimization + GRU sequence classifier for three progressive wear states. Pareto configuration uses 10 of 84 original features and reports 98.38% macro-F1 on PHM2010. The paper reports 540 feature-selection runs, 3,000 architecture-comparison runs and 4,500 hyperparameter-optimization runs.
2. Reasoning layer: LLM consumes structured, precomputed evidence (predicted class, confidence, feature attributions, temporal trends, cross-model review flag); it does not inspect raw vibration or author safety-critical numeric values. Three LLMs are evaluated; the available detailed setup specifies DeepSeek V4 Flash, temperature 0, max 2,048 tokens, one pass/no retries.
3. Reasoning evaluation: 552 evidence records, from three diagnostic seeds (184 test samples per seed). Three experienced CNC engineers blindly rate randomized LLM reports against basic and enhanced rule templates. Authors report LLM reports outperform both templates, while the enhanced template recovers 59–77% of the improvement; this suggests evidence organization accounts for much of the gain.

## Data and access
- PHM Society 2010 milling challenge: six cutter records C1–C6, approximately 800 MB each; C1/C4/C6 have wear labels, C2/C3/C5 are unlabeled test records. Each cutter has 315 cuts; 945 labeled passes across the three labeled cutters. Seven synchronous channels at 50 kHz are available in the benchmark; this study uses triaxial vibration, extracting a stable 50,000-point segment per pass. Official access: https://phmsociety.org/phm_competition/2010-phm-society-conference-data-challenge/ . The official page does not state a clear redistribution license; link only, do not mirror.
- NASA Ames Milling: NASA PCoE milling wear dataset; public mill.zip, records from 16 cases, 146 records used by this study, 21 missing VB labels. Different materials, sensor configuration and cutting conditions. Official landing page: https://data.nasa.gov/dataset/milling-wear ; NASA PCoE repository: https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/ . NASA catalog points to U.S. Government Works policy; retain official download link and attribution.
- These are pre-existing datasets, not new releases. No new dataset ID is assigned in this update.

## Split, unit and leakage audit
- The paper describes leave-one-tool-out evaluation for the PHM2010 diagnostic layer. There are only three labeled physical cutters (C1/C4/C6), so the independent group count is three; 945 passes are not 945 independent tools. Do not randomly split windows/passes across folds and call that unseen-tool generalization.
- PHM2010 has a single principal operating regime; this does not establish unseen cutting-condition or unseen-machine generalization.
- NASA cross-dataset test concerns the reasoning layer applied to precomputed evidence and is not evidence that the GRU diagnostic model was trained/tested cross-domain.
- Exact split manifest, code, model checkpoints and full prompts were not verified as public in the arXiv release. Reproduction remains partial.

## Admission decision
P266 qualifies as a new AI research record because the paper reports a concrete model, quantitative benchmark, cross-dataset reasoning test and human evaluation, with public original benchmark access. The underlying datasets are old and are not re-registered. Data redistribution is not performed because PHM Society terms are not explicit and the paper does not supply a separately licensed raw-data package.

## Limitations
- Preprint only; no journal peer-review/version-of-record evidence identified in this run.
- 98.38% is a three-tool benchmark result, not a broad industrial reliability estimate.
- LLM factual reliability is constrained by the structured interface; this is not free-form autonomous maintenance control.
- Full code, checkpoints, split manifest and prompts remain unverified.
