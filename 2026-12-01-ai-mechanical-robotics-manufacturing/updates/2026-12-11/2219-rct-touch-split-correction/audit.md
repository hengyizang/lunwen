# RCT split correction and TouchWAM release coverage audit

Date: 2026-12-11 22:19 Asia/Shanghai

## RCT — substantive correction to existing P150 / D156

Paper: Jingbo He, Michael Färber, Roberto Calandra, “RCT: A Robot-Collected Touch–Vision–Language Dataset for Tactile Generalization.” arXiv:2606.31694v1, first submitted 2026-06-30; author page says under review at CoRL 2026.

Official project/data page: https://faerber-lab.github.io/RCT/
Paper: https://arxiv.org/abs/2606.31694
Dataset share: https://figshare.com/s/a5ed417ba6602ccad0f6
Author-declared dataset license: CC BY 4.0.

Scale and modalities: 29,279 DIGIT tactile frames; 1,832 full robot contact sequences (presses); 122 industrial reference materials in 7 categories; 3 DIGIT sensors; 0.10 mm indentation increments and 15–17 frames per press; per-frame force/depth; one 2048×1536 material photo per material; 54-term material descriptors from two human annotators plus Gemma-3-27B VLM. The author page offers split files for six held-out settings, split-generation toolkit and evaluation scripts. It says an early material-ID format mismatch in annotator labels has been corrected in the released metadata.

The Figshare short share link did not expose a stable DOI, semantic version, file-level size/checksum or publication date in this audit. Do not invent these fields.

### Critical split audit
The current author page reports that the older TVL/HCT public split has 279/279 test contact sequences also present in training, with a median nearest same-sequence training-frame gap of one indentation step. A training-free raw-pixel nearest neighbor reaches 98.3% top-1 sequence recovery. This is direct evidence of near-duplicate physical interaction leakage; scores from that old split must not be interpreted as tactile generalization.

The author page now provides six physically meaningful settings: held-out material (K=2,5,20), category, entire contact sequence, contact position, DIGIT sensor instance, and a frame-random control. The primary held-out-material K=20 tactile-to-text Recall@1 is 25.1±6.1% over three draws. Held-out sensor instance yields 21.51% tactile-to-text and 13.00% tactile-to-vision R@1. On a representative split, removing sequence overlap lowers tactile-to-text R@1 from 80.0% to 62.3%; adding material holdout lowers it to 20.4%. Uniformly sampling five frames across the press gives 68.18% R@1 using 7,055 frames versus 62.44% using 22,576 full-density frames.

Correct independent unit: a full physical press/contact sequence for sequence generalization, and the material for novel-material deployment. Adjacent frames within a press are near-duplicates. Report multiple held-out draws and dispersion.

Registry action: P150/D156 already exist. No new P/D ID created. Paper first-public date remains 2026-06-30; current author page is a substantive protocol/data-metadata correction, not a new paper or a claimed new dataset version.

## TouchWAM — release coverage correction to existing P252 / D465–D468
Paper: arXiv:2612.09653v1, submitted 2026-12-06. Paper reports an 8,048-hour corpus from 29 sources and 718,314 episodes: 3,425h robot data, 4,500h egocentric video with estimated touch, and 123h human tactile-glove recordings. The 4,500h estimated-touch segment is not measured tactile-sensor data.

The official HF collection describes the initial public release as 1,100+ hours. Visible repositories:
- SharpaDex 296h, CC BY-NC 4.0
- RoCo 104h, CC BY 4.0
- HumanoidEveryday 32h, Apache-2.0
- RoboCOIN 139h, Apache-2.0
- Dexora 41h, MIT
- Dex3 2.5h, Apache-2.0
- DexMulti 1.2h, CC BY 4.0
- RW-RL 178h, CC BY 4.0
- DROID 163h, CC BY 4.0
- HABIT 149h, CC BY 4.0

This is heterogeneous multi-source material, not one uniformly licensed dataset. Reuse and redistribution must be decided per source. The paper evaluates four simulation benchmarks and ten real-robot tasks; real-world comparison uses 520 trials per method. P252 and D465–D468 already exist; no duplicates created.

## Limits
No Exa-specific connector was exposed and no independent subagents were launched. Figshare data bytes were not downloaded, so no extraction, cleaning, local SHA-256 or redistributed subset is claimed.
