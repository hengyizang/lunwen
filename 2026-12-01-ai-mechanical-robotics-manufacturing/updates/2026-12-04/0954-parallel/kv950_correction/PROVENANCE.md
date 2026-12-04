# D01 KV950 completion audit — 2026-12-04 09:54 Shanghai

- Official dataset: <https://data.mendeley.com/datasets/bp74p26g7w/1>
- DOI/version: `10.17632/bp74p26g7w.1`, Mendeley Data v1; published `2026-12-01T06:29:38.819Z`.
- Licence: CC BY 4.0, as recorded by the Mendeley API and landing page.
- Official body: `RStudio_Reproducibility_KV950.zip`, 6,472,095 bytes, SHA-256 `8c55b4f367a7ef4f53c4b275d705253c479ed546e299cf7b13f095c570426ead`; upstream file modified `2026-11-28T04:49:40.644Z`.
- Source scale: nine raw CSVs, 3,211,703 bytes and 40,309 sensor rows; one KV950 motor, nine propellers, one run per propeller, five PWM stages per run, 45 complete operating-condition summaries. Every raw-file size and SHA-256 agrees with the included manifest.
- Models/tasks: PCHIP, quadratic ridge, ExtraTrees, Matérn-3/2 GPR and an eight-rule Sugeno model predict static thrust (gf) and electrical input power (W) from PWM, propeller diameter/pitch and voltage.
- Interior-PWM test: 27 complete stages (three middle PWM points per propeller), never a random raw-row split. GPR is best: power MAE/RMSE/R2 `5.0261 W / 7.0023 W / 0.98134`; thrust `19.9792 gf / 24.3693 gf / 0.99111`.
- Leave-one-propeller-out test: nine folds, each holding all five stages of one propeller; 45 test stages. ExtraTrees is best: power `11.8488 W / 18.7826 W / 0.93310`; thrust `44.0964 gf / 61.4591 gf / 0.96901`.
- Outputs actually inspected: 630 out-of-fold prediction rows and 18 protocol/model/target metric rows.
- Leakage/generalization boundary: condition-level splits avoid raw-row overlap. LOPO is still within the same motor and test stand; only one run exists per propeller. It does not demonstrate motor-held-out, flight, temporal-repeat or test-stand generalization.
- Reproducibility caveat: internal `BUGFIX_v1_1.md` and `BUGFIX_v1_2.md` document path and single-row Sugeno fixes, but the external record remains v1. The authors state R was unavailable in the file-creation environment, so the complete R pipeline was not executed there; it reimplements earlier Python models and its archived outputs differ from earlier draft figures. Report only the archived R outputs unless both pipelines are reconciled.
- Local execution caveat: this audit environment also lacks R, so code/data/output structure and all hashes were independently checked, but the R pipeline was not rerun.

This is a substantive completion/correction of the earlier D01 delivery, whose README said the ZIP could not be downloaded and therefore did not inspect the predictions or model outputs.
