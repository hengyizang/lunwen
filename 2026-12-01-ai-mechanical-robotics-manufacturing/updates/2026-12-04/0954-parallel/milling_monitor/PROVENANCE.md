# Milling monitoring-scheme research artifact provenance

- Official Mendeley Data: <https://doi.org/10.17632/tczdvdhtvh.1>, Version 1, published 2026-11-17, CC BY 4.0; creator Yuhong Du, Tiangong University.
- No formal paper or paper DOI was located. The internal directory name `ESWA_41633_reproducibility` is not treated as evidence of journal acceptance or publication.
- Official split archives total 7,370,044,126 bytes. The retained representative data include one complete 110,000-row, 4.4 s, 25 kHz three-axis cutting-force trace plus the complete 3,347-cut log and all 216 edge wear readings.
- Actual AI artifact: RidgeCV-skip + MLP and physics-residual model, three seeds, source-domain 160 fit/40 validation/100 held-out, with T01–T03 labels excluded from main training/model selection. M2 force RMSE/MAE/R² is 16.1997/12.1044/0.92348 µm.
- Negative evidence is preserved: PDE variants passed tolerance gates but 0/5 predictive-margin gates; prefix25 adaptation worsened RF, ExtraTrees and ridge. The fixed 152-cut pilot has only three independent tools and sign-flip p=1.0.
- Independence unit is tool trajectory (three tools), not 3,347 cuts or 120 decisions. Retrospective and future-information-free prefix analyses are separated.
