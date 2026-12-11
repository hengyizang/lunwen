# P251 / D464 TacVerse benchmark protocol audit — 2026-12-11 15:19

## Decision
This is a substantive correction/enrichment of existing P251/D464, not a new paper or dataset. Preserve identifiers; do not duplicate.

## Primary publication
- Title: TacVerse: A Multisensor Dataset and Benchmark for Cross-Sensor Vision-Based Tactile Perception
- Authors: Lan Wei et al.
- DOI: 10.1002/adrr.70169
- Wiley first published: 2026-09-25 (Early View).
- arXiv v1 first public date: 2026-06-24 (2606.25877).
- Publisher full text: https://advanced.onlinelibrary.wiley.com/doi/10.1002/adrr.70169

## Dataset and access
Official HF: https://huggingface.co/datasets/Lan-2025/Tactile
- 106,800 labelled tactile images from seven VBTS:
  - GelSightNoMarker 16,917
  - GelSightMarker 15,487
  - MagicGripper 16,892
  - MagicTac 12,496
  - TacTip 11,000
  - ViTac 11,000
  - ViTacTip 23,008
- Task subsets: shape 30,094; grating 40,509; force 36,197.
- HF page reports 24.7 GB and repository metadata license cc-by-4.0.
- File access requires login and agreement to share HF account information. The page does not expose an immutable dataset revision in the inspected view.
- No files were downloaded in this run; no extraction, cleaning, mirror, or local SHA-256 was performed.

## AI experiments
Tasks:
1. 9-way shape classification.
2. 30-way grating classification.
3. Three-axis force regression using a six-axis force/torque transducer for ground truth.

Transfer protocols:
- Within-sensor training/testing.
- Zero-shot source-to-target sensor transfer.
- Few-shot target adaptation for force regression only, using 0.5%, 1%, 2.5%, 5%, 10% of target training samples.

Models and reproducibility:
- Controlled transfer study uses a common ViT backbone with ImageNet initialization.
- Representation comparison: ResNet-18, randomly initialized ViT, ImageNet-pretrained ViT, and TacVerse MAE-pretrained ViT.
- MAE pretraining: 200 epochs, AdamW, batch 256, initial LR 1.5e-4, weight decay 0.05, mask ratio 0.5.
- Downstream: up to 30 epochs, AdamW, batch 128, LR 1e-4, weight decay 1e-4, cosine decay/warmup, gradient clipping 1.0, early-stop patience 10.
- Fixed random seed 42; 4×NVIDIA H200.

## Split/leakage audit
- SSIM >= 0.99 near-duplicate temporal frames removed before partitioning.
- Shape: samples from one contact trial grouped; trials ordered by acquisition time and divided into contiguous 60/20/20 train/validation/test blocks. No trial crosses partitions.
- Grating and force: complete trial/trajectory is the split unit; chronological 60/20/20 partition. No trial/trajectory crosses partitions.
- MAE pretraining uses only training partitions; validation and test images are excluded.
- This is materially stronger than frame-random splitting and should be preserved in future reproductions.
- Remaining limits: one fixed seed is reported; grating/force use fixed-source transfer protocols; controlled laboratory contacts do not establish dynamic manipulation or field deployment generalization.

## Results worth retaining
- Grating, GelSightMarker source: within-sensor accuracy 0.903; zero-shot target MagicGripper 0.054, ViTacTip 0.041.
- Force, GelSightNoMarker source: within-sensor RMSE 0.186, R² 0.590; target MagicGripper R² -6.046, ViTacTip -9.058.
- MAE initialization yields the lowest force RMSE across the four sensors shown in the representation study; it is not uniformly best on every shape sensor/task.

## License boundary
The HF dataset repository metadata states CC BY 4.0. The publisher article page itself does not display a separate dataset license in the inspected lines. Attribute the dataset license to the HF repository metadata, not to the Wiley article. The gated access condition remains operationally relevant. Verify per-file notices and upstream third-party sensor assets before redistributing any extracted subset.

## Sources
See sources.md.