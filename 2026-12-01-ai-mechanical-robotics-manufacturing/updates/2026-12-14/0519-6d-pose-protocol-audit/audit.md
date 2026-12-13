# P276 — A Controlled Protocol-Audit Study of Multi-Scale and Occlusion-Aware Modules in Direct 6D Pose Regression

## Identity and chronology
- Authors: Xiaohua Zhong, Longbiao Huang, Lin Li.
- Publisher: Frontiers in Mechanical Engineering, Mechatronics.
- DOI: https://doi.org/10.3389/fmech.2026.1924925
- Publisher page: https://www.frontiersin.org/journals/mechanical-engineering/articles/10.3389/fmech.2026.1924925/abstract
- First online publication: 2026-12-11 (publisher article page identifies the final formatted version as forthcoming).
- Received 2026-07-01; accepted 2026-11-05. Do not substitute acceptance date for publication date.
- Open-access article licence: CC BY 4.0.

## Actual AI experiment
Task: monocular 6D object-pose regression under occlusion, evaluated on the BOP19 LM-O benchmark.
Baseline: ResNet-18 + global average pooling + MLP. Controlled variants add a feature pyramid network (FPN), channel-gated occlusion attention, or spatial-gated occlusion attention; three seeds per variant.
Training: pose-diverse PBR training and a scale-preserving fixed-window crop after the authors identified four silent protocol defects in an earlier implementation.
Evaluation: official BOP19 metrics on LM-O. Every audited variant obtains AR approximately 0.01; FPN and the two occlusion-aware modules do not meaningfully improve the baseline within the pre-specified equivalence margin ΔAR ±0.02 (seed-paired 95% CIs).
A diagnostic substitution experiment shows that replacing predicted translation with ground truth raises AR 27.8-fold (0.0101→0.2814), while replacing rotation raises it 2.6-fold. A rebuilt baseline using crop-relative translation plus an explicit scale cue raises AR 0.0106→0.1001 and test ADD(-S) 25.85→13.38 cm. The modules were not re-run on this improved baseline, so the null result is configuration-bounded.

## Data and access
The evaluation dataset is the pre-existing BOP Linemod-Occluded (LM-O) dataset, not a new dataset release:
- BOP official dataset catalogue/download instructions: https://bop.felk.cvut.cz/datasets/
- BOP official Hugging Face organisation: https://huggingface.co/bop-benchmark/lmo
- LM-O source dataset licence is CC BY-SA 4.0 (as stated by the BOP catalogue, attributing the original LM-O source).
- BOP provides RGB-D images, 3D object models and pose annotations in BOP format. The catalogue documents train/test assets and the supported 6D localization/detection tasks.
- This paper's own PBR training renders are not the same thing as the real LM-O test images; keep those sources distinct.
No new D identifier is assigned: LM-O is an established benchmark, not a newly released dataset or version in this paper.

## Reproducibility and leakage audit
Positive: authors state that code, data splits and per-run results are released; three seeds and paired confidence intervals are reported; the evaluation uses official BOP19 metrics.
Cautions:
1. The paper reports validation ADD around 19–21 cm and test around 23–25 cm, indicating a substantial translation error floor even without an obvious distribution shift.
2. The 2×2 crop factorial is not decisive (AR 0.0101 vs 0.0097); the authors explicitly avoid attributing the result to pose diversity because the second training source differs in several factors and is degenerate.
3. The improved translation-aware baseline was not subjected to the FPN/attention ablation, so no claim that these modules are generally ineffective is warranted.
4. The BOP test annotations are benchmark evaluation ground truth; they must not be used for training, threshold tuning or model selection. Report exact BOP19 split and object/image protocol.
5. BOP LM-O is CC BY-SA 4.0; the article's CC BY 4.0 licence does not override the dataset's separate terms.
6. The current Frontiers page is the early citable publication and says the final formatted version will follow. Recheck for a Version of Record before later bibliographic updates.

## Disposition
Formal paper entry P276. Reuses the established public LM-O benchmark without creating a duplicate dataset ID. No raw dataset or derived subset was downloaded, mirrored or redistributed in this batch; no local checksum is claimed.
