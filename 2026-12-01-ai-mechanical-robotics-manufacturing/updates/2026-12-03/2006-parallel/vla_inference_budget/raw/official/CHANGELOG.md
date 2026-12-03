# Changelog

## 1.2.0 — revision

### Added
- Revision experiments with plans frozen before data, documented in
  `protocol/revision/REVISION_RECORD.md`:
  - E1: masked-prefix elimination alone on π0.5 (S = 10), locked B1/B2, 800 episodes.
  - E1b: π0.5 base rerun on locked B1/B2 (800 episodes). It gives a run-to-run noise floor for the
    E1 episode discordance.
  - E3: third initial-state block (states 30–39), all three co-primary comparisons, 2,000
    episodes, as an exploratory replication.
  - E7: independent re-confirmation of the two SmolVLA comparisons on initial states never reached
    by the selection grid (3,600 new episodes; α split over two looks).
  - E8: latency cells requested in review (S = 50 for both models; π0.5 masked-prefix elimination at
    S = 10), measured under the Table A1 protocol with same-session reference cells.
  - E9: same-boundary latency references (stock select_action control step at K = 1; π0.5 at its
    closed-loop K = 50), wall-clock cost of the online step controls at forced NFE, the bf16
    deviation of masked-prefix elimination on 472 closed-loop π0.5 prediction calls, and container
    environment captures.
  - E10: stock π0.5 on locked B1 with n_action_steps = 10, the setting of the LeRobot reference
    evaluation, paired with the K = 50 base cell (400 episodes): 97.5% against 88.75%, which accounts
    for the reproduction gap to the reported 97.5%.
  - E11: π0.5 S = 1 + masked-prefix elimination at n_action_steps = 10 on the same 400 episodes,
    paired with the E10 cell: 96.5% against 97.5% (one-sided lower bound −3.0 pp at α = 0.05/3).
  - E12: stock SmolVLA on locked B1 rendered at 256 × 256 (the checkpoint's training resolution)
    instead of LeRobot's 360 × 360 default, paired with the confirmatory base cell (400 episodes):
    70.5% against 60.25%. The evaluated checkpoint keeps all 32 VLM layers and is not the 16-layer
    0.45B model behind the published 87.3%.
  - E13: SmolVLA S = 3 and joint S = 4, K = 10 at 256 × 256 on locked B1, paired with the E12 cell.
  - E14: block B2 at the reference settings (π0.5 at K = 10; SmolVLA at 256 × 256). Two-block lower
    bounds at α = 0.05/3: −2.0 pp (π0.5 composed), +1.875 pp (SmolVLA S = 3), −1.875 pp (joint).
- Post hoc analyses run on existing data: a pairing audit of all 112 locked cells
  (`pairing_audit_results.json`), task-level sensitivity of the secondary SmolVLA datasets
  (`task_sensitivity_posthoc_results.json`) and a reproducible record of the screen inputs C,
  τ_task and H_eff with bootstrap intervals (`screen_inputs_posthoc_results.json`).
- Post hoc selection-overlap analysis. The exploratory selection grid was unlocked; its
  reconstructed initial-state indices reach 18, so confirmation block B1 partly overlaps the
  selection data, while B2 and B3 do not. The analysis also repeats the co-primary analysis on
  B2+B3 (`analyze_revision_selection_overlap.py`, `selection_overlap_posthoc_results.json`).
- `run_audit.log` per-episode seed/state mapping for every confirmatory, per-cell and revision cell.
- Confirmatory and per-cell launchers, analyses, power planners and the initial-state preflight
  script.

### Fixed
- **Protocol files missing.** v1.1.0 shipped only the protocol narrative. It lacked the
  machine-readable protocol and its SHA-256, the per-cell protocol and the deviation log, although
  the manuscript cites all of them. All are now under `protocol/`.

## 1.1.0 — 2026-09-16

### Added
- Second-platform latency: all nine cells on an NVIDIA Jetson AGX Thor (L4T R39.2.1) at four
  `nvpmodel` power modes, three runs each, with a GB10 reference re-measured on the same
  container base so the columns differ by accelerator rather than by software.
- Thor board energy, sampled from sysfs hwmon rails during the timed window only, with per-rail
  means retained so the figures can be recomputed under a different rail assumption.
- π0.5 six-point latency curve, S ∈ {10, 6, 4, 3, 2, 1}, verifying the affine form the paper's
  cost decomposition assumes (R² = 0.9995, residuals within ±0.8%).
- Real-observation latency check on eight rendered observations across the four suites: stage 1
  (three cells, unpaired) and stage 2 (all six configurations behind the three headline reductions,
  one session, paired dummy brackets; reductions agree within 0.33 pp).
- Task-identity clustered bootstrap sensitivity for the three co-primary comparisons, declared in
  protocol Amendment 3 before it was run.
- Measurement harness for the second platform, including the energy recomputation tool.

### Fixed
- **Missing evaluation grids.** v1.0.0 shipped 217 of the 722 `eval_info.json` grids. The absent
  ones included `preregistered_5pp_ni`, the co-primary confirmation behind Table 4, and
  `percell_resolution` behind Table A7, so those tables could not be reproduced from the archive.
  All 722 are now present.
- Board-power rails were double-counted in the first energy computation: a module rail exposed as
  both `powerN_input` and an `inN`/`currN` pair was registered twice, and component rails were
  added on top of the module total that already contained them. Corrected to the largest single
  rail, with the summed value retained only as a labelled upper bound.

### Notes
- Rollout videos are not mirrored for the evaluation grids; the `eval_info.json` outcomes are the
  data behind every table. Three sample videos remain under `media/`.

## 1.0.0

Initial release accompanying the first manuscript submission.
