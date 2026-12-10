# P247 audit
Published 2026-11-23. DOI: 10.3390/info17121197.
Publisher: https://www.mdpi.com/2078-2489/17/12/1197

Five-agent tool-augmented bearing diagnosis system: signal analyst, ML diagnostician, verifier, maintenance planner, coordinator. Deterministic tools include time statistics, kurtogram, envelope spectrum, fault-frequency calculator and peak matcher. Fixed rules overwrite decisions the rules can make; CNN is an auxiliary view.

Evaluation: 360 frozen test cases from 33 Paderborn and XJTU-SY bearings. Location accuracy: MAS 0.673; peak matcher and rules-only 0.664; single agent under the same rules (post hoc) 0.655. 79% of reports contained at least one statement contradicted by tool outputs; quoted values were 95–100% correct. Self-reported confidence AUROC for error detection was 0.53. Thus the study does not establish a meaningful multi-agent diagnostic gain; the rules supply most diagnostic power.

Split: whole-bearing isolation, frozen split hash before test-case sampling. Training: 9 Paderborn bearings; development: 5. Test: 6 seen-condition bearings (120 cases), same 6 at unseen 900 rpm (60), 12 real-damage bearings (100), and 15 XJTU-SY bearings from another rig (80). Effective sample size is closer to bearing count than case count; use bearing-clustered uncertainty.

Data/reproducibility: upstream Paderborn and XJTU-SY datasets are public. Paderborn source license CC BY-NC 4.0; XJTU-SY redistribution license not verified here. Paper states code, frozen prompts, case manifest, split, logs and analyses are openly available at Zenodo 10.5281/zenodo.23546894; revision v1.3: 10.5281/zenodo.24069799. This run did not independently download the archive or reproduce results. Paper license CC BY does not extend to upstream data. No raw data mirrored; no local SHA-256 computed.

Reproduction priorities: pin Zenodo v1.3 and upstream data snapshots; verify manifest, bearing disjointness and split hash; ensure frequency thresholds use training data only; bootstrap by bearing; compare MAS against rules-only and same-rule single-agent.
