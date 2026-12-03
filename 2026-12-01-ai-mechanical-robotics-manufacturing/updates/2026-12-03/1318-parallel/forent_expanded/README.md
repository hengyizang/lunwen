# ForEnt expanded forest-entrapment data: version and AI-protocol audit

## Recommendation

**Recommend inclusion as a substantive robotics dataset update, with the current 16-sequence release and the published 11-sequence AI experiments kept strictly separate.** The latest Zenodo record was created on 2026-12-02 and changes every site archive relative to the preceding record. It is therefore more than a citation-only metadata refresh. However, no paper has yet rerun the published baselines on the full expanded release.

## Current public data

- Official record: <https://zenodo.org/records/24692078>
- Data DOI: `10.5281/zenodo.24692078`; concept record `23802852`.
- Zenodo API creation: **2026-12-02 17:46:54 UTC**; record-declared publication date: **2026-11-30**. These are recorded separately.
- No semantic `version` string is declared. It is the third record in its Zenodo version chain, so it should not be called “v3” without qualification.
- Licence: CC BY 4.0. The Unitree URDF and bundled message definitions retain their upstream licences.
- Current size: **93,061,014,182 bytes** in 11 files: README, `common.zip`, `videos.zip`, and eight per-site archives.
- Scope stated by the current official README: 8 forest sites, 16 forward/reverse sequences, approximately 2.5 km, and over 140 entrapments. Collection dates in the record are 2026-08-25 through 2026-10-09.
- Streams include RGB-D, LiDAR, IMU, joint state/commands, foot force, power, third-person video, SLAM trajectories and 3-D maps. Two annotators label each walk independently, followed by a consensus pass with intervals, type, fall, severity and interventions.

The full 93 GB release was not mirrored. This candidate retains the complete official README and API/file-hash snapshots. The official record remains the authoritative raw-data entry.

## Substantive revision check

`audit_versions.py` compares all three records in the current concept chain:

| Record | API created | Declared publication | Bytes |
|---|---|---|---:|
| `23802853` | 2026-11-04 | 2026-10-30 | 93,392,214,093 |
| `24135942` | 2026-11-24 | 2026-11-11 | 93,366,720,996 |
| `24692078` | 2026-12-02 | 2026-11-30 | 93,061,014,182 |

Relative to record `24135942`, the latest README and **all eight site ZIPs have different platform MD5 values**; only `common.zip` and `videos.zip` are unchanged. The total falls by 305,706,814 bytes. The release is thus a real payload revision, not just a modified landing-page date.

## Legacy data and actual AI experiments

The June ForEnt paper and the November U-Balance revision evaluate the earlier artifact, not the expanded data above:

- Legacy raw record: <https://zenodo.org/records/18824718>, DOI `10.5281/zenodo.18824718`, created 2026-03-02, one 31,530,112,733-byte ZIP.
- Legacy scope: **11 sequences, about 1.7 km and 69 entrapments**.
- Dataset paper: Kirdwichai and Tarapore, *ForEnt: A Multi-Modal Dataset for Characterizing Quadruped Robot Entrapments in Forest Environments*, arXiv `2606.19675v1`, first submitted 2026-06-18: <https://arxiv.org/abs/2606.19675v1>.
- Later AI paper: Ayotunde et al., *Uncertainty-Guided Label Rebalancing for CPS Safety Monitoring*, arXiv `2603.25670v5`, v5 dated 2026-11-12: <https://arxiv.org/abs/2603.25670v5>.

### ForEnt paper baselines

The dataset paper freezes DINO-ViT, ResNet-50, EfficientNet-B4 and SIFT visual features and trains a downstream MLP. For each legacy sequence, it trains on the first half and evaluates on the second half, repeats three random initialisations, and excludes paths shorter than 30 m. Reported accuracies vary sharply—for example Seq. 4 reaches 92.60% with EfficientNet-B4, while Seq. 11 reaches only 14.07% with DINO-ViT. A Momentum-Based Observer entanglement baseline has only **16.81% true-positive rate** on the full legacy dataset.

This is an actual learning/evaluation experiment, but it is a within-sequence temporal split: the same site, route, robot and acquisition remain on both sides. It does not demonstrate unseen-site or unseen-campaign generalisation.

### U-Balance experiment

U-Balance represents each legacy ForEnt example as a 5-second, `250 × 9` telemetry window (50 Hz; acceleration, angular velocity and roll/pitch/yaw). It uses a one-time chronological 8:1:1 split:

- train: 1,606 windows, 382 unsafe;
- validation: 163 windows, 86 unsafe;
- test: 164 windows, 22 unsafe.

A GatedMLP predicts behavioral uncertainty, uncertainty-guided label rebalancing modifies training labels, and a Bi-LSTM performs safety prediction. Fourteen classical/deep alternatives and multiple rebalancing methods are compared. On ForEnt, U-Balance reports F1/AUROC/AUPRC of **0.522±0.045 / 0.806±0.050 / 0.323±0.045**, versus the strongest respective baselines of 0.478 / 0.714 / 0.309.

Important limitations:

1. The paper cites the legacy 11-sequence paper and does not establish that the expanded 16-sequence release was used.
2. The split is temporal at window level, not held out by site, route or sequence. The window stride/overlap is not disclosed, so boundary adjacency and overlap cannot be independently audited from the paper.
3. The test set has only 22 unsafe windows. Model-selection uses the validation set, but uncertainty and safety stages share the same partition.
4. v5 says code/data will be released upon acceptance; the paper itself does not provide a frozen implementation artifact. Reproduction is therefore incomplete even though hyperparameter tables are present.

## Files in this candidate

- `raw/README.md`: official current-release README, retained under the dataset's CC BY 4.0 terms.
- `raw/zenodo_record_24692078.json`: current metadata and all platform file hashes.
- `raw/zenodo_versions.json`: complete three-record concept chain snapshot.
- `raw/zenodo_legacy_18824718.json`: legacy record used by the published experiments.
- `raw/arxiv_atom.xml`: official arXiv version/date snapshot for both papers.
- `audit_versions.py`, `derived/audit_summary.json`, `derived/version_files.csv`: independent version and payload audit.
- `source_manifest.csv`, `SHA256SUMS`: provenance, coverage and local hashes.

The downloaded article PDFs and text extracts used during protocol verification are intentionally not part of the deliverable; readers should use the official arXiv links above.
