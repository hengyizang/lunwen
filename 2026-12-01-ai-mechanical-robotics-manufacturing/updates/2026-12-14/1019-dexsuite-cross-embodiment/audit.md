# P279 / D490 — DexSuite cross-embodiment dexterous manipulation benchmark

Audit date: 2026-12-14 (Asia/Shanghai)

## Admission
Admit P279/D490. The authors publish task-level LeRobot demonstration datasets with explicit per-repository Apache-2.0 metadata, a benchmark protocol, six imitation-learning baselines, and repeated held-out-seed closed-loop evaluation. This is a simulation benchmark, not evidence of real-robot deployment.

## Paper identity and chronology
- Anas Houssaini et al., “DexSuite: An All-in-One Framework for Dexterous Manipulation Across Arms, Hands, and Tasks.”
- arXiv:2610.37799 v1; first submitted 2026-10-27 18:21:34 UTC.
- DOI: 10.48550/arXiv.2610.37799 (arXiv-issued DOI; no journal DOI verified).
- Author project page: https://dexsuiteorg.github.io/
- Author documentation: https://dexsuite.readthedocs.io/en/latest/

## D490 dataset identity
- Official dataset index: https://dexsuite.readthedocs.io/en/latest/data/index.html
- Public datasets hosted by the authors under the Hugging Face `dexsuite` namespace; example:
  https://huggingface.co/datasets/dexsuite/reach_franka_robotiq
  https://huggingface.co/datasets/dexsuite/lift_franka_franka_umi_tacticle
- Public release date is not separately stated on the documentation/HF cards inspected. The paper's first-public date (2026-10-27) is not asserted to be the data release date.
- Semantic dataset version/tag: none shown in the inspected dataset cards; use the current HF repository revision as an unversioned snapshot and pin a commit SHA before experiments. No commit SHA was retrieved in this audit.
- Total: 4,700 successful episodes across 16 task–embodiment pairs, recorded at 20 Hz with front and wrist cameras, full robot state, task state and action.
- Composition: 700 human teleoperation demonstrations; 1,200 scripted-expert demonstrations; 2,800 successful machine-generated policy rollouts.
- Human tier: 50 per task–embodiment pair for 14 pairs, recorded with Vive tracker and Manus glove.
- Scripted tier: 200 per pair across six UMI/Sharpa task–embodiment pairs; UMI sets include tactile pad readings.
- Machine-generated tier: 200 per pair across 14 pairs.
- Format: LeRobot; author docs also describe HDF5 export for robomimic.
- Licence: Apache-2.0 is explicitly displayed on individual HF dataset cards inspected (including reach_franka_robotiq and lift_franka_franka_umi_tacticle). Check every component repository and third-party asset separately before mirroring a full combined corpus.
- Each individual task repo's metadata uses a train split covering its episodes (e.g. 51/51 in reach_franka_robotiq; 50/50 in lift_franka_franka_umi_tacticle). This is not a benchmark-wide held-out split.

## Actual AI experiments
The authors benchmark six imitation-learning baselines:
- BC-G (state)
- BC-GMM (state)
- BC-T (state)
- Diffusion Policy (state)
- ACT (image)
- Diffusion Policy (image)

The benchmark contains 11 tasks and 16 task–embodiment pairs:
- Cross-embodiment track: Reach, Lift, Push, Pick & Place, Stack, each with a parallel-jaw gripper and Allegro hand.
- Dexterity track: Rack Mug, Move Pan, Drill to Point, Place Fruits (Allegro); Spray Graffiti and Toast Bread (Sharpa).

Training uses each pair's demonstrations: 50 human demonstrations, or 200 scripted demonstrations for Spray Graffiti and Toast Bread. During training the policy is evaluated every 50 epochs on 50 episodes and the highest-success checkpoint is retained. The selected checkpoint is then evaluated on three new seeds with 50 episodes each; results are mean ± standard deviation.

Representative results:
- Reach / parallel gripper: state Diffusion 100±0%; Allegro 97±1%.
- Push / parallel gripper: state Diffusion 63±2%; Allegro 68±5%.
- Pick & Place / Allegro: BC-T 76±5%; state Diffusion 67±3%.
- Rack Mug / Allegro: state Diffusion 82±2%; image ACT 37±6%.
- Move Pan / Allegro: image ACT 89±3%; state Diffusion 69±6%.
- Drill to Point / Allegro: state Diffusion 50±2%.
- Place Fruits / Allegro: image ACT 27±5%.
- Stack remains difficult: state Diffusion 16±2% for parallel gripper and 9±5% for Allegro.
- Neither baseline solves Toast Bread; Spray Graffiti remains near zero.

The author protocol explicitly warns that selecting the maximum of noisy in-training rollouts is optimistic: ACT's in-training maximum exceeded its selected checkpoint's new-seed result by 7 percentage points on average over 14 pairs. With 50 episodes, standard error can reach 7 points; 150 evaluation episodes reduces it to about 4. Small differences should not be overinterpreted.

## Split, leakage and validity audit
- The public LeRobot task repos generally mark all episodes as train. There is no single benchmark-wide train/validation/test partition.
- Standard baseline training is based on 50 human demos per pair (or 200 scripted demos for the two Sharpa tasks), not indiscriminately on all 4,700 mixed-tier episodes. The 2,800 machine-generated episodes are a distinct data tier and must not silently be mixed into an imitation-learning replication.
- Evaluation is closed-loop in the simulator with three new seeds × 50 episodes after checkpoint selection. This is stronger than reporting training-rollout maxima, but the paper does not claim held-out object/scene families beyond the task reset randomization.
- For custom learning experiments, split by full episode and collection tier; never split frames from one trajectory across train/test. For cross-embodiment claims, train on one embodiment and evaluate the other under the identical task definition and success checker.
- The 16 pairs are not 16 independent task families: five tasks are paired across gripper/hand; six are hand-specific. Do not average all pairs as if task difficulty and embodiment were independent factors.
- Task success predicates and horizons differ by task; compare within pair and protocol, not raw success rates across unrelated tasks.
- The framework supports many robot/hand combinations, but the reported benchmark evaluates only the specified 16 pairs. Do not infer that all supported combinations have benchmark results.
- All results are simulated Genesis rollouts. No real-robot performance claim is established by these baseline tables.

## Reproducibility and acquisition status
Author docs provide per-task dataset links, LeRobot loading instructions, action-layout metadata, environment configuration and robomimic conversion instructions. The benchmark docs specify training checkpoint selection and new-seed evaluation. Example HF cards identify schema, episode/frame counts, FPS, train split and Apache-2.0 license.

Not completed in this run:
- no HF binary archive was downloaded;
- no episodes were extracted or cleaned;
- no local SHA-256 was computed;
- no immutable HF commit revision was pinned;
- no baseline was rerun.

The data release date and immutable snapshot remain unresolved; use a pinned HF commit SHA in any subsequent reproduction and record the date of retrieval.

## Research value
Strong fit for AI × robotics / mechatronics:
- cross-embodiment policy learning with task semantics held constant;
- tactile vs visual/proprioceptive imitation learning;
- dexterous manipulation failure analysis;
- policy selection bias and repeated-seed evaluation;
- transfer between parallel grippers and multi-finger hands.
