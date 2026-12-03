# Data and specimen identifiers

The records are from the authors' earlier single-bolt, single-lap tests on pultruded GFRP plates. The source is a specimen-level summary workbook from those experiments, not a new testing campaign or a set of instrument time histories. Peak load is in kN. Failure mode is the observed post-test label.

| File | Contents |
| --- | --- |
| `raw/GFRP_single_bolt_source.xlsx` | Data-only copy of the source worksheet, **Single-bolted connection**. Original cell addresses, specimen labels, values, formulas and their cached results, campaign notes (in Vietnamese), and the layer-failure legend are retained. An embedded image, printer settings, file properties and authoring-session metadata were removed. |
| `processed/GFRP_frozen.xlsx` | Exact input workbook used for the reported model analysis. `X_inputs`, `Y_targets` and `Trace_splits` contain one row per retained test, joined by `record_id`. `README_QA` contains the field dictionary, counts, mode definitions and split description. |
| `source_row_audit.csv` | Disposition of all 328 worksheet rows after the header in the occupied range. `source_excel_row` is the actual Excel row, not a zero-based index. For an excluded control, follow `matched_retained_excel_row` to the retained row; the excluded row has no separate model `record_id`. Empty fields mean “not applicable”. |

## How the counts relate

The four experimental articles report 40, 84, 80 and 144 specimen occurrences (348 total). Twenty-eight M16 tests were reported in both Campaign I papers. They were already counted only once in the source workbook; the deposit does not fabricate a second set of source rows for them. The worksheet thus contains 320 entries with measured outcomes. The eight intervening blank separators are not specimens.

Source rows 101–104 (Campaign II, `NS-16-3-1` to `NS-16-3-4`) correspond to retained rows 2–5 (Campaign I, `NS-16-1` to `NS-16-4`). Each pair has the same material, geometry, load and failure mode. Following the authors' control-reuse record, the second entries were excluded. No replicate was removed because of its error, load or failure mode. The resulting 316 tests comprise 96, 76 and 144 tests in Campaigns I, II and III, respectively.

## Reading the source

| Excel columns | Interpretation | Destination or role |
| --- | --- | --- |
| A–B | Connection type (campaign 1, 2 or 3); original specimen label | Trace only |
| C–E | Pultruded plate grade; glass-fibre sheet (GFS) stacking code; total sheet ply count | Pre-test inputs. Stack `0` denotes no GFS. Preserve stack symbols and sequence order. |
| F–I | Thicknesses in mm: base plate, glass-fibre mat (GFM), unidirectional constituent (UD), and added GFS, respectively | Pre-test inputs. Base plate thickness is the sum of GFM and UD. |
| J–L | Nominal bolt diameter, distance from bolt centre to loaded end, plate width (mm) | Pre-test inputs. The diameter is not the hole diameter. |
| M–N | End distance / diameter and width / diameter (dimensionless) | Source formulas; derived from geometry for the model input |
| O–P | Failure load (kN) and failure mode (Modes 1–7) | Measured targets, not predictors |
| Q; R–U | Notes; mode label and corresponding GFS, GFM and UD failure descriptions | Notes/lookup only. The three layer descriptions are derived from the mode label, not independent measurements. A dash in GFS means no GFS layer. |

Source entries and legend occupy A1:U329. The original sheet extent reaches row 491 because later rows carry formatting; they contain no measurements. The text/number cell types are left as recorded. Specimen codes, row numbers, campaign, configuration IDs, replicate numbers, and fold labels are not predictors.

The 91 nominal configurations group tests by plate grade, exact stack code, ply count, nominal diameter, end distance and width. GFS thickness is **not** part of that key. There are 48 configurations with three tests each and 43 with four. The locked five grouped folds contain 68, 63, 67, 56 and 62 specimens. Every configuration belongs to exactly one fold. These are internal validation groups, not independent external tests. Mode counts in ascending mode order are 36, 6, 200, 51, 2, 3 and 18.

## Inspect or rebuild the analysis tables

From the unzipped release root in MATLAB:

```matlab
addpath(fullfile(pwd,'matlab','curation'))
[X,Y,Trace,audit,qa] = gfrp_build_frozen_from_raw();
disp(qa.status)   % FROZEN_V1_REPRODUCED after all comparisons pass
```

The function reconstructs the three tables in memory. It checks the source and reference file hashes (MATLAB JVM required), validates geometry and the four excluded pairs, and compares every reconstructed field with the frozen workbook. The locked group-to-fold assignments are looked up from that reference, not redrawn. Neither workbook is overwritten. For example, `OBS_0001` joins the three model tables to original source row 2, specimen `NS-16-1` (`CFG_001`, fold 1); excluded row 101 points to the same retained source row.

For provenance, the SHA-256 of the original private **file container** was `22bf94b97fbab9f6a0316bad6c4bb940bbfda0e0b20d940f9e6502070f40d2b2`; this is the source hash printed in the historical `README_QA` sheet. The deposited data-only workbook has SHA-256 `f627381d823a5e74d611d792da7b5c6df7a067f8958d106f8f9e5f1eda7c7a3b`. Its scientific worksheet cell data are identical. The actual frozen model-input XLSX file hashes to `0799355e51f553b57a137e856f8f1f674bc286ceeebf2ceac53e064b1b133936`.
