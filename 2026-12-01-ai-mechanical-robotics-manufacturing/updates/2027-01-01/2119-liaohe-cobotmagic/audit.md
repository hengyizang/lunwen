# 2027-01-01 21:19 — Liaohe-CobotMagic-PnP candidate audit

## Decision
Candidate only; do not assign a P/D identifier or add to the main dataset index yet. The paper reports real AI policy experiments and an openly reachable ModelScope dataset page, but the retrieved provider page exposes no readable file inventory, immutable revision, dataset-specific license, or reproducible train/validation/test manifest. The paper itself gives success-rate bars without trial counts or a documented held-out protocol. These are material blockers under the main-list rules.

## Paper identity and chronology
- Title: *Liaohe-CobotMagic-PnP: An Imitation Learning Dataset of Intelligent Robot for Industrial Applications*.
- Authors: Yizhe Chen et al. (13 authors).
- arXiv: 2509.23111. v1 first submitted 2025-09-27; v2 revised 2026-12-02; v3 dated 2026-12-03.
- DOI: 10.48550/arXiv.2509.23111 (arXiv/DataCite DOI; no separate journal DOI verified).
- Public data endpoint named by the paper: ModelScope Liaohe_LAB/Liaohe-CobotMagic-PnP.

## Dataset and acquisition
- Paper reports 2,320 multimodal samples; about 18.6% failure cases (432 timestamped failure instances).
- Table II enumerates only 2,170 samples and explicitly omits the other 150; this discrepancy needs a manifest-level reconciliation.
- Platform: AgileX Cobot Magic dual-arm robot.
- Modalities: three RGB cameras, three depth cameras, master/puppet joint-state topics, six-axis force sensing; ROS timestamped streams.
- Example timing audit: four joint topics each mean 5.00 ms interval; color camera intervals roughly 40.50–45.63 ms in the tabulated sample; depth roughly 33.32–33.36 ms.
- Paper describes 640×480 RGB at 30 fps and pose tolerance ±0.1 mm. These are stated acquisition/engineering properties, not a guarantee every frame is present at those rates.
- No total byte size, stable dataset revision, per-file manifest or complete per-task episode inventory was verifiable from the provider page in this run.

## Actual AI experiments
- ACT (Action Chunking with Transformers): image + current joint position input; predicts target joint-position sequences; L1 reconstruction plus KL regularizer; temporal ensembling at inference.
- π₀ VLA: flow-matching action generation conditioned on images, language instructions and robot state.
- Six task-level reported success rates (read approximately from the paper's plotted bars):
  - ACT: 67%, 63%, 62%, 69%, 73%, 61%.
  - π₀: 56%, 55%, 57%, 42%, 53%, 55%.
- These are approximate chart readings, not exact tabulated metrics. The paper gives no number of evaluation trials per task, seeds, confidence intervals, or explicit train/validation/test split. Do not interpret them as a statistically controlled held-out benchmark.
- The paper's claims of ACT >60% and π₀ >40% are directly stated, but the detailed reproducibility protocol is insufficient.

## Leakage and generalization risks
- The paper does not specify whether the same physical objects, lighting configurations, disturbance seeds, or recording sessions appear across training and evaluation.
- Random frame/window splitting would leak adjacent frames and highly correlated temporal sequences. Any independent reproduction should group by complete episode, object identity, disturbance condition, and session.
- The table's 2,170/2,320 sample mismatch must be resolved before exact split reconstruction.
- Success-rate bar heights should not be ranked against other robot benchmarks without trial counts and identical task/robot protocols.

## Licensing and redistribution
- ModelScope dataset page is reachable, but its content was not readable in this retrieval; no authoritative dataset license or explicit redistribution permission was confirmed.
- The arXiv paper's CC BY metadata (where shown by third-party catalogue) is not a substitute for the dataset's own license.
- No files downloaded, extracted, cleaned, mirrored, or checksummed. Do not redistribute until the provider license and all included media/robot data rights are verified.

## Main-list gate
Keep as a high-priority candidate. Promote only after obtaining:
1. provider-side file inventory and immutable revision;
2. explicit dataset license and third-party asset terms;
3. episode-level split manifest or author clarification;
4. exact evaluation trial counts/seeds and model training details;
5. reconciliation of 2,170 tabulated versus 2,320 total samples.
