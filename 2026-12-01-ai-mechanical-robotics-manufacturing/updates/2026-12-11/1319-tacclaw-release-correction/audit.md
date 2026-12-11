# TacClaw-Infinity / Daimon-Infinity release-state correction

- Audit date: 2026-12-11 13:19 Asia/Shanghai
- Existing identifiers retained: P217 / D231. This is a substantive release-state correction, not a duplicate record.

## Evidence and chronology

1. The data card records an initial Daimon-Infinity release on 2026-04-15 and says the first 1,000 hours were released. It separately reports statistics based on approximately 1,209 hours. These are not the same as the paper's complete project headline of 10,000+ hours, 1M+ episodes and 1B+ frames.
2. The paper arXiv:2610.20320 v1 first appeared 2026-10-14. It describes the larger project corpus and provides the model evaluations; do not backdate the dataset to the paper date.
3. On 2026-12-11, the Hugging Face dataset card reports 38.9 TB and 4,929 viewer rows. The ModelScope official portal reports 38.88 TB, is marked Gated, and its page reports an update on 2026-10-30. Neither page exposes a semantic dataset version or a stable immutable revision in the evidence inspected this run.
4. The dataset license is CC BY-NC-SA 4.0. This permits only uses consistent with the non-commercial/share-alike conditions; do not redistribute commercial derivatives or imply the license is CC BY.

## Actual AI experiments in the paper

- Policies: π0.5 and StarVLA; trained on 1,600 episodes per task, 5 epochs, batch size 64; π0.5 used 8 A100 GPUs and StarVLA 4 A100 GPUs.
- Real-robot transfer: cup stacking, bottle sorting and vase wiping across Tianji, RealMan and DM-Sparky; 50 trials per task. Mean success: π0.5 50.0% without tactile vs 74.0% with tactile; StarVLA 46.0% vs 72.7%.
- Contact-phase segmentation: manually annotated benchmark of 137 demonstrations; 15 held-out bimanual demonstrations become 30 per-arm test sequences. Proposed method F1@25 63.9±0.7, edit 67.3±2.0, frame accuracy 70.4±0.9 and contact F1@25 54.3±0.6 over three seeds.
- Haptic interface user study: 9 participants; first-perceived-contact threshold 11.6±3.3 gf for TacClaw vs 49.8±12.0 gf for UMI and 204.0±58.2 gf for finger-loop interface.

## Reproducibility and leakage cautions

- The paper's 10,000+ hours / 1M+ episodes / 1B+ frames describe the complete project, not the verified publicly accessible subset. The platform's 4,929 viewer rows are not episode count; 38.9 TB is platform-reported total size, not an independently verified downloadable byte count.
- The official HF card describes Parquet, MP4/MOV, audio and metadata; state is 114-D, action 111-D (configuration dependent), tactile video uses uint16, and 9930 is an invalid/inactive placeholder that must be masked. Align using episode_index + frame_index at 30 FPS as documented.
- No complete immutable train/validation/test manifest was verified. For independent evaluation, split by episode and additionally collector, physical site, task family and object; never randomly split frames from one demonstration.
- Full HF/ModelScope access and exact file coverage were not independently downloaded in this run. No data was mirrored, extracted or cleaned; no SHA-256 was computed.
- Model weights/code exact commit and all random seeds were not fully verified.

## Primary sources

- Paper / PDF: https://arxiv.org/abs/2610.20320 ; https://tacclaw-infinity.github.io/assets/paper.pdf
- Author project page: https://tacclaw-infinity.github.io/
- Official Hugging Face dataset: https://huggingface.co/datasets/daimonrobotics/Daimon-Infinity
- Official ModelScope dataset: https://modelscope.cn/datasets/daimonrobotics/Daimon-Infinity/

## Disposition

Update P217 and D231 in place. Do not assign new IDs. Do not mirror the dataset: 38.9 TB is not practical for this run, the portal is access-gated in at least one official host, and the license is non-commercial/share-alike.