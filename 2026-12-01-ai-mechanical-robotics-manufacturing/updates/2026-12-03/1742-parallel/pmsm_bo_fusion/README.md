# PMSM BO-Fusion / PINN evidence package

**Disposition: include as a new dataset–paper pair, subject to the caveats below.** Local end-stage deduplication found no occurrence of `10.3390/machines14080945`, `10.5281/zenodo.21449983`, or `10.5281/zenodo.21450701` in the current core CSV files.

## Identity and dates

- Paper: Xuan Chang, Jingkai Bao, Shaochi Zhang, and Ruisheng Diao, “Channel-Selective BO-Fusion-PINN for Parameter-Generalized Fault Diagnosis of Permanent Magnet Synchronous Motors,” *Machines* 14(8), 945. DOI: `10.3390/machines14080945`. Publisher publication date: **2026-08-18**.
- Redistributable minimal dataset: Zenodo `10.5281/zenodo.21449983`, version **1.0.0**, published **2026-07-20**, **CC BY 4.0**.
- Large archive: Zenodo `10.5281/zenodo.21450701`, version **1.0.0**, published **2026-07-20**, 874.0 MB. Its record exposes “Copyright” rather than an explicit open licence, so this audit does not redistribute it.

The paper date and the dataset date are recorded separately; the journal volume/issue is not treated as the first-public date.

## Actual AI experiment

The study trains physics-LSTM and attention-LSTM branches and selects channel-wise fusion weights with Bayesian optimization; it also compares SASEN and an auxiliary Demag-PINN. The primary reported protocol uses ten seeds (42–51), 120 epochs, batch size 32, Adam, and a deployable two-branch model with 45,445 parameters. Architecture and fusion selection use validation data and are frozen before OOD testing.

The full experiment contains 3,000 training samples from 600 virtual motors, 500 validation samples from 100 motors, and 2,500 test samples from 500 motors. Every motor contributes five samples. The test motors are assigned once to mutually exclusive infinity-norm parameter-offset shells: ID 555 samples/111 motors, Mid 570/114, Far 600/120, Xtm 500/100, Ext 275/55. No motor crosses train, validation, or test according to the paper.

Each sample is a paired healthy/faulty simulation from the same virtual motor. Each window has 300 time points at 0.1 ms spacing (30 ms) and five channels: `u_d`, `u_q`, `i_d`, `i_q`, and electrical speed. Targets are normalized stator-resistance increase and magnet-flux weakening.

Mean total MAE on ID/Mid/Far/Xtm/Ext is 0.0231/0.0369/0.0552/0.0667/0.1011 for the proposed fusion and 0.0206/0.0308/0.0485/0.0651/0.0975 for SASEN. The proposed method improves over its constituent branches, but **does not outperform SASEN overall**.

## Actual extraction and integrity checks

The official 13,655,696-byte minimal ZIP was downloaded and fully extracted. Its Zenodo MD5 is reproduced (`26746490159e7dd7130c07d1fa940f1f`), the ZIP integrity test reports no errors, and all 134 entries listed by the package's own manifest exist and reproduce their embedded SHA-256 hashes. The repository preserves the complete extracted contents and the original MD5/SHA-256 evidence without redundantly storing the ZIP container; the original ZIP remains at the fixed Zenodo URL.

The included ideal raw-data subset contains 900 paired samples: train 300/60 motors, validation 100/20 motors, and 100/20 motors for each of the five test buckets. Within these seven files, all 180 motor-parameter tuples are mutually disjoint across files. `motor_id` values restart inside each file, so parameter tuples—not the local integer IDs—were used for this independent check. The package also includes a separate coupled-fault test with 500 samples from 100 motors. Shapes and per-file SHA-256 values are in `derived/sample_mat_inventory.csv`.

The minimal record is therefore not the full 6,000-sample primary experiment. It is a representative raw subset plus processed tables, logs, MATLAB/Python reproduction code, figures, and metadata. The official large archive link is retained for fuller coverage.

## Leakage and external-validity assessment

- Positive: motor-group-exclusive train/validation/test allocation and disjoint OOD shells prevent windows from the same virtual motor crossing splits; validation-only tuning is frozen before test.
- Residual risk: all motors come from the same analytic MATLAB simulator family. Healthy and faulty windows are paired under the same motor; this is intentional for severity estimation but is not hardware-domain validation.
- Scope: surface-PMSM, open-loop dq-voltage excitation, stator-resistance increase and magnet-flux weakening. No switching PWM, closed-loop PI control, temperature trajectory, bearing/eccentricity fault, IPMSM saliency, or physical rig is established.
- Auxiliary unseen-profile and seed-999 checks use three seeds and a different interval protocol; they must not be conflated with the ten-seed disjoint-shell main table.

## Package contents

- `raw/`: official Zenodo metadata; the fixed CC-BY-4.0 ZIP remains at the URL in `SOURCES.md`.
- `extracted/`: extracted official minimal package.
- `derived/sample_mat_inventory.csv`: independently measured MAT shapes, counts, motor groups, and hashes.
- `derived/extracted_inventory.tsv`, `derived/zip_listing.txt`: extraction audit.
- `audit_summary.json`: machine-readable screening record.
- `SHA256SUMS`: checksums for downloaded and derived audit files.

