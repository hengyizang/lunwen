# P268 audit

Springer Version of Record: 2026-12-16. DOI: https://doi.org/10.1007/s10791-026-10866-8

AI4I 2020 (existing D90): 10,000 synthetic cross-sectional rows; 339 failures. Six class-weighted models; stratified 80/20 holdout (n=2,000, seed 42) and 5/10-fold CV. LightGBM holdout F1 0.809, PR-AUC 0.875, ROC-AUC 0.982; 10-fold F1 0.788 +/- 0.056. Physics features raised CV F1 from 0.735 to 0.788 (p=0.008).

Critical limits: AI4I has no longitudinal machine identity. RUL is a simulated projection over virtual tool wear, not validated run-to-failure prognosis. Cost savings are from an illustrative assumed cost model. No real factory deployment. One seed; no hyperparameter tuning. Dataset CC BY 4.0; article CC BY-NC-ND 4.0. Springer supplementary S1 contains implementation; public code repo not independently verified. No data copied or mirrored.
