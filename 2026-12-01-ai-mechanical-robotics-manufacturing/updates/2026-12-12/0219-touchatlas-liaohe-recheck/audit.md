# 2026-12-12 02:19 CST — TouchAtlas / Liaohe / TacVerse identity audit

## Scope and disposition

This batch records two robot-learning candidates and one dataset-name collision. No formal P/D row is added because the public release evidence does not yet satisfy the project's complete admission rule (especially explicit data licence / independently verifiable release snapshot). No existing row is edited.

## A. TouchAtlas / TouchCompass

- Paper: *Touch in the Loop: Hierarchical Visuo-Tactile World Action Models for Contact-Rich Manipulation*.
- arXiv: 2612.13532v1; first submitted 2026-12-08 17:13 UTC. This is the actual first-public date, not a later issue date.
- Official paper: https://arxiv.org/abs/2612.13532
- Author project page: https://bl9cksheep.github.io/touch-in-the-loop/
- Official dataset card: https://huggingface.co/datasets/bl9cksheep/TouchAtlas
- Paper DOI: arXiv-issued DOI 10.48550/arXiv.2612.13532 (arXiv page labels registration pending at retrieval).

### AI experiment evidence

TouchCompass is a hierarchical visuo-tactile world-action model with a shared Mixture-of-Transformers backbone and visual, tactile and action experts. The system operates at three timescales: a slow world-action model jointly predicts future visual observations, tactile observations and actions; fast CRAC corrects current actions using live touch; intermediate SIM aggregates touch/corrections into an interaction state that modulates subsequent action-chunk denoising.

Author-reported real-robot evaluation on eight contact-rich tasks:
- π0.5: average task score 41.25
- T-Rex: 41.75
- N0-TWAM: 50.75 (strongest listed baseline)
- TouchCompass: 73.75
- TouchCompass + TouchAtlas pretraining: 79.75

Tasks: gear assembly, cucumber peeling, vase wiping, fruit grasping, USB insertion, brush writing, bottle uprighting, snap-fit assembly. These are task scores (0–100), not a pooled success probability. Project page additionally reports ablations, contact/visual perturbations, unseen-object and position generalization.

### Dataset facts and blockers

Paper-reported scale: 32,081 trajectories, 105 tasks, 26 contact-behaviour classes; outcomes include success, recovery, partial success and failure. Modalities include wrist/global RGB, two tactile streams, language/task information and robot state/action. Data are packaged as ZIP archives containing up to 50 independent episode-level Zarr stores; published_manifest.json is the authoritative list of actually released episodes.

Crucial limitation: the Hugging Face page is only a gated pointer (7.35 kB page repository, not the trajectory corpus); full data are said to be on ModelScope. Manual approval is required to see download_link.txt. The dataset card does not declare a licence. Therefore 32,081 is paper-reported total, not verified released episode count; do not treat the HF pointer as a data mirror, do not redistribute, and do not register as an open-data D row until a licence, release manifest, version/commit, and actual package inventory are verified.

Leakage/reproducibility checks still needed: inspect official episode IDs and collection-session/task splits; determine whether the eight real-robot test tasks share objects, fixtures, initial positions or recording sessions with training; record exact model checkpoint, robot embodiment, trial counts and score aggregation from full paper/supplement. Do not infer a split protocol from the dataset format.

## B. Liaohe-CobotMagic-PnP — chronology correction and candidate status

- arXiv ID: 2509.23111.
- v1 first submitted 2025-09-27; v3 revised 2026-12-03 (not a paper first published in December 2026).
- Official arXiv: https://arxiv.org/abs/2509.23111
- Official dataset pointer in paper: https://modelscope.cn/datasets/Liaohe_LAB/Liaohe-CobotMagic-PnP

The v3 revision is a substantive new version, but the original work is from September 2025 and was accepted to IAI 2025. Current paper describes 2,320 multimodal samples and 432 timestamped failure instances; 2,170 samples are enumerated in the displayed task table. Sensor evidence includes 640×480 RGB at 30 fps, six-axis force sensing and 14 recorded dimensions/joint-state fields; stated pose tolerance ±0.1 mm. Disturbances include lighting, object geometry/colour and ±0.5 mm platform displacement.

AI evaluation reported in v3 includes ACT success >60% and π0 >40% in dynamic-disturbance tasks. The available text does not establish a rigorous matched baseline comparison, clear train/validation/test grouping by complete physical trial, or a complete reproducibility package. The exact sample-level split and whether repeated/adjacent observations cross partitions remain unverified. A search/discovery mirror labels CC BY 4.0, but that is not the ModelScope publisher's own dataset card; do not treat it as authoritative licensing. The ModelScope page was reachable but returned no readable metadata in this run. Thus candidate only; no D row.

## C. Name collision: two unrelated datasets called “TacVerse”

1. Existing indexed paper dataset D48 / P45 and D464 / P251: Lan Wei et al., *TacVerse: A Multisensor Dataset and Benchmark for Cross-Sensor Vision-Based Tactile Perception*, DOI 10.1002/adrr.70169. It contains 106,800 tactile images from seven VBTSs; the associated HF dataset is Lan-2025/Tactile, declared CC BY 4.0 but gated behind contact-information consent. Existing index rows already cover it; do not duplicate.
2. Separate Xense Robotics dataset also named TacVerse: official HF organization/release describes XTac-UMI-G1 bimanual visuotactile demonstrations, 171 tasks, 66,280 trajectories and 138,382,131 frames (~1,281.3 h) in an OXT export; declared CC BY-SA 4.0 and access-gated. A separate OXT selected export reports 161 task stores, 1,989 trajectories and 4,524,016 frames. This is not the 106,800-image academic TacVerse dataset. No matching peer-reviewed/preprint AI experiment paper was verified in this run, so this is watchlist-only, not a formal D row.

## D. Existing entry check

- IMPACT is already present as P216/D230; no duplicate added. Current author project page reports v1.1, 112 trials, 13 participants, 39.5 video hours, and trial-level splits that co-assign synchronized views. Data and code have separate licence files; the dataset licence is CC BY-NC-SA 4.0. It was not changed in this batch.
- TacVerse academic benchmark is already present in existing dataset rows D48 and D464 and paper rows P45/P251; no duplicate added.

## Actions

- No raw dataset bytes downloaded or extracted in this run.
- No cleaned subset or checksum generated.
- No formal CSV/index row added or changed.
- This audit only preserves verified source facts and explicit unresolved checks.
- No independent subagents or dedicated Exa connector were available/used; web and publisher/author primary pages were used instead.
