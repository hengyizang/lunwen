# Supplementary code and data: do text-to-motion metrics predict humanoid executability?

This code sends text-to-motion samples to a simulated Unitree G1 humanoid and tests whether the usual
physical-plausibility metrics predict which motions the robot can execute. Each generated motion (22 HumanML3D joints,
120 frames at 20 fps) gets an SMPL fit for its joint rotations, is turned into retargeting keypoints and foot contacts,
is retargeted to the G1 with PyRoki (GMR on a subset), and is tracked in MuJoCo by two pretrained trackers, the
ProtoMotions G1 tracker and GMT. A motion fails when the simulated torso height departs from the reference's by more
than 0.25 m. The metrics (foot skating, penetration, foot height, airborne and floating fractions, longest flight,
extrapolated centre of mass outside the support area, jerk) are computed on the generated joints from the per-frame
physics labels of the prior work cited in the paper. The analysis scores each metric against the verdicts by AUROC
(pooled, within prompt and within bands of longest flight) and by its cross-validated gain over four intensity
descriptors, with 95% intervals that resample prompts, and writes the paper's figures, tables and in-text numbers.

The folder mirrors the project's layout, so every script runs unchanged: all paths below are relative to this folder,
and every command runs from it. The prompt set the paper calls the mixed set is called `phase2` in every file name,
column and motion ID (`p2_` in motion IDs); the jump-heavy set is `jump_heavy` (`jh_`).

## Contents

| Path | Content |
|---|---|
| `scripts/` | the code: batch pipeline, analyses, figure, number and table scripts, `reproduce.sh` (every analysis, number, table and figure in one command), `setup_envs.sh`, `from_csv.py` (headline numbers from the per-motion table), tests |
| `prior_work/` | the code of the cited prior work that this project runs: per-frame physics labels `tools/physics_labels.py`, AMASS converter `scripts/amass_label_check.py`, SMPL body renderer `scripts/body_images.py`, and its sampling scripts for MDM (`scripts/run_phase2_local.py`), MotionDiffuse (`scripts/run_motiondiffuse.py`) and the jump-heavy prompt list (`scripts/make_jump_prompts.py`); its pinned package list `requirements.txt`; `data/<prompt set>/<generator>_seed0/meta.json`, the prompts and seeds of its six generator runs; and `check_data/`, the generated joints of batch 0 of the two MDM-50 runs for the installation check |
| `video/video.mp4`, `video/video.srt` | the supplementary video (5 min 10 s, narrated) and its subtitles |
| `data/per_motion.csv` | one row per generated motion (7,920): prompt, both trackers' verdicts, falls, every metric and descriptor (below) |
| `data/real_per_clip.csv` | the same for the 194 real motion-capture clips of the control, scalars only |
| `paper/figures/*.json`, `results/final/*.json`, `results/artefacts/batch/*.json` | the result files behind `paper/numbers.tex`: figure data, ballistic check, outcomes, second retargeter, injected artefacts (dose response, pipeline survival, falls), robustness reanalyses, best-of-N fidelity, rates table |
| `results/final/summary.txt` | executed rates and tracker agreement per prompt set and generator (`summarize_batch.py`) |
| `paper/numbers.tex`, `paper/tables/` | the paper's in-text numbers and appendix tables, to compare against |
| `paper/figures_web/` | the D3 page of every figure the scripts draw, with its data (`data/`), images (`img/`), shared `common.js`, `style.css`, palette, d3 v7.9.0 (ISC licence) and Literata (SIL OFL, `fonts/OFL.txt`) |

## Quick check, no simulator needed

```
python3 scripts/make_numbers.py --out /tmp/numbers.tex && cmp /tmp/numbers.tex paper/numbers.tex
python3 scripts/from_csv.py                       # needs numpy; or prior_work/.venv/bin/python scripts/from_csv.py
prior_work/.venv/bin/python scripts/make_tables.py --out /tmp/tables && cmp /tmp/tables/tab_metrics.tex paper/tables/tab_metrics.tex
```

The first needs only Python 3 and rebuilds all 305 numbers of the paper's text from the shipped JSONs. The second
recomputes the headline results from `data/per_motion.csv` alone, with numpy and its own code rather than the analysis
scripts: the two trackers' agreement and Cohen's kappa, the longest flight's AUROC pooled and within prompt under each
tracker, the success rate per band of longest flight, and the pooled and within-band AUROC of foot skating,
penetration, foot height and XCoM outside support. It prints each value next to the shipped one
(`paper/figures/fig_data.json` to 1e-9, and the printed macros of `paper/numbers.tex`) and exits with status 1 on any
mismatch. The third needs the analysis environment (below) and rebuilds the appendix table of all metrics. The first
and third reproduce the shipped files byte for byte. The gains over intensity need scikit-learn (`premise_check.py`'s
cross-validation), and the shipped analysis scripts recompute the descriptors from the generated joints, so they need
the generator runs (Pipeline, step 1).

## The per-motion table

`data/per_motion.csv`, one row per generated motion of the final analysis (seed 0; four generators, two prompt sets).
The rates it gives equal `results/final/summary.txt` (checked when the supplement is built).

| Columns | Content |
|---|---|
| `motion` | `<set>_<generator>_s<seed>_<index>`, for example `p2_mdm50_s0_00017` (`p2` = phase2, the paper's mixed set; `jh` = jump-heavy; `mdm50`, `mdm1000`, `md` = MotionDiffuse, `mm` = MoMask) |
| `prompt_set`, `generator`, `seed`, `batch`, `index_in_batch`, `prompt_id`, `prompt` | the run (`phase2` = the mixed set, `jump_heavy`; `50steps` = MDM-50, `1000steps` = MDM-1000, `motiondiffuse`, `momask`), the motion's place in it (`batch_<batch>.npz`, row `index_in_batch`), and its prompt |
| `protomotions_*`, `gmt_*` | per tracker: `success` (1 = executed; from the tracker's live check), `fail_time` (s), `truncated` (stopped at the 12 s episode cap, counted as success), `torso_height_error_max` and `_mean` (m), `joint_error_mean_deg` over the 23 shared joints |
| `nostop_*` | GMT run to the end of every motion (`outcome_check.py`): `fall` (torso below 0.45 m while the reference's is above 0.55 m), `nonfoot_contact` (a body other than the feet on the ground for 0.1 s or more), `rule_015`, `rule_025`, `rule_040` (fails the torso-height rule at 0.15, 0.25, 0.40 m), `min_torso_height` (m) |
| `skate` ... `jerk` | the eight metrics of `metric_check.py` (definitions in its docstring) |
| `longest_flight`, `pelvis_rise`, `root_speed`, `joint_speed` | the four intensity descriptors (`premise_check.py`); `longest_flight` is also a metric |
| `trunk_lean_max` ... `landing_speed`, `pelvis_drop` | the remaining features of the full predictor (`premise_check.N_FEATS`; the five metrics among them are the columns above) and `pelvis_drop` = minus `pelvis_min` (`make_figures.py`) |
| `flight_band` | the band of longest flight used for the within-band AUROC (`main_analysis.BANDS`) |
| `gmr_protomotions_success`, `gmr_gmt_success` | verdicts after GMR retargeting, for the 424 motions of the GMR subset (batch 0 of the six MDM and MotionDiffuse runs, and batch 15 of phase2 MDM-50); empty elsewhere |
| `ballistic_consistent_0.5` | 1 when the motion is kept by the ballistic check at cutoff 0.5 (`ballistic_check.py`) |

`data/real_per_clip.csv` has the same identity, verdict, metric and descriptor columns for the real clips, plus
`humanml3d_clip`, `clip_start_frame` and `clip_source_frames` (the HumanML3D clip and the window taken from it). It holds
no joint data: the clips come from AMASS and are not redistributed.

## Environments

```
bash scripts/setup_envs.sh
```

The script needs uv, git and curl, and installs Python packages only (Python 3.12). It clones ProtoMotions, GMT,
PyRoki, MoMask and GMR at pinned commits into `third_party/`, then downloads the large files, each checked against a
SHA-256: the ProtoMotions files stored in Git LFS (over HTTPS, so Git LFS is not needed), the MoMask HumanML3D
checkpoints and the text-motion evaluator with GloVe. It then builds the analysis environment from
`prior_work/requirements.txt` and ends by importing each environment.

| Environment | Contents | Used for |
|---|---|---|
| `env_proto` | ProtoMotions with its MuJoCo (CPU) backend, torch 2.15.0 | batch driver, both trackers, per-motion export, summaries, Figures 1 and 2 |
| `env_pyroki` | PyRoki (JAX on CPU) | PyRoki retargeting (called by the driver) |
| `env_gmr` | GMR's IK stack (mink, qpsolvers, daqp, MuJoCo 3.17.0) | GMR retargeting (called by the driver) |
| `env_momask` | the prior work's package versions plus einops and CLIP | MoMask sampling |
| `prior_work/.venv` | the analysis environment: the prior work's pinned packages (MDM's SMPLify-3D fitter dependencies, smplx, scikit-learn, shapely) | SMPL fits, metrics, analyses, figures |

Outside Python: figures are printed to PDF by headless Google Chrome. The scripts were run on macOS; elsewhere:

- `scripts/web_render.py` looks for Chrome at its macOS location unless the environment variable `CHROME` names the
  browser binary, for example `CHROME=/usr/bin/google-chrome`.
- `setup_envs.sh` checks the downloads with `shasum -a 256`, which ships with Perl on most Linux systems; where it is
  missing, replace `shasum -a 256` with `sha256sum` (same output format). File sizes are read with `wc -c`.
- The sampling scripts (MDM, MotionDiffuse, MoMask) use Apple's GPU (MPS) when present and the CPU otherwise.

The paper's LaTeX sources are not part of the supplement; `reproduce.sh` writes the numbers and tables and skips the
LaTeX build when `paper/main.tex` is absent.

## The prior work's code and data

The per-frame physics labels, the AMASS converter, the body renderer and the MDM and MotionDiffuse sampling come from
the code of the cited prior work; the files this project runs are in `prior_work/`, laid out as in the prior work's
project. The scripts look for the prior work in the folder named by the environment variable `PRIOR_WORK` (default
`prior_work/` here), which also holds its generator runs and the external files below.

| Path under `prior_work/` | Provides | Read by |
|---|---|---|
| `tools/physics_labels.py` | the per-frame physics labels (every run's `labels.npz`) | `gen_momask.py`, `make_real_mocap_run.py`, `make_artefact_run.py`, `artefact_survival.py`, `make_extra_figures.py`, `run_motiondiffuse.py` |
| `scripts/amass_label_check.py` | AMASS to HumanML3D joints, HumanML3D's own processing | `make_real_mocap_run.py` |
| `scripts/body_images.py` | the SMPL body renderer (figures only) | `teaser_human.py`, `make_extra_figures.py`, `make_atlas.py` |
| `scripts/run_phase2_local.py`, `scripts/run_motiondiffuse.py`, `scripts/make_jump_prompts.py` | sampling, recording and labelling of the MDM and MotionDiffuse runs, and the jump-heavy prompt list | Pipeline, step 1 |
| `data/<prompt set>/<generator>_seed0/` | the MDM and MotionDiffuse runs (generation, below); only their `meta.json` ships | `run_batch.py`, `metric_check.py`, `premise_check.py`, `gen_momask.py` (prompt list) |
| `check_data/{phase2,jump_heavy}/50steps_seed0/` | `batch_000.npz` (the 64 generated motions of batch 0 as joints, 120 x 22 x 3 float32; no other arrays) and the run's `meta.json` | `run_check.sh` |
| `.venv/` | the analysis environment (`setup_envs.sh`) | every `$PYA` command |

`body_images.py` reads SMPL's triangles from the neutral SMPL model (the prior work's own copy reads them from a cached
fit, which is not included).

## External data and models (not included)

None of these are redistributed here. Obtain each under its own licence.

**Fetched from the original sources by `setup_envs.sh` (CLIP at first use):**

| Item | Expected at | Terms |
|---|---|---|
| ProtoMotions G1 tracker | `third_party/ProtoMotions/data/pretrained_models/motion_tracker/g1-bones-deploy/inference_last.ckpt` | NVIDIA Open Model License |
| G1 model and meshes | `third_party/ProtoMotions/protomotions/data/assets/mjcf/g1_holo_compat.xml`, `third_party/ProtoMotions/protomotions/data/assets/mesh/G1/` | BSD-3-Clause |
| GMT policy | `third_party/gmt/assets/pretrained_checkpoints/pretrained.pt` (part of GMT's repository) | research use only |
| MoMask HumanML3D checkpoints | `third_party/momask-codes/checkpoints/t2m/` | MIT |
| CLIP text encoder | downloaded by the `clip` package when MoMask or MDM first loads it | CLIP's terms |
| Text-motion evaluator and GloVe | `third_party/t2m_evaluators/` (used only by `bestofn_fidelity.py`) | their own terms |

**Obtained by the reader (registration and licence acceptance where required), all under `prior_work/`:**

| Item | Expected at | Read by |
|---|---|---|
| SMPL, neutral body (`SMPL_NEUTRAL.pkl`) | `vendor/mdm/body_models/smpl/` | `fit_smpl_rotations.py` (MDM's fitter), the body renderer |
| MDM code with its fitter files (`gmm_08.pkl`, `neutral_smpl_mean_params.h5`) | `vendor/mdm/`, `vendor/mdm/visualize/joints2smpl/smpl_models/` | `fit_smpl_rotations.py`, the AMASS converter, `bestofn_fidelity.py` |
| Extended SMPL+H (`model.npz` per gender) | `vendor/smplh/{male,female,neutral}/model.npz` | the AMASS converter |
| AMASS BMLmovi (`*_poses.npz`) | `vendor/amass/BMLmovi/BMLmovi/Subject_*/` | the AMASS converter |
| HumanML3D index, captions, Mean/Std | `vendor/HumanML3D/index.csv`, `vendor/HumanML3D/HumanML3D/texts/`, `vendor/HumanML3D/HumanML3D/{Mean,Std}.npy` | `make_real_mocap_run.py`, `bestofn_fidelity.py` |
| One processed HumanML3D clip (its skeleton) | `tests/012314.npy` | the AMASS converter |
| MDM HumanML3D checkpoints, 50-step and original 1000-step | `vendor/checkpoints/ckpt_50steps/`, `vendor/checkpoints/ckpt_1000steps/` | generation, `bestofn_fidelity.py` |
| MotionDiffuse code and HumanML3D checkpoint | `vendor/motiondiffuse/text2motion/checkpoints/t2m/t2m_motiondiffuse/` | generation |

`run_phase2_local.py` clones MDM's code and HumanML3D's repository and downloads the two MDM checkpoints into these
paths on its first run; SMPL, SMPL+H, AMASS and MDM's fitter files need registration and licence acceptance.

## Pipeline

```
PYA=prior_work/.venv/bin/python        # the analysis environment, as in the scripts' usage lines
```

### 0. Installation check

```
bash scripts/run_check.sh                 # optional arguments: [data dir] [output dir], absolute paths
```

Four MDM motions through every stage and both trackers, read from the shipped `prior_work/check_data/` (any folder
with the same layout works, for example `prior_work/data` after step 1). Expected: two walks and a jump executed and
the long jump failed, under both trackers. The SMPL fits need SMPL and MDM's fitter files (External data, below) and are
cached in `results/smpl_fits/`; `ROTATIONS=heading bash scripts/run_check.sh` skips them (heading frames instead of
fitted rotations).

### 1. Generation

Two prompt sets, `phase2` (250 prompts) and `jump_heavy` (245 prompts); four samples per prompt, 120 frames at 20 fps,
seed 0. A run folder holds `batch_NNN.npz` (joints, up to 64 motions per file), `meta.json` (prompts, seeds) and
`labels.npz` (per-frame physics labels).

- **MDM (50 and 1000 steps) and MotionDiffuse:** sampled, recorded and labelled by the prior work's sampling scripts
  in `prior_work/scripts/`, which write `prior_work/data/{phase2,jump_heavy}/{50steps,1000steps,motiondiffuse}_seed0/`.
  `run_phase2_local.py` clones MDM (at a pinned commit) and HumanML3D into `prior_work/vendor/` on its first run and
  downloads the MDM checkpoint with gdown (if Google Drive refuses, download it in a browser and pass
  `LOCAL_ZIP=<zip>`); `make_jump_prompts.py` reads HumanML3D's test captions from there; `run_motiondiffuse.py` needs
  MotionDiffuse's code and checkpoint (External data, below). From `prior_work/`, with the analysis environment:

  ```
  cd prior_work
  .venv/bin/python scripts/run_phase2_local.py --seeds 0 --generate-only
  .venv/bin/python scripts/run_phase2_local.py --checkpoint 1000steps --seeds 0 --generate-only
  .venv/bin/python scripts/make_jump_prompts.py           # writes prompts/jump_heavy.txt
  .venv/bin/python scripts/run_phase2_local.py --prompts-file prompts/jump_heavy.txt --tag jump_heavy --seeds 0 --generate-only
  .venv/bin/python scripts/run_phase2_local.py --prompts-file prompts/jump_heavy.txt --tag jump_heavy --checkpoint 1000steps \
      --seeds 0 --generate-only
  .venv/bin/python scripts/run_motiondiffuse.py --tag phase2 --seeds 0
  .venv/bin/python scripts/run_motiondiffuse.py --tag jump_heavy --seeds 0
  cd ..
  ```

  `--generate-only` stops each run before the prior work's own analysis. The shipped `meta.json` files give the
  prompts and seeds to check against (the runs rewrite them). The generated joints themselves are not included, apart
  from the two check batches: 7,920 motions are about 250 MB as float32, and each run folder also holds the recorded
  network activations of the prior work's analysis (about 1.8 GB per run).
- **MoMask:** same prompts (read from the prior work's `50steps_seed0/meta.json`), written to `results/momask/data/`:

  ```
  env_momask/bin/python scripts/gen_momask.py phase2 results/momask/data --seed 0
  env_momask/bin/python scripts/gen_momask.py jump_heavy results/momask/data --seed 0
  ```

### 2. Robot runs (batch driver)

```
env_proto/bin/python scripts/run_batch.py <out_dir> <run> [<run> ...] [--jobs K] [--fit-workers W] [--batches 0,3]
    [--retargeter gmr --reuse <finished out_dir>]
```

A `<run>` is a run folder such as `phase2/50steps_seed0`, looked up in `$PRIOR_WORK/data/`, `results/real_mocap/data/`,
`results/momask/data/` and `results/artefacts/data/`. One shard is one batch file. Each shard runs, in
`<out_dir>/shards/<shard>/`: SMPL fit, keypoints, contacts, retargeting, conversion, packaging, the ProtoMotions
tracker, its per-motion export and GMT. A finished shard gets `DONE`; rerunning the same command resumes, and an
unfinished shard is redone from scratch. A shard is marked `FAILED` if a stage exits non-zero, a tracker CSV has the
wrong number of rows, or the exported verdicts disagree with the success rate of ProtoMotions' own evaluator.

The paper's runs, in order:

```
# a. Generated motion, seed 0, three generators x two prompt sets (96 shards, 5,940 motions)
env_proto/bin/python scripts/run_batch.py results/batch \
    phase2/50steps_seed0 phase2/1000steps_seed0 phase2/motiondiffuse_seed0 \
    jump_heavy/50steps_seed0 jump_heavy/1000steps_seed0 jump_heavy/motiondiffuse_seed0 --jobs 3 --fit-workers 4
env_proto/bin/python scripts/run_batch.py results/batch --collect

# b. Real-motion control: 194 BMLmovi clips with HumanML3D's processing (needs AMASS; stays local)
$PYA scripts/make_real_mocap_run.py                  # writes results/real_mocap/data/bmlmovi/humanml3d_seed0/
mkdir -p results/real_mocap/batch
env_proto/bin/python scripts/run_batch.py results/real_mocap/batch bmlmovi/humanml3d_seed0
env_proto/bin/python scripts/run_batch.py results/real_mocap/batch --collect
$PYA scripts/metric_check.py results/real_mocap/batch

# c. The seed-0 folder without MoMask, from which the injected artefacts are drawn
SLOW=0 bash scripts/reproduce.sh --out results/final_s0 --no-momask

# d. MoMask (32 shards), the GMR subset (7 shards) and the injected artefacts (16 shards), one after another
bash scripts/run_after_seed0.sh > results/queue_after_seed0.log 2>&1

# e. GMT run to the end of every motion (reference-free outcomes); optionally waits for a process to exit first
mkdir -p results/gmt_nostop
bash scripts/run_gmt_nostop.sh [<pid to wait for>] > results/gmt_nostop/log.txt 2>&1
```

`run_after_seed0.sh` runs these three, each resumable:

```
env_proto/bin/python scripts/run_batch.py results/batch phase2/momask_seed0 jump_heavy/momask_seed0 --jobs 3 --fit-workers 4
env_proto/bin/python scripts/run_batch.py results/batch_gmr \
    phase2/50steps_seed0 phase2/1000steps_seed0 phase2/motiondiffuse_seed0 \
    jump_heavy/50steps_seed0 jump_heavy/1000steps_seed0 jump_heavy/motiondiffuse_seed0 \
    --batches 0 --retargeter gmr --reuse results/batch
env_proto/bin/python scripts/run_batch.py results/batch_gmr phase2/50steps_seed0 --batches 15 --retargeter gmr \
    --reuse results/batch
$PYA scripts/make_artefact_run.py results/final_s0     # 100 motions both trackers execute; self-checks the doses
env_proto/bin/python scripts/run_batch.py results/artefacts/batch artefacts/inject_seed0 --jobs 3 --fit-workers 4
```

The GMR runs reuse the SMPL fits and contacts of `results/batch`. Its log is what `reproduce.sh` reads to tell whether
those runs finished. `scripts/finish_shard.sh <shard>` reruns only the tracker stages of a shard in `results/batch`
whose fit and retargeting finished.

### 3. Collecting

```
env_proto/bin/python scripts/run_batch.py <out_dir> --collect      # joins the finished shards
env_proto/bin/python scripts/summarize_batch.py <out_dir>          # executed rates, tracker agreement (kappa)
```

### 4. Metrics

```
$PYA scripts/metric_check.py <out_dir>                              # writes <out_dir>/metrics_per_motion.csv
```

### 5. Analysis

Entry point, after the robot runs:

```
bash scripts/reproduce.sh [--out results/final] [--no-momask]
```

It links every seed-0 shard of `results/batch` (all must be finished) into the output folder and collects it, runs
every analysis below, then the figure scripts, `make_numbers.py`, `make_tables.py` and `make_rates_table.py`. Each
output is saved next to the data in the output folder. Each run counts as finished from its own log
(`results/queue_after_seed0.log`, `results/gmt_nostop/log.txt`); the GMR, artefact and no-stop checks are skipped (and
listed at the end) until then. `--no-momask` leaves MoMask out. `SLOW=0` skips the two slow reanalyses
(`robustness_checks.py`, about 1.5 h; `bestofn_fidelity.py`, about 1 h), whose JSONs persist.

The same analyses one by one (`<out>` is a collected folder with `metrics_per_motion.csv`; collect `results/batch_gmr`
and `results/artefacts/batch` first, step 3):

```
$PYA scripts/premise_check.py <out>                                  # is failure predictable beyond intensity?
$PYA scripts/main_analysis.py <out> --real results/real_mocap/batch  # flight bands, real vs generated, generator order
$PYA scripts/bestofn.py <out>                                        # best-of-N selection
$PYA scripts/flight_check.py <out> --real results/real_mocap/batch    # ballistic rise, jump vs non-jump prompts
$PYA scripts/ballistic_check.py <out> --cut 0.5                      # also --cut 1.0; writes paper/figures/ballistic_<cut>.json
env_proto/bin/python scripts/compare_retargeters.py <out> results/batch_gmr     # GMR against PyRoki
$PYA scripts/metric_check.py results/artefacts/batch
$PYA scripts/artefact_dose.py results/artefacts/batch --generated <out>/metrics_per_motion.csv   # dose_response.json
$PYA scripts/artefact_survival.py results/artefacts/batch --final <out>   # pipeline_survival.json
$PYA scripts/outcome_check.py <out>                                  # falls, and the rule at 0.15 / 0.25 / 0.40 m
$PYA scripts/artefact_falls.py results/artefacts/batch               # falls_dose.json
$PYA scripts/robustness_checks.py <out>                              # robustness.json
$PYA scripts/bestofn_fidelity.py <out>                               # bestofn_fidelity.json (regenerates MDM features)
$PYA scripts/test_artefact_dose.py                                   # synthetic check of artefact_dose.py
$PYA scripts/bestofn.py <out> --falls                                # best-of-N on GMT's falls: macros_bonfall.json
$PYA scripts/robot_side_checks.py <out>                              # torso rise per band, fall onset: macros_robot.json
$PYA scripts/stats_checks.py <out>                                   # AUROC per flight band, tables/tab_bands.tex: macros_stats.json
$PYA scripts/lift_contacts.py results/artefacts_clean_contacts/batch # the lift with clean contact labels: macros_lift.json
$PYA scripts/fidelity_macros.py <out>                                # prompt fidelity of the best-of-N picks: macros_fidelity_jh.json
$PYA scripts/whole_body.py                                           # whole-body tracking under GMT: macros_wholebody.json
$PYA scripts/mesh_metrics.py                                         # penetration and floating on the SMPL mesh: macros_mesh.json
$PYA scripts/pose_validity.py                                        # SMPL fit error and foot direction against balance: macros_pose.json
$PYA scripts/revision_checks.py                                      # descriptors alone, reference rise, fall onset: macros_rev.json
env_proto/bin/python scripts/pm_retest.py <shard> [<shard> ...]      # ProtoMotions test-retest: macros_retest.json
```

The `macros_*.json` files are written to `paper/figures/`, where `make_numbers.py` merges them into `paper/numbers.tex`.
`whole_body.py` reads GMT's run to the end with the full pose saved (its docstring gives the command) and
`lift_contacts.py` a rerun of the lifted copies with their clean sources' contact labels (`make_artefact_run.py`).

### 6. Figures and tables

```
$PYA scripts/make_figures.py <out> --real results/real_mocap/batch   # fig_flight, fig_metrics, fig_trackers, fig_taming
$PYA scripts/make_analysis_figures.py <out>                          # fig_confound, fig_c4
$PYA scripts/make_atlas.py --only atlas                              # fig_atlas's data and images
$PYA scripts/make_rise.py                                            # fig_rise's data
$PYA scripts/make_fig_artefacts.py results/artefacts/batch/dose_response.json   # fig_artefacts
$PYA scripts/make_extra_figures.py --only gallery,verdict,ballistic,backfeet  # fig_gallery, fig_verdict, fig_ballistic, fig_backfeet
$PYA scripts/make_rates_table.py <out>                               # paper/tables/tab_rates.tex, rates_table.json
python3 scripts/make_numbers.py                                     # paper/numbers.tex
$PYA scripts/make_tables.py                                          # paper/tables/tab_metrics.tex
```

`make_extra_figures.py`, `make_atlas.py` and `make_rise.py` read the fixed folders `results/final` (seed 0 with
MoMask), `results/real_mocap/batch` and `results/gmt_nostop`. `reproduce.sh` runs `make_atlas.py` and `make_rise.py`
and prints `fig_rise` and `fig_atlas` after them; run `make_extra_figures.py` and the frame renderers below by hand.

Figures S1 and 2 (`fig_teaser`, `fig_pipeline`) use frames of two motions, rendered first:

```
env_proto/bin/python scripts/teaser_robot.py results/batch/shards/p2_mdm1000_s0_b000 p2_mdm1000_s0_00000 results/figures/teaser_proto 0.5 1.5 2.5 3.5 4.5
env_proto/bin/python scripts/teaser_robot.py results/batch/shards/jh_mdm1000_s0_b008 jh_mdm1000_s0_00573 results/figures/teaser_proto 0.8 1.6 2.0 2.2 2.35
$PYA scripts/teaser_human.py results/final p2_mdm1000_s0_00000 results/figures/teaser_proto 0.5 1.5 2.5 3.5 4.5
$PYA scripts/teaser_human.py results/final jh_mdm1000_s0_00573 results/figures/teaser_proto 0.8 1.6 2.0 2.2 2.35
env_proto/bin/python scripts/make_pipeline_figure.py                # copies the frames into paper/figures_web/img/
```

`teaser_robot.py` renders the retargeted reference, the simulated robot and its fading ghost from the shard's kept
motion libraries; `teaser_human.py` renders the generated human with the prior work's body renderer.
`make_pipeline_figure.py` turns MuJoCo's black sky transparent, writes both pages' data and prints them (its defaults,
`--motion jh_mdm1000_s0_00573 --time 2.35`, give Figure 2).

## Paper figures and tables

Each figure is a D3 page, `paper/figures_web/<name>.html` with its data in `paper/figures_web/data/<name>.js`
(`fig_atlas` reads `data/atlas.js`), printed by `web_render.py` to `paper/figures/<name>.pdf`. Run the scripts in the
order of Pipeline, step 6; `$PYA` is the analysis environment.

Numbers follow the paper (Figures 1 to 6) and its supplementary document (S1 onwards).

| Paper | Shows | Output | Made by |
|---|---|---|---|
| Figure 1 | what the metrics flag against what fails | `paper/figures/fig_gallery.pdf` | `make_extra_figures.py --only gallery` |
| Figure 2 | the pipeline, from prompt to verdict | `paper/figures/fig_pipeline.pdf` | frames: `teaser_robot.py`, `teaser_human.py`; page data and PDF: `make_pipeline_figure.py` |
| Figure 3 | success rate against longest flight | `paper/figures/fig_flight.pdf` | `make_figures.py` |
| Figure 4 | each metric's AUROC and gain over intensity | `paper/figures/fig_metrics.pdf` | `make_figures.py` |
| Figure 5 | feet pointing backwards: mirrored skeletons | `paper/figures/fig_backfeet.pdf` | `make_extra_figures.py --only backfeet` |
| Figure 6 | generator rankings and best-of-N selection | `paper/figures/fig_c4.pdf` | `make_analysis_figures.py` |
| Figure S1 | a plausible leap the robot cannot follow | `paper/figures/fig_teaser.pdf` | frames: `teaser_robot.py`, `teaser_human.py`; page data and PDF: `make_pipeline_figure.py` |
| Figure S2 | tracker agreement | `paper/figures/fig_trackers.pdf` | `make_figures.py` |
| Figure S3 | longest flight against pelvis rise | `paper/figures/fig_rise.pdf` | data: `make_rise.py`; PDF: `reproduce.sh` (its `web_render` call) |
| Figure S4 | foot height before and after matching flight | `paper/figures/fig_confound.pdf` | `make_analysis_figures.py` |
| Figure S5 | centre-of-mass arcs of real and generated flights | `paper/figures/fig_ballistic.pdf` | `make_extra_figures.py --only ballistic` (its data file is not shipped: it holds a real AMASS clip's trace) |
| Figure S6 | injected artefacts: success rate against dose | `paper/figures/fig_artefacts.pdf` | `make_fig_artefacts.py` |
| Figure S7 | how the verdict works | `paper/figures/fig_verdict.pdf` | `make_extra_figures.py --only verdict` |
| Figure S8 | atlas of jumps at the top of their flight | `paper/figures/fig_atlas.pdf` | data and images: `make_atlas.py --only atlas`; PDF: `reproduce.sh` |
| Table S1 | definitions of the per-motion metrics | the supplement's text | written by hand; the code is `metric_check.py` and `prior_work/tools/physics_labels.py` |
| Table S2 | the two tracking controllers as we run them | the supplement's text | written by hand from the trackers' sources |
| Table S3 | torso rise of the robot and its reference per flight band | the supplement's text | numbers: `robot_side_checks.py` |
| Table S4 | the verdict at other thresholds, and falls | the supplement's text | numbers: `robot_side_checks.py`, `make_numbers.py` |
| Table S5 | whole-body tracking under GMT | the supplement's text | numbers: `whole_body.py` |
| Table S6 | AUROC within each flight band | `paper/tables/tab_bands.tex` | `stats_checks.py` |
| Table S7 | success rate per generator, prompt set and tracker | `paper/tables/tab_rates.tex`, `results/final/rates_table.json` | `make_rates_table.py` |
| Table S8 | AUROC and gain per metric and tracker | `paper/tables/tab_metrics.tex` | `make_tables.py`, from `paper/figures/fig_data.json` |
| Table S9 | pose validity against balance | the supplement's text | numbers: `pose_validity.py`, `make_numbers.py` |

Every number in the text is a macro of `paper/numbers.tex`, written by `make_numbers.py` from the result JSONs.
`make_figures.py` also draws `fig_taming`, a page the paper does not use. The `F3` to `F7` and `C2` to `C4` keys inside
`fig_data.json` and the ballistic JSONs are internal section names, not the paper's figure numbers.

## Supplementary video

`video/video.mp4` (5 min 10 s, H.264, narrated; subtitles in `video/video.srt`) shows a generated leap that looks
plausible and fails on the robot, the pipeline, and the main results.

## Output files

| File | Content |
|---|---|
| `<out>/manifest.csv` | one row per motion: prompt set, generator, seed, batch, index, prompt id, prompt text |
| `<out>/protomotions_per_motion.csv`, `<out>/gmt_per_motion.csv` | one row per motion and tracker: reference and simulated seconds, `success`, `fail_time`, `truncated`, maximum and mean torso height error (m), mean joint-angle error over the 23 shared joints (degrees) |
| `<out>/metrics_per_motion.csv` | per motion: both verdicts (`fail_protomotions`, `fail_gmt`) and the eight metrics |
| `<out>/*.txt` | each analysis script's printed results, as `reproduce.sh` saves them |
| `<out>/shards/<shard>/smpl/` | SMPL fits: per-frame global joint rotations, `pose`, `betas`, fit error against the joints |
| `<out>/shards/<shard>/keypoints/`, `retargeted/`, `proto/` | retargeting keypoints and foot contacts, G1 root pose and joint angles, ProtoMotions motion files |
| `<out>/shards/<shard>/keep/` | the G1 reference motion library (`motions_g1.pt`), the simulated robot (`results/predicted_motion_lib_epoch_0.pt`) and the tracker config, for re-scoring |
| `<out>/shards/<shard>/` | per-shard verdict CSVs, `log.txt` (every stage's command and output), `timings.json`, `DONE` or `FAILED` |
| `results/artefacts/data/artefacts/inject_seed0/meta.json` | each artefact motion's variant, dose and source motion |
| `results/artefacts/batch/dose_response.json` | targeted metric and executed rate per artefact and dose, paired change from clean |
| `results/gmt_nostop/<shard>/traj/<motion>.npz` | per control step: torso, pelvis and reference torso height, non-foot ground contact |
| `results/gmt_nostop/outcomes.csv` | per motion: GMT verdict, fall, non-foot contact, the rule at 0.15 / 0.25 / 0.40 m, lowest torso height |
| `paper/figures/fig_data.json` | every number behind the main figures, cached by `make_figures.py` |
| `paper/figures/ballistic_<cut>.json` | the ballistic-flights robustness check |
| `paper/figures/<figure>.pdf`, `<figure>_preview.png` | figures; their data are also written to `paper/figures_web/data/<figure>.js` |
| `paper/numbers.tex`, `paper/tables/tab_metrics.tex`, `paper/tables/tab_rates.tex` | in-text numbers and the appendix tables |

Of these, the supplement includes the per-motion columns (in `data/per_motion.csv`), the result JSONs, the figure data
and the numbers and tables. Nothing of `results/real_mocap/data/` (joints and labels derived from AMASS) is included;
`data/real_per_clip.csv` has its per-clip verdicts, metrics and descriptors. For the same reason the data file of
`fig_ballistic` (the centre-of-mass trace of one real clip) is left out; `make_extra_figures.py --only ballistic`
writes it. The shard folders (fits, trajectories, motion libraries) are not included.

## Hardware and runtimes

The pipeline ran on one laptop with Apple silicon (24 GB, no NVIDIA GPU): fits, retargeting and both trackers on the
CPU, MoMask sampling on the Apple GPU (MPS).

| Step | Time |
|---|---|
| SMPL fit | 5.6 s per motion with 10 workers |
| PyRoki retargeting | at most about 22 s per motion in one process |
| ProtoMotions tracker | about 2 s per motion (58 motions in 121 s, start-up included) |
| GMT | about 0.5 s per 6 s motion |
| Whole pipeline, 3 shards at a time | about 28 s per motion (first round of the batch) |
| MoMask sampling | 1.7 to 3.3 s per batch of 64 |
| MoMask robot run, 32 shards | about 16 CPU-hours |
| Real-motion control | about 1.5 to 2 hours on an idle machine |
| GMR subset, 424 motions | about 3 hours (estimate) |
| Injected artefacts, 16 shards | about 7 CPU-hours |
| `robustness_checks.py`, `bestofn_fidelity.py` | about 1.5 h and 1 h |

## Regenerating the paper's figures and numbers

Run in this order, on the final analysis folder:

```
$PYA scripts/make_figures.py <out> --real results/real_mocap/batch
python3 scripts/make_numbers.py
$PYA scripts/make_tables.py
```

`make_figures.py` computes every number from the per-motion CSVs (and, for the intensity descriptors and posture
features, the generated joints and labels), with the same code as the analysis scripts, and caches them in
`paper/figures/fig_data.json`. `make_numbers.py` turns that cache and the other result JSONs into the macros of
`paper/numbers.tex`; the paper prints them with `\nb{key}`. `make_tables.py` writes the appendix table from the same
cache, so prose, figures and table cannot disagree.

From the shipped `paper/figures/fig_data.json` alone, without any external data, `--replot` redraws the figures of
`make_figures.py` (the folder argument is then not read; Chrome needed):

```
$PYA scripts/make_figures.py results/final --replot
```


## Licence

The code in this supplement (`scripts/`, `prior_work/`, `tools/` and the figure pages in `paper/figures_web/`, apart
from the third-party libraries and fonts named above) is released under the MIT licence (`LICENSE`). The tables in
`data/` are derived from motions generated by models trained on HumanML3D (built on AMASS) and from BMLmovi clips in
AMASS; they are provided for research and follow those datasets' licences.
