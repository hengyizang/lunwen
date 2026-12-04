# D198 / P191 · SeeingTouch visual-tactile robot manipulation

## Release identity and license

- Paper: *SeeingTouch: Grounding Touch in Vision for Contact-Rich Manipulation*, arXiv `2612.06044v1`, first submitted 2026-12-03 16:43 UTC. No journal DOI was found.
- Data: official author/institution Hugging Face dataset at fixed commit `c144051cc9bfcdae3efc4ba94714fa8451d2621e`, created 2026-12-03 02:17 UTC and last modified 03:13 UTC, CC BY 4.0.
- Model weights: fixed commit `10099eba1f1e2d23d172253d3d230653cdf89ba5`, CC BY 4.0.

The fixed data tree contains 663 files and 19,968,580,437 bytes; the fixed model tree contains 34 files and 1,517,421,828 bytes. This batch redistributes only the small official index, 12 split JSON files and one representative block's JSON metadata under CC BY 4.0. Video and large trajectory parquet files remain at the fixed official repository.

## Data scale and split

There are 600 real-robot teleoperation episodes for six tasks, 100 per task, at 30 fps: 300 LED-on/visual-tactile and 300 LED-off/depth episodes, totaling 279,217 frames. For every task × sensing mode, 45 episodes train and 5 validate, for 540/60 overall.

`build_audit.py` reproduces the official split accounting and confirms that every `(block, episode)` in the 12 JSON files exactly matches `episodes.csv`, with no episode crossing train/validation. This is an episode-level holdout, but each ten-episode collection block contributes nine train and one validation episode. Validation therefore shares robot, task, scene, hardware and immediate collection context; it is not cross-robot or cross-scene evidence.

## Actual AI experiment

The policy uses a ResNet-18 visual encoder, four-layer Transformer and flow-matching action head. Training uses 20,000 steps, batch size 32 and seed 0.

- In the six-task main real-robot experiment, SeeingTouch-WAM reaches `68.3%` success (reported interval `[60.8, 75.0]`), versus SeeingTouch `52.5%` and AnyTouch2 `49.2%`.
- Across unseen GelSight Mini and FlexiTac sensors it reaches `65.0%`, versus SeeingTouch `56.3%` and tactile-encoder baselines `7.5–21.3%`.
- The paper reports 840 primary, 480 cross-sensor and 80 control trials: 1,400 real-robot trials in total. Trial repetition is part of evaluation; it does not turn the six task setups into 1,400 independent hardware domains.

The cross-sensor experiment does not fine-tune on target sensors, but it still uses target-sensor startup/scale calibration. The public release does not include trial-level success logs or evaluation rollouts, so table values cannot be fully recomputed from the 600 training demonstrations. Only one training seed is reported.

## Reproduction boundary

The package preserves the official README, dataset index, episode index and all fixed split manifests, plus a representative block's small JSON metadata. It records rather than mirrors the 20 GB data and 1.5 GB weights. Paper comparisons between physical and digital tactile settings use different demonstrations and are not a paired causal ablation.
