# Candidate audit — Rangpur 11 kV feeder fault dataset

## Decision

**Recommend inclusion**, in the AI × mechatronics / intelligent electrical
equipment fault-diagnosis direction, with a prominent **simulation-only** flag.
It is a very recent, versioned, CC-BY release with a real multi-task AI benchmark,
fixed group splits, an explicitly location-disjoint fresh set, executable code,
trained weights, and detailed result files. It should not be described as field
validation or as a validated power-system digital twin.

## Identity and provenance

- Title: *Simulated feeder-head fault dataset and code: sixteen 11 kV feeders,
  Rangpur, Bangladesh*.
- Official DOI/version: `10.17632/t78rhzbptv.1`, version 1.
- Platform publication: 2026-12-01. Deposited `CITATION.cff` release date:
  2026-11-27. Keep both labels; do not backdate the Mendeley publication.
- Contributor shown by the repository: Md Shohel Sheikh, Begum Rokeya University.
- License: CC BY 4.0 for data/results/figures; MIT for code/notebooks.
- Official record: <https://data.mendeley.com/datasets/t78rhzbptv/1>.

## Scale and coverage

The record has 19,904 simulated events across 16 feeders (88.1 km total):
11,904 main, 4,000 fresh at the same location blocks, and 4,000 `fresh2` whose
fault positions are restricted to the held-out main-test blocks. Every waveform
is 1,280 time steps × 6 channels (`Va,Vb,Vc,Ia,Ib,Ic`), 0.2 s at 6.4 kHz.

The official record contains nine objects totalling 618,555,521 bytes
(589.90 MiB). This audit downloaded the complete documentation/code/results
archive, all CSV tables, README and waveform MD5 list: 31,429,927 bytes
(29.97 MiB). All four local SHA-256 values match the official API. The three
large waveform HDF5 files and trained-model archive remain at the official
entry; their official sizes and SHA-256 values are preserved in
`source_manifest.csv`.

The public delivery retains the 360-row representative subset, audit outputs,
reproduction scripts and the official small README/MD5 list. The two locally
audited ZIPs and all extracted full CSV tables are not mirrored here; their
coverage and hashes remain in `source_manifest.csv` and the official DOI is the
authoritative complete-data entry.

## AI experiment evidence

The deposit supplies ANN, XGBoost, CNN-LSTM, GRU and Random-Forest code/results
for event-level fault detection, six-class fault classification, and distance
localization. The stored three-seed XGBoost main test result reports detection
accuracy 1.000, classification accuracy 0.99610, macro-F1 0.994995, and mean
localization MAE about 0.324 km. The stored location-disjoint `fresh2` analysis
reports 4,000 events, detection accuracy 0.99975, classification accuracy
0.99575, and conventional-fault localization MAE 0.34139 km (1,924 events),
versus Takagi 0.36864 km.

As an independent executable smoke test, `smoke_reproduce.py` trained fixed,
untuned scikit-learn ExtraTrees models only on main split 0 (8,372 events; 224
deposited groups). On held-out main split 2 it obtained 0.99777 detection
accuracy, 0.98997 six-class accuracy, and 0.70234 km all-fault localization MAE;
on `fresh2`, 0.999 detection accuracy, 0.99375 six-class accuracy, and 0.78730 km
all-fault MAE. These are usability checks, not claimed paper-score reproductions.

## Split and duplicate audit

- Main group split: train/validation/test = 8,372/1,738/1,794 events.
- Physical fault-location groups = 112/24/24; independently seeded no-fault
  pseudo-groups = 112/24/24. Thus the deposited `group` field has 224/48/48
  unique values, not 112/24/24 total. This nuance matters when counting units.
- No main group crosses train/validation/test. Fresh is labeled split 3 and
  intentionally reuses the main location universe.
- All 24 derived `fresh2` fault-location groups are exactly the 24 held-out main
  test fault groups; none are missing or extra.
- Duplicate event IDs: 0. Exact duplicate metadata rows: 0. Exact duplicate
  26-column feature rows: 0. Exact feature-row hashes shared between any main,
  fresh, or fresh2 partition: 0.
- Feature-to-label row order matches exactly under the two deposited feeder
  covariates for both main+fresh and fresh2.

The representative CC-BY subset has 360 rows: one event from each of 320 main
groups, one fault event from each of 24 `fresh2` location groups, and one
no-fault `fresh2` event per 16 feeders. Selection is deterministic by event ID.

## Leakage and validity cautions

The group split controls exact feeder × 10%-position blocks, and the package
includes a positive leakage-control script. However, all splits use the same
analytical simulator, the same 16 feeder topologies and source family, and
engineered features that include Takagi distance and pre-fault-referenced
current changes. `fresh2` is location-disjoint, not topology-, simulator-, or
institution-disjoint. Performance may therefore reflect simulator regularity.

The depositor states there is no comparison against a short-circuit program,
an electromagnetic-transient program, or field records; feeders omit laterals,
distributed generation and capacitor banks, and all zones share one upstream
source. Results must remain explicitly synthetic.

No independently published associated-paper DOI was verified. Treat the data
record and its deposited experiment artifacts as the evidence source unless a
paper DOI is later verified separately.

## Reproduce this audit

The compact repository hand-off does **not** include the audited 29,211,408-byte
`03_data_tables.zip` or its full extracted CSV tables. Before running either
script, download that named object from the official Mendeley v1 record linked
in `SOURCES.md`, verify SHA-256
`2ca8a927c3ff4d04134ebf2f8f6b98a0871c826e74097e03bfb554e6de625c35`,
and extract its CSV files under `extracted/03_data_tables/` beside the scripts.
Without that prerequisite, the commands below are archival recipes and will
fail on the first missing full-table input; the checked outputs already produced
from the isolated full audit are retained in this directory.

```bash
python audit_feeder.py
python smoke_reproduce.py
```

Outputs: `audit_summary.json`, `representative_subset.csv`, and
`smoke_experiment_results.json`.
