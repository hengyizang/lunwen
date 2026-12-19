# P308 / D508 — FineART bimanual manipulation dataset and FineART-VLA

Research date: 2026-12-20 (Asia/Shanghai)
Domain: AI × robotics / bimanual manipulation

## Paper identity and dates
- Title: FineART: Fine-Grained Annotated Robotic Trajectory Dataset and Vision-Language-Action Model for Bimanual Manipulation.
- Authors: Jade Choghari, Pepijn Kooijmans, Mansi Agarwal, Yusuf Umut Ciftci, Aseem Doriwala, Catherine Weaver, Mouli Sivapurapu, Kai Yang, Jackson Lee, Thomas Wolf, Pragna Mannam.
- arXiv: 2609.36416v1; first submitted 2026-09-29.
- DOI: https://doi.org/10.48550/arXiv.2609.36416 (arXiv-issued DOI; no journal DOI asserted).
- Dataset publisher: Scale AI Physical AI unit, co-released with Hugging Face LeRobot. Current public HF card observed 2026-12-20; no immutable dataset version/tag was exposed in the card snapshot.

## Dataset D508
Official entry: https://huggingface.co/datasets/lerobot/FineART
- License on dataset card: CC BY 4.0. Attribute Jade Choghari and coauthors, Scale AI, and Hugging Face LeRobot.
- Format: LeRobot dataset v3.0; Parquet episode/frame metadata and four H.264 video streams.
- Counts: 40,543 teleoperated episodes; 185,534,500 frames; 1,718 hours; 533,913 human-written subtask labels; 151 task IDs. These are different units and must not be summed.
- Robot: Trossen Stationary AI / ALOHA-style bimanual platform, ALOHA2 grippers; 14-dimensional joint+gripper state/action.
- Four RGB cameras at 30 fps, 640×360: overhead, low, left wrist, right wrist.
- Current HF card reports 1.86 TB and a single `train` split. The public dataset is accessible via the official HF dataset repository and LeRobot loader/streaming API.
- No independent held-out split is shipped. Build evaluation splits by episode_index (and preferably task/collection grouping); never randomly split frames or adjacent windows across train/test. The same episode's language annotation is repeated across frames, so frame-level splitting leaks near-identical trajectory and labels.
- Task distribution is imbalanced: about 77% of hours are everyday pick-and-place/sorting; sample by task_index when testing long-tail contact-rich skills.
- Current card provides no immutable pinned revision in the cited snapshot. Record the HF commit SHA before any replication and use it to pin data; do not imply the card's current state is a formally tagged version.

## Actual AI experiments (P308)
Model: FineART-VLA, a hierarchical VLA that predicts the next language subtask and conditions continuous bimanual action on the active subtask. The released checkpoint is initialized from π0.5 and uses a Gemma/PaliGemma-family backbone with a separate action expert; the checkpoint model license is Gemma, distinct from the dataset CC BY 4.0 and LeRobot code Apache-2.0.

Reported real-robot evidence:
- Spatial disambiguation task: subtask mid-training raised success from 32% to 100% in the reported ablation (25 trials per condition, as detailed in author/model-card material).
- Long-horizon task with step-by-step human subtask guidance: success rose from 16% to 76% (25 trials per condition). This is human-guided subtask progression, not autonomous completion; the corresponding autonomous breakfast-preparation condition did not succeed.
- Cross-embodiment transfer to YAM: after a fixed fine-tuning budget, the mid-trained model matched baseline performance with approximately 10× fewer fine-tuning demonstrations. The paper also reports zero-shot transfer to tasks absent from the new-hardware fine-tuning set; do not generalize this to all tasks or embodiments.
- Evaluation appendix reports six in-embodiment tasks and five cross-embodiment tasks, with 150 and 125 initial conditions respectively (275 total). Distinguish these benchmark initial conditions from the 25-trial ablation counts.
- FineART-VLA training uses 300,000 mid-training steps in the released checkpoint configuration. The public dataset contains 40,543 episodes; the archived configuration excludes seven episodes, so do not state that every episode was consumed by that exact run.

## Reproducibility and limitations
- Dataset card provides LeRobot loading and streaming examples, schema, camera/state/action fields, task lookup, subtask timeline semantics, and episode selection.
- Official model card exposes checkpoint/config/processor artifacts and links to LeRobot implementation and usage documentation.
- One split only: reproducibility requires an explicit episode-level split manifest, task-stratified metrics, and pinned dataset revision. The paper's reported task results are not a universal held-out test score over all 151 tasks.
- FineART-VLA checkpoint inherits Gemma terms; do not treat the model as CC BY 4.0 merely because the dataset is.
- The large 1.86 TB source package was not downloaded, mirrored, subsetted, or hashed in this run. No SHA-256 is claimed.
- The released checkpoint's license is Gemma; the implementation is in LeRobot under Apache 2.0. Verify upstream model terms before redistribution or commercial use.

## Decision
Admit P308 and D508. Both actual AI experiments and a public, licensed original dataset are evidenced by the author/maintainer's paper and official HF card. Keep the original data at its official source; do not mirror 1.86 TB.
