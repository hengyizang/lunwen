# Candidate audit: tower-crane partial-trajectory ML + Qwen dataset

## Decision

**Qualified with a privacy/redaction warning.** This is a recent, openly downloadable
AI × mechanical/robotics dataset with real model experiments, participant-held-out
evaluation, executable notebooks, raw simulator logs, processed data and saved
predictions. It is suitable for the main list only if the local delivery does **not**
redistribute the complete upstream ZIP: the public ZIP contains a file explicitly
named `participant_key_PRIVATE.csv` and several audit/manifest tables whose absolute
source paths expose first-name folder labels. That conflicts with the record's claim
that the data are anonymized.

The files in this audit package were selected to contain only `P01`–`P05`
pseudonyms and no source paths or participant-key tokens. The complete upstream ZIP
remains available at the official Mendeley entry and must be handled as potentially
identifiable data until the depositor repairs it.

## Identity, version chain and first-party URLs

- Title: *Early Prediction and Evidence-Grounded LLM Explanation of Geometric
  Hook-Path Efficiency from Partial Human-Operated Tower-Crane Simulator
  Trajectories*.
- Authors on the repository record: Syed Muhammad Umair Arif and Hashim Ali;
  Nazarbayev University is attached to the second contributor.
- Current public record (v2): <https://data.mendeley.com/datasets/npvyrh4hbf/2>
- Current DOI: <https://doi.org/10.17632/npvyrh4hbf.2>
- v1 record: <https://data.mendeley.com/datasets/npvyrh4hbf/1>
- v1 DOI: <https://doi.org/10.17632/npvyrh4hbf.1>
- v1 publication timestamp: `2026-11-24T19:39:31.732Z`.
- v2 publication timestamp: `2026-11-26T16:17:20.212Z`.
- License on both records: Creative Commons Attribution 4.0 International,
  <https://creativecommons.org/licenses/by/4.0/>.
- The record's `articles` array is empty. The README names an “associated research
  paper”, but gives no publisher page, DOI, venue or bibliographic publication
  record. Therefore treat this as a data/research-software artifact, not as a
  formally published paper.

The version comparison is exact: v1 has one ZIP; v2 retains the byte-identical ZIP
and adds one README. Thus v2 is a documentation-only update, not new observations or
new experimental outputs.

| Upstream object | v1 | v2 | Bytes | Upstream SHA-256 |
|---|---:|---:|---:|---|
| `Tower crane training ML and LLM codes and data.zip` | yes | yes | 7,715,459 | `d28068de7efc24018178ca65e1b657d49547417fda13849d795d29e132dffb58` |
| `README.md` | no | yes | 10,214 | `bcaaed95fdcd74dcdc11755698c7ed0c1a66335fe1635e8e0b4c182e62e4e4f8` |

The ZIP expands to 265 files and 21,442,310 file bytes (270 ZIP entries including
directories). Its internal file dates are not publication dates.

## Data actually inspected

The archive includes 30 simulator sessions: five participants × two modalities
(Desktop and VR) × three levels. The raw-file catalog reports 30 unique SHA-256
hashes, 12,003,705 raw-log bytes and no byte-identical duplicates. Session audit
counts are 178,300 continuous rows, 875 event rows, 69 pickup events and 70 delivery
events. The paired episode set contains 69 valid pickup-to-delivery trajectories.

The compact processed objects retained here are:

- `episode_timeseries.parquet`: 72,302 rows × 17 columns, 69 episodes, five
  pseudonymous participants; 2,873,655 bytes; no missing cells or duplicate full
  rows in this audit. Observed timestamp differences average 0.04995 s (about 20 Hz),
  median 0.052 s, range 0.001–0.060 s. This contradicts a notebook note that calls
  the continuous stream “50-Hz”; use the timestamps, not that prose claim.
- `final_ml_ready_fixed_time.csv`: 276 rows × 34 columns; four rows for each of 69
  episodes at 3, 5, 8 and 10 s; five participants; no missing cells or duplicate
  full rows; 129,356 bytes.
- 26 primary trajectory features are listed in `final_ml_feature_manifest.csv`.
  Identifiers/context/targets are separated explicitly. The two targets are final
  path efficiency and remaining time.

The simulator-log filenames indicate April 14–17, 2026, but the public record does
not provide a formal collection protocol or independently documented collection
date. Do not substitute filename dates for repository publication dates.

## Actual AI experiments and evaluation evidence

Task: regress final geometric hook-path efficiency from only the first 3, 5, 8 or
10 seconds of a human-operated tower-crane trajectory. Evaluated methods saved in
the phase-1 leaderboard are TrainMean, LevelMean, current partial efficiency, Ridge,
ElasticNet, RBF-SVR, ExtraTrees, XGBoost and CatBoost. The archive also contains a
TabPFN notebook, but no TabPFN rows in the delivered phase-1 leaderboard; do not
claim a completed TabPFN result.

The primary split is outer Leave-One-Participant-Out / LOSO. For tuned classical
models, notebooks perform inner participant-LOSO using only the four outer-training
participants. Each horizon is modeled separately, so the four copies of an episode
do not cross between train and test within a horizon. The actual independent
generalization units are only **five participants**, not 69 episodes or 276 rows.

Best saved phase-1 rows:

| Horizon | Model/configuration | n episodes | MAE | RMSE | R² | Spearman ρ |
|---:|---|---:|---:|---:|---:|---:|
| 3 s | CatBoost, level + trajectory, default | 69 | 0.139834 | 0.170223 | 0.380800 | 0.639715 |
| 5 s | CatBoost, level + trajectory, default | 69 | 0.133242 | 0.165021 | 0.418067 | 0.647132 |
| 8 s | CatBoost, level + trajectory, tuned | 69 | 0.134302 | 0.168818 | 0.390986 | 0.601863 |
| 10 s | ExtraTrees, level + trajectory, default | 69 | 0.137823 | 0.165791 | 0.412630 | 0.524954 |

At every horizon, the LevelMean LOSO baseline has MAE 0.141706, RMSE 0.170237 and
R² 0.380700. Thus the headline 5-s CatBoost improves MAE by only 0.008464 absolute
(about 5.97%) over a strong level-only baseline. Participant-level comparison says
CatBoost beats LevelMean for three of five held-out participants, and is worse for
two.

The phase-2 saved checks provide useful but not independent confirmation:

- 10-seed 5-s CatBoost: MAE mean 0.136456, SD 0.003272, range
  0.131369–0.141185; R² mean 0.406934, SD 0.023746.
- Within-level target permutation: 100 permutations, observed MAE 0.133242, null
  mean 0.156435, empirical p = 1/101 = 0.00990099. The archive reports a binomial
  interval of 0–0.036217.

The same five participants were used to compare many horizons/models and then to
select/re-run the 5-s configuration. Consequently, phase 2 is not a new external
holdout and the “best” row is subject to selection optimism. Confidence intervals
over only five held-out participants are not supplied.

Qwen3 was also evaluated as a direct tabular predictor. Its negative results are
important and should not be omitted:

| Local model | Prompt mode | n | MAE | R² |
|---|---|---:|---:|---:|
| Qwen3 4B Q4_K_M | 3-shot | 69 | 0.153859 | 0.186546 |
| Qwen3 4B Q4_K_M | zero-shot | 69 | 0.304363 | -1.855106 |
| Qwen3 8.2B Q4_K_M | 3-shot | 69 | 0.169444 | 0.052059 |
| Qwen3 8.2B Q4_K_M | zero-shot | 69 | 0.259416 | -1.135962 |

All four are worse than 5-s CatBoost; all are also worse in MAE than LevelMean.
Three-shot examples are drawn only from outer-LOSO training participants.

The “grounded explanation” experiment reports precision/recall/factor-set/effect
accuracy of 1.0 for both Qwen models over 69 cases and prediction-echo absolute
error around 2.7e-7. These are constrained-format evidence-repetition checks: the
prompt supplies the OOF CatBoost prediction and SHAP factor set. They do not prove
independent semantic correctness, causality or safe crane recommendations.

## Leakage, validity and reproducibility audit

- **Participant leakage:** outer participant-LOSO and inner participant-LOSO are
  implemented in the model notebooks. This protects the headline result against
  episode-level identity leakage.
- **Temporal leakage:** the ML table labels early features (`*_so_far`) separately
  from final targets, and horizons are modeled separately. However, the archive
  does not include the full feature-construction notebook that generated all
  downstream episode/ML tables: `01_Load_and_Reshape_Raw_Logs` explicitly stops
  before event pairing and feature calculation. Saved tables and QC are available,
  but end-to-end reconstruction of the 69 episodes and 26 features from the 30 raw
  logs is therefore incomplete. This prevents a fully independent code audit of
  all boundary/interpolation choices and future-information exclusion.
- **Level confounding:** all best rows use the level feature, and LevelMean itself
  is strong. The within-level permutation test helps show residual trajectory
  signal, but the absolute gain remains small and heterogeneous across participants.
- **External validity:** simulator data, five people, one scenario family and no
  held-out simulator/site/task. Do not claim real-crane, safety-critical or
  cross-site performance.
- **Reproducibility:** notebooks, saved predictions, Python 3.11.7, an initial pip
  freeze, local Qwen model tags/quantization and result tables are present. The
  v2 README is partly reconstructed from filenames and itself says exact settings
  must be checked in the notebooks. Ollama/model availability is an external
  dependency.

## Privacy/redaction finding

The public record describes the data as anonymized, but its ZIP contains:

1. `data_ml/audit/participant_key_PRIVATE.csv`, which maps named source folders to
   `P01`–`P05`; and
2. multiple CSVs (including the supposedly anonymized raw-file catalog, session
   audit, events table and episode manifest) with absolute source paths that repeat
   those first-name folder labels.

No names are reproduced here. The complete ZIP should not be mirrored. The safe
subset in this package excludes raw logs, source-path tables, the participant key,
notebooks with cached path output and raw LLM response dumps. A responsible main
entry should explicitly warn users to obtain the full artifact from the official
record and to inspect/remove identifying path metadata before further sharing.

## Package contents

- `official_metadata/`: first-party v1/v2 record JSON, file-list JSON and the v2
  README.
- `processed_data/`: pseudonym-only full processed episode time series, fixed-time
  ML table, feature-role manifest and QC/exclusion tables.
- `results/`: compact first-party model/baseline/validation/Qwen result tables.
- `environment/`: saved Python/pip and local-Qwen metadata.
- `SOURCE_MANIFEST.md` and `SHA256SUMS`: provenance and local integrity.

All copied data remain attributed to the Mendeley record's contributors and are
redistributed under CC BY 4.0. This audit report is a factual review and does not
imply depositor endorsement.
