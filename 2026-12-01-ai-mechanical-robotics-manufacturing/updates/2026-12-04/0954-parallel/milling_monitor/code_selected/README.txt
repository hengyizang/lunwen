Measured milling-force and tool-wear data with reproducibility materials
实测铣削力、刀具磨损数据与复现材料

The package contains T01-T03 force and wear records, pilot P01, signal-condition
studies, derived public-benchmark tables, saved models, coded expert records,
cost inputs, decision results and numerical verification routines.

Extract 01_Data.zip and 02_Code_and_results.zip into the SAME directory and merge
the common ESWA_41633_reproducibility folder. Both are independent standard ZIPs.
Public raw datasets are obtained from PUBLIC_DATA_SOURCES.txt; their derived
features and analysis results are included here.

Python 3.13 commands from the extracted root:
  python -m pip install -r requirements.txt
  python reproduce.py verify
  python reproduce.py quick
  python reproduce.py models
  python reproduce.py history

The verify command checks the size and SHA-256 of every indexed file. The other
commands create an isolated working copy and write summary.json plus job logs.
Use --out with a new directory to choose the output location. Allow about 4 GB
per retained run. HDF5 waveform arrays are not copied for these replay modes.
Do not run Python with -O, which disables numerical assertions.

quick recomputes error metrics, audit-component decisions, fixed-152-cut baseline
comparisons, expert/cost results, R10-4 diagnostics, attribution and cross-machine
checks. models replays 315 component-study and 252 target-study saved checkpoints.
history checks all 3 coverage and 13 retention/resolution settings.
These commands replay saved analyses and model inference; they do not retrain
every model. Complete verification results are included under verification/.

FILE_DESCRIPTIONS.csv describes individual files. MANIFEST.csv provides their
sizes and hashes. DATA_DICTIONARY.txt explains fields, units and identifiers.
ANALYSIS_MAP.txt locates the study branches. PUBLIC_DATA_SOURCES.txt gives the
official public-data links and versions. Third-party notices are retained.
Wear photographs and participant signatures are not included in this package.
