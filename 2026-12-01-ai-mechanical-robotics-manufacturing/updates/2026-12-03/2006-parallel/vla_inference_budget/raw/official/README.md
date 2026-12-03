# Cut the Inference, Not the Weights — measurement & analysis archive

**v1.1.0** · Companion archive for the MDPI *Robotics* manuscript.

## What is here

| Path | Contents |
|---|---|
| `code/` | measurement and probe code, latency tooling, the exact run drivers, and the two-platform benchmark harness (`code/benchmark/thor/`) |
| `results/outputs/` | every closed-loop cell behind the paper's tables as `eval_info.json` grids with per-episode outcomes and task identity, plus per-call NFE logs |
| `results/benchmark/thor/` | all latency and energy artifacts with full hardware, protocol, thermal and GPU-co-tenancy metadata |
| `results/reports/` | derived analyses — curvature CIs, tolerance sweeps, selector audits, the clustering sensitivity re-analysis |
| `protocol/` | the prespecified non-inferiority protocol, fixed before any confirmation episode, including Amendment 3 |
| `checkpoints/` | reproduction recipe for the PushT fine-tune (configs + normalization stats; weights withheld — see `WHY_NO_WEIGHTS.md`: the base repo declares no license) |
| `media/` | three sample closed-loop rollout videos (latency-scaled playback, labeled) |

## New in v1.1.0

- **Second-platform latency.** All nine cells re-measured on an NVIDIA Jetson AGX Thor
  (L4T R39.2.1) at four `nvpmodel` power modes, three runs each, against a GB10 reference
  re-measured on the same container base. Sources for Tables A1 and A2.
  `results/benchmark/thor/results_thor_{70W,90W,120W,MAXN}/`, `results_gb10_2602/`.
- **Board energy** sampled from the Thor sysfs hwmon rails during the timed window only,
  with per-rail means so the figures can be recomputed under a different rail assumption
  (`code/benchmark/thor/recompute_energy.py`).
- **π0.5 six-point latency curve** (S ∈ {10, 6, 4, 3, 2, 1}) verifying the affine form that the
  paper's cost decomposition assumes. `results/benchmark/thor/results_gb10_pi05curve/`.
- **Real-observation latency check** — eight rendered observations across the four suites, testing
  the paper's dummy-zero-batch timing choice. Stage 1 (`results_realobs_gb10.json`) covered three
  cells unpaired; stage 2 (`results_realobs_gb10_stage2.json`) covers every configuration in the
  three headline reductions in one session, each bracketed by same-policy dummy timings.
- **Task-identity clustered bootstrap sensitivity** for the three co-primary comparisons, declared
  in protocol Amendment 3 before it was run.
  `results/reports/task_identity_bootstrap_sensitivity.json`.
- **Completeness fix.** v1.0.0 omitted the `eval_info.json` grids for several evaluation phases,
  including `preregistered_5pp_ni` — the co-primary confirmation behind Table 4 — and
  `percell_resolution` behind Table A7. All 722 grids are now present.

## Reproducing a number

Every latency figure carries its own provenance: each `latency_*.json` stores all 30 raw timings,
the thermal samples taken at cell boundaries, the GPU co-tenancy record, peak device memory, a
dtype census, and the platform snapshot taken before and after the run. Per-run directories are
kept alongside the aggregates, so a median of three runs can be re-derived rather than trusted.

Closed-loop cells are `eval_info.json` files carrying `task_group`, `task_id` and per-episode
`successes`, which is what the paired bootstrap and the McNemar tests consume.

## Notes and bounds

- Latency is timed on a dummy zero-input batch of the declared observation shapes; the
  real-observation check above measures what that choice costs.
- Board energy is the largest single hwmon rail on the Thor module. That rail carries no label,
  so its identification as module input is an inference from magnitude. Ratios between settings
  are insensitive to that calibration; absolute joules are not. The figures are not
  idle-subtracted, and the GB10 exposes no comparable rail, so energy is Thor-only.
- Rollout videos are not mirrored for the evaluation grids (only the three samples under
  `media/`); the `eval_info.json` outcomes are the data behind every table.

External assets are NOT mirrored here; sources are listed in the manuscript's Data Availability
Statement. `MANIFEST.sha256` covers every file in this archive.

Code is released under Apache-2.0; generated data and reports under CC BY 4.0.

## Version 1.2.0 (revision)

This version accompanies the revised manuscript *Training-Free Inference-Budget Reduction in Flow-Matching Vision-Language-Action Models for Robot Manipulation: A Prespecified Evaluation Against a Fixed Task-Success Margin*. Everything from v1.1.0 is unchanged
except `code/src/smolvla_pruning/eval_with_horizon.py`, replaced by the version the locked revision
runs used (its 2 September 2026 change affects only initial-state offset 0, which no locked block
uses). v1.2.0 adds the following:

- `protocol/`: the machine-readable confirmatory protocol
  (`preregistered_libero_multiseed_5pp_ni.json`, with its `.sha256`), the per-cell resolution
  protocol, the append-only deviation log, power plans and initial-state preflights. The manuscript
  cited these files, but v1.1.0 omitted them.
- `protocol/revision/`: the frozen plans of the experiments added in response to peer review (E1,
  E1b, E3, E7, E8, E9, E10, E11, E12, E13, E14), `REVISION_RECORD.md` (timeline, motivation and disclosures) and `HASH_LEDGER.md`
  (append-only SHA-256 digests).
- `results/outputs/libero_eval/revision_*`: the revision grids. `results/reports/revision/` holds
  their analyses.
- `run_audit.log` next to every confirmatory, per-cell and revision grid. Each file has one
  `[libero-state-map] task_id seed init_state_id` line per episode, so the locked pairing can be
  checked without the full console logs.
- `code/scripts/`: the confirmatory and per-cell launchers and analyses (omitted in v1.1.0), the
  revision launchers and analyses, and the audit extractor.
- `results/reports/revision/e9_environment/`: `pip freeze`, version and image-ID records of the
  closed-loop container (nvcr.io/nvidia/pytorch:26.04-py3, torch 2.12.0a0, CUDA 13.2) and the latency
  container (nvcr.io/nvidia/pytorch:26.02-py3, torch 2.11.0a0, CUDA 13.1); both use LeRobot commit
  b8ad81bf. LIBERO is installed at container start from `hf-libero>=0.1.3,<0.2.0` (0.1.4 according to
  the installation logs; the version was not recorded per run), with MuJoCo 3.8.1, robosuite 1.4.0 and
  EGL rendering.
- Checkpoints: `HuggingFaceVLA/smolvla_libero` revision 6721902b and
  `lerobot/pi05_libero_finetuned_v044` revision dbf8a3f7 (stored `n_action_steps` = 50).

Known labelling issues in archived files, kept as recorded: the GB10 `platform_thor.json` records
give `base_image: pytorch:26.04-py3` (a default), although the GB10 latency runs used the nv26.02
torch build stated in their `hardware` block; `cells.json` and `cells_revision_e8.json` carry
superseded `gb10_reference_ms` values that no reported figure uses; and
`reports/smolvla/curvature_ci/flow_error_probe_metaworld_real_n128_metaworld_real.json` holds
dummy-zero conditioning despite its name (the real-conditioning Meta-World estimate is
`curvature_ci_real/metaworld_n512_metaworld_n512.json`).

The confirmatory verdict is unchanged. It is still judged on blocks B1/B2 by the protocol frozen
on 11 August 2026. The revision experiments are secondary or exploratory, as each plan states.
