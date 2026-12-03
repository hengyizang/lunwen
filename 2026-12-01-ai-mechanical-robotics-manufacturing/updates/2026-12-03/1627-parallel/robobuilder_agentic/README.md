# RoboBuilder candidate evidence package

This package is a small, reviewable evidence bundle for **RoboBuilder: Agentic Robot Co-Design with Real-world Video Feedback in the Loop**. It is pinned to the official Hugging Face dataset revision `55b80cf4a125ba760c37f1a4894f7ce37fb64ce1` and cross-checked against arXiv v1 and the official project page.

## Inclusion decision

**Include** as a strong AI × mechanical design / robotics / mechatronics entry. The work evaluates actual coding agents that jointly design hardware and open-loop motor programs, and it contains physical build evidence rather than simulation-only claims.

This evidence does **not** support treating the reported leaderboard as a clean comparison of foundation models. Claude-family models run in Claude Code, while GPT-family models run in Codex. Full agent runs are single-run, the simulation budget rather than token budget is held constant, and the physical builds are selected from simulation passes.

## Fixed versions and dates

| Item | Fixed value |
|---|---|
| arXiv | `2611.23855v1`, submitted 2026-11-18 05:02:07 UTC |
| arXiv DOI | `10.48550/arXiv.2611.23855` (arXiv/DataCite identifier, not a publisher DOI) |
| HF repository created | 2026-11-17 17:30:36 UTC |
| HF fixed revision | `55b80cf4a125ba760c37f1a4894f7ce37fb64ce1` |
| HF revision modified | 2026-11-19 20:19:03 UTC |
| HF repository storage field | 127,916,242,293 bytes |
| HF web UI total | 131 GB; 31,097 rows |
| Data license | CC BY 4.0 |
| Code license | MIT, as stated by the paper dataset card and HF card |

## Scale: do not merge the incompatible counts

The paper/project and the released dataset use different populations. They must be retained as separate versioned statements.

| Source and version | Simulations | Distinct robots | Physical robots | Real videos / tries |
|---|---:|---:|---:|---:|
| arXiv v1 / project experiment | 16,427 | 12,774 | 135 | 461 paired real videos |
| HF fixed revision, hero/API text | 16,850 | 13,534 | not restated | 416 real-world videos |
| HF fixed revision, dataset-card contents table | 16,850 | 13,534 | not restated | 417 `real_videos` rows |

The same HF revision is internally inconsistent by one real-video row: its headline/API description says 416, while its contents table says 417. The table counts sum exactly to the UI total: `16,850 + 13,534 + 296 + 417 = 31,097`. This package does not guess whether the extra row is a duplicate, metadata-only row, or a later inclusion.

## Actual AI experiment

Four frontier coding-agent configurations receive the same documents, validator, design review, simulator/verdict, contact sheets, videos, and simulation budgets:

- Opus 5.5 and Sonnet 5.5 in Claude Code;
- GPT-6 Astra and GPT-6.1 Sol in Codex;
- all at medium reasoning effort;
- ten obstacle types at three levels;
- Cross: 30 simulations; failed Cross may receive 30 more simulations plus one printable part type;
- Light and Fast: 50 simulations each; All-in-one: 300 simulations.

Each agent runs each task once. The released leaderboard extraction is in `upstream/project_leaderboard.csv`.

## Physical experimental unit and coverage

The physical experimental unit is a **single hand-built realization of a robot design**, not a video and not a simulation. The paper accounts for 135 builds as:

- 26 simulator-learning builds;
- 87 benchmark designs that passed simulation;
- 4 All-in-one robots;
- 18 hardware-loop redesigns.

The builds used about 13,000 pieces and an estimated 240 hours of assembly, repair, course reset, testing, and filming, plus about 106 hours of machine printing time. Each design was built once and filmed in up to three tries; a real pass is awarded if any try reaches the goal. Light and Fast designs were not built.

Consequences:

- assembly error, build-to-build variation, and try-to-try variation are not separated;
- the reported 66% is `57/86` simulation-passing benchmark designs crossing in reality, not 66% of all 135 builds;
- simulated failures were not built, so the false-negative rate of the simulator is unmeasured;
- the 135 physical robots are not 135 repeated trials of one design.

## Split, leakage, and confounding audit

- Simulator learning uses filmed training and validation runs. It predicts 35/38 labelled runs and 9/10 validation runs, but the validation runs also guided which changes were kept; this is not a blind untouched test.
- Subsequent benchmark designs were not used for simulator fitting and provide the strongest held-out evidence, but obstacle families and the physical system remain shared.
- Only simulation passes are selected for physical construction. This selection-on-outcome prevents symmetric sim-to-real error estimation.
- Each hardware-loop correction is fitted to one observed failure in an agent-specific simulator copy and is not checked against the other filmed runs.
- Agents carry a lessons file to the next level, so level results are sequential rather than independent IID samples.
- Model and harness are paired, not crossed. A Claude-vs-GPT rank is therefore also a Claude Code-vs-Codex comparison.
- Full agent runs are not repeated. Only the four All-in-one robots receive ten seeded perturbed simulation rescoring runs per obstacle.
- The benchmark's combined score is dominated by simulation tasks. It must not be labelled a pure real-robot score.

## Reproducibility coverage

The fixed HF release exposes four configs (`simulations`, `robots`, `final_designs`, `real_videos`) and includes designs, programs, simulation verdicts/renders, real videos, loop records, CadQuery/STL printed parts, and build packages. The paper further describes released courses/build plans, a 132-part-type / 3,057-piece inventory, validator, simulator source and learned parameters, and bench checks.

Exact reruns still require access to the named closed models and their agent CLIs. Physical reproduction additionally requires the part inventory, course construction, manual assembly, battery/IR conditions, and substantial labour.

## Redistributed sample

`upstream/representative_design_gpt6_astra_bridge_L1.json` preserves every JSON value from the upstream `original_design.json` for the GPT-6 Astra Bridge L1 hardware-loop case at the fixed revision. Only insignificant JSON whitespace was normalized; canonicalized JSON was compared with the source and matched exactly. It is included as a compact CC BY 4.0 example of the released machine-readable robot representation. Attribution and the exact source URL are recorded in `SOURCES.md` and `source_manifest.json`.

## Files

- `SOURCES.md` — human-readable source and attribution record.
- `source_manifest.json` — machine-readable provenance, coverage, and checksums.
- `audit.json` — machine-readable eligibility and risk audit.
- `upstream/hf_repository_metadata.json` — selected official fixed-revision API metadata.
- `upstream/dataset_card_counts.csv` — exact count statements extracted from the fixed HF card.
- `upstream/project_leaderboard.csv` — official project-page leaderboard extraction.
- `upstream/representative_design_gpt6_astra_bridge_L1.json` — exact upstream design file.
- `checksums.sha256` — SHA-256 digest list.
