PROCESS-TEMPERATURE FORECASTING ON AI4I 2020
============================================

Code for comparing deep sequence models (LSTM, GRU, CNN-LSTM, CNN-LSTM with
attention) against naive and tabular baselines for forecasting process
temperature in the AI4I 2020 Predictive Maintenance dataset, under a random
and a chronological (purged) train/validation/test split.


1. FOLDER LAYOUT
----------------

Keep this structure. All scripts find their files relative to the project
folder, so the project can be placed anywhere on your computer.

  project\
    README.txt
    code\
      nn.py            NumPy implementations of the models (exact backprop)
      experiments.py   data windows, splits, training and evaluation
      screen.py        hyper-parameter screen on the validation set
      analyze.py       results tables, Diebold-Mariano tests, figures 2-9
      fig_arch.py      architecture diagram (figure 1)
      robust.py        re-run of CNN models at the tuned learning rate
      robsum.py        summary of the robustness re-run
      revision.py      experiments added in the first revision round (see 7.)
      analyze_rev.py   revised analysis: HAC Diebold-Mariano tests, block-bootstrap
                       confidence intervals, all tables and figures of the revision
      make_tables.py   writes the LaTeX table bodies from out/rev_summary.json
      style.py         common figure style (Palatino-type font, panel labels)
    data\
      predictive_maintenance.csv   AI4I 2020 dataset (included)
    results\
      summary.txt      results of the original submission (tables, DM tests)
      rev_summary.txt  all results of the revised manuscript (JSON)
      screen.txt       hyper-parameter screen used to choose settings
    out\               created automatically when you re-run the code
    figs\              created automatically: figures (.png)


2. REQUIREMENTS
---------------

Python 3.9 or newer, with these packages:

  pip install numpy pandas scipy scikit-learn matplotlib

No GPU or deep-learning framework is needed; the networks are written in
NumPy.


3. DATA
-------

The dataset is included as:

  data\predictive_maintenance.csv

It is the AI4I 2020 Predictive Maintenance dataset (10,000 records) from the
UCI Machine Learning Repository, dataset 601:

  https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset

The only change from the original file ai4i2020.csv is that the units were
removed from the column names (for example "Air temperature [K]" became
"Air temperature"). All values are unchanged.

The dataset is published under the Creative Commons Attribution 4.0 (CC BY
4.0) licence. If you use it, cite:

  S. Matzka, "Explainable Artificial Intelligence for Predictive Maintenance
  Applications", Third International Conference on Artificial Intelligence
  for Industries (AI4I 2020), 2020.


4. RUNNING
----------

Open a command prompt in the project folder and run the steps in this order.
Times are approximate, for a typical laptop CPU and the full 10,000-row
dataset.

  Step 1 - Hyper-parameter screen (optional)
    Command: python code\screen.py
    Output:  out\screen.json
    Time:    15-30 min

  Step 2 - Main experiments
    Command: python code\experiments.py data\predictive_maintenance.csv out
    Output:  out\main.pkl
    Time:    1-2 hours

  Step 3 - Sensitivity study (window length and forecast horizon)
    Command: python code\experiments.py data\predictive_maintenance.csv out sens
    Output:  out\sens.pkl
    Time:    30-60 min

  Step 4 - Tables, statistical tests and figures 2-9
    Command: python code\analyze.py
    Output:  out\summary.json, out\tab_refit.pkl, figs\fig2 ... fig9
    Time:    2-5 min

  Step 5 - Architecture diagram (figure 1)
    Command: python code\fig_arch.py
    Output:  figs\fig1_arch.png
    Time:    a few seconds

  Step 6 - Robustness re-run of the CNN models (learning rate 5e-3)
    Command: python code\robust.py
    Output:  out\robust.pkl
    Time:    10-20 min

  Step 7 - Robustness summary
    Command: python code\robsum.py
    Output:  printed on screen
    Time:    a few seconds

Steps 2 and 3 use 5 random seeds (3 for the sensitivity study). Add --quick
at the end of either command for a single-seed test run that finishes in a
few minutes.

Step 4 needs the outputs of steps 2 and 3. Step 7 needs steps 2, 4 and 6.

On macOS or Linux, use python3 instead of python and / instead of \ in the
paths.


5. SETTINGS
-----------

  Setting E (exo):  inputs are air temperature, rotational speed, torque,
                    tool wear and machine type.
  Setting A (ar):   the same inputs plus the lagged process temperature.

  Split "random":   shuffled windows (the original protocol, which leaks
                    information between the sets).
  Split "chrono":   time-ordered blocks of 70% / 15% / 15% with a purge gap,
                    so no record appears in two sets.

  Default window length T = 10 records, forecast horizon h = 1 record.


6. NOTES
--------

  - The results folder holds the results reported in the paper, saved as
    .txt so they open in Notepad (the contents are in JSON format). Re-running
    the code writes fresh results to the out folder as .json files and does
    not overwrite them.

  - summary.txt stores NaN for the reference model's own test
    statistic. Python reads this fine; strict JSON parsers may not.
  - In the Diebold-Mariano results, a positive statistic means the listed
    model has larger squared errors than the reference model.
  - MAPE values are already in percent.


7. REVISION (ROUND 1) - ADDITIONAL EXPERIMENTS
----------------------------------------------

All steps below use 5 seeds and write to the out folder. Run after step 2.

  Step R1 - Data-matched refit (deep models on training + validation data)
    Command: python code/revision.py fair          Output: out/rev_fair.pkl
  Step R2 - 2x2x2 ablation (Conv1D x LSTM/GRU x last-state/attention)
    Command: python code/revision.py ablation      Output: out/rev_ablation.pkl
  Step R3 - Rolling-origin cross-validation (4 expanding-window folds)
    Command: python code/revision.py cv            Output: out/rev_cv.pkl
  Step R4 - Purge-gap sweep (G = 0, 9, 100, 500, 1000 windows)
    Command: python code/revision.py gap           Output: out/rev_gap.pkl
  Step R5 - Local and global (Sobol) sensitivity analysis
    Command: python code/revision.py sens          Output: out/rev_sens.pkl
  Step R6 - Memory, single-sample latency and batch throughput
    Command: python code/revision.py cost          Output: out/rev_cost.pkl
    (run alone on an idle machine; timings are hardware dependent)
  Step R7 - Revised analysis, tables and all figures
    Command: python code/analyze_rev.py            Output: out/rev_summary.json, figs/
             python code/make_tables.py             (LaTeX table bodies)

  Approximate run times on two CPU cores: R1 10 min, R2 15 min, R3 25 min,
  R4 40 min, R5 10 min, R6 10 min, R7 3 min.

  Statistical tests in the revision: Diebold-Mariano with a Newey-West (Bartlett)
  HAC variance, bandwidth by the Andrews (1991) AR(1) plug-in rule, t(N-1)
  reference; batch-means check on 10 blocks; moving-block bootstrap CIs (block
  100, 2000 resamples). The original lag-0 statistic is kept as dm_iid for
  comparison.

  nn.py now accepts the model names lstm, gru, cnn_lstm, cnn_lstm_att, lstm_att,
  gru_att, cnn_gru and cnn_gru_att; the four original models are unchanged.
