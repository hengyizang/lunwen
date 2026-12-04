# Biometric Behavioural Study evaluations

One frozen dataset, one static study configuration, one notebook per algorithm, one master
notebook. The release has two archives: `playbooks.zip` (this folder) and `dataset.zip` (the
input). Unpack both into one folder so that `playbooks/` and `dataset/` sit side by side.

```
playbooks/                     this folder
  README.md                    this file
  config.yaml                  the study: protocols, input groups, windows, statistics, algorithms and their parameters
  requirements.txt             the exact versions every published number was computed with
  scripts/dataset.py           the loader every notebook imports: dump identity, cohort table, telemetry frames
  <algorithm>.ipynb            one notebook per algorithm, the falsification test, the association-rule analysis, the master
  runs/<algo>/<block>/         measured results: metrics.json and window_scores.parquet per configuration block
  runs/<algo>/derived/         what a notebook produces beyond its blocks (association_rules_v2 only)
  results/                     derived: aggregates, statistics, exports, figures, REPORT.md
dataset/                       the input: one pseudonymised SQL dump and its dataset sheet, manifest.pdf
```

## Reproduce

```bash
cd playbooks
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace master.ipynb                 # every notebook except association_rules_v2, then the report
jupyter nbconvert --to notebook --execute --inplace association_rules_v2.ipynb   # reads the random forest and LOF blocks
```

Or open any `<algorithm>.ipynb` and run it top to bottom: it reads `config.yaml` through
`scripts/dataset.py`, builds its features in memory, runs every configuration block it owns, shows
the result after each block, and writes the block folder. A block whose folder already holds a
result with the same fingerprint (configuration, dataset hash, code of the model and protocol
cells) is skipped; set `STUDY2_FORCE=1` to recompute, `STUDY2_BLOCKS=primary,sweep` to run only
some block kinds. The code that builds the supplementary splits and the alternative feature sets
enters the fingerprint only through its settings in `config.yaml`; after editing it, rerun those
blocks with `STUDY2_FORCE=1`. An edit to the loader that cannot change the frames it returns (a move, a folder rename) is listed
in `loader_history` of `config.yaml` and does not invalidate the blocks; any other change to it does. Nothing is cached:
`dataset.py` parses the dump on every start, which takes well under a minute.

## While a notebook runs

Every block outside `falsification.ipynb` prints its own report and writes `figure.png`,
`figure.svg`, `per_operator.csv` and `report.md` next to its numbers, so a folder can be read without
opening anything else. A block that takes minutes writes a line every minute to the cell output and
to `runs/<algorithm>/progress.log`, so a headless run can be watched from outside:

```bash
tail -f runs/minirocket_multiclass/progress.log
```

That log is working state, not a result: the notebook deletes it when it reaches the end and it is
not part of the release, so it survives only a run that failed, where it says how far the run got.
The slowest notebooks are `minirocket_multiclass`, about 50 minutes of block time, and
`falsification`, about 27 minutes (`duration_s` in the block headers): MiniRocket convolves every
window with ten thousand kernels, and the falsification notebook trains the 1D-CNN. `hist_gbdt` and
`gaussian_template` follow at about a quarter of an hour each.

## Optional: a faster start

A reader who reruns one notebook repeatedly can write the parsed frames once, one parquet file per
recording, and point the loader at them:

```bash
python3 -c "import sys; sys.path.insert(0, 'scripts'); import dataset; print(dataset.materialise())"
export STUDY2_RECORDINGS=<the folder printed above>
```

The folder is a derived copy of the dump and nothing more. Unset the variable and everything reads
the dump again.

## How to read a notebook

Every algorithm notebook has the same cells: the study configuration, the data, the window
representation, the day splits, the model (the only algorithm-specific code), the evaluation
protocol (the same cell in every notebook of its kind: one-class verification, Lane B, or shared
identification, Lane A), the block runner, then the blocks: the primary matrix (three input groups
x three day protocols) and the ablation row (the actuator group without its joint positions, on
the primary protocol).
The five notebooks in `window_sweep.algorithms` add the window sweep; the six one-class detectors
add the within-day decomposition, the representation test, the negative controls with the
pose-level diagnostic, the supplementary splits (run for OC-SVM and LOF) and the day-pair drift
matrix.
`falsification.ipynb` holds the three supervised one-vs-rest cells of the planned falsification
test; `association_rules_v2.ipynb` holds the association-rule analysis under the paper's protocol.

## The result of one block

`runs/<algo>/<kind>__<preset>__<split>__w<W>_s<S>[__feature_set][__control]/`

* `metrics.json`: a `run` header (the block configuration, the fingerprint, the dataset hash,
  the code hash, the environment, the feature names, the start, finish and duration) followed by the metric tree:
  per-operator threshold, EER, FAR, FRR, per-day and per-task EER, the cohort macro with an exact
  bootstrap interval over operators (every distinct resample enumerated), the median and worst operator, decision-level pooled FAR
  and FRR, the pooled EER with its bootstrap (Lane B); top-1, balanced accuracy, macro F1, the
  confusion matrix and per-day top-1 (Lane A).
* `window_scores.parquet`: one row per test window, one score column per operator.

Every block folder holds these two files. `falsification` ends its folder names with the cell name, and
`association_rules_v2` names its folders `<regime>__<model>__lane<A|B>__<tokens>__<unit>__<preset>__<split>__w<W>_s<S>`.
`association_rules_v2` also writes `derived/` beside its blocks (figures, tables, rule lists, `summary.json`).

## Protocols

| Protocol | Train | Threshold from | Report on |
|---|---|---|---|
| `d1d2_val_d3_test_d4d5` (primary) | D1-D2 | D3 | D4-D5 |
| `d1d3_val_d4_test_d5` | D1-D3 | D4 | D5 |
| `d1d4_cv_test_d5` | D1-D4 | out-of-fold GroupKFold over D1-D4 | D5 |

Every operator is the genuine target in turn; every other operator is an impostor. The day the
operating point is chosen on is never a day that is reported on.

## Columns of the dump the study does not use

In the `recordings` table, `label`, `notes`, `attack_type`, `swap_at`, `swap_user_id` and
`source_recording_id` are empty in all 320 rows: they belong to a recording mode this study did not
run. `edited_at` is empty too. The operator of a recording is `users.study_participant_code` through
`recordings.user_id`.

## Privacy

Participants appear only as P-codes. No name, path or machine identifier is written into any
file under this folder. The timestamps in the dump are shifted per operator by a private whole
number of days, which keeps every interval within one operator and hides the calendar dates.

## Where the shared code lives

`scripts/dataset.py` is the one module every notebook imports; the dump it parses sits in
`../dataset/`. Every notebook puts `scripts/` on the path in its setup cell, and every block records
the hash of `scripts/dataset.py`, mapped through `loader_history` in `config.yaml`.

## AI disclosure

Anthropic Claude Opus 5.5 (Claude Code, Ultracode) was used to write and revise parts of the
notebooks and scripts and to check the files for correctness, formatting and linting; the author
reviewed and approved all of it.
