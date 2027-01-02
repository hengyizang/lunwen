# TOWER audit — primary source register

Audit time: 2027-01-02 15:19 Asia/Shanghai.

1. **Original paper / first-public date / experimental protocol**
   - arXiv record: https://arxiv.org/abs/2612.47800
   - Full paper text: https://arxiv.org/html/2612.47800
   - First submitted 2026-12-30; v1. Paper reports ICLR 2027 acceptance; no DOI verified.
   - Supports task families, 12 configurations, 12,000 paper training demonstrations (6,000 real + 6,000 sim), four policies, 960 human-scored evaluations, Real2Sim calibration, LHPR/ODR and cross-domain results.

2. **Official dataset card and v2.0.0 file/schema/provenance details**
   - Hugging Face dataset: https://huggingface.co/datasets/tower-benchmark/TOWER-SimData
   - Reviewed immutable v2 revision: https://huggingface.co/datasets/tower-benchmark/TOWER-SimData/tree/3c38340e3efbf0bc1858731487e99d59301fdcca
   - Dataset card states 600 simulation episodes, 12 configurations × 50, 1,659,079 frames, 129.93 GiB, CC BY 4.0, HDF5 fields/units, checksum manifest, no real demonstrations, no new public train/test split, and unresolved source-selection/target-alignment items.
   - HF dataset commit history: https://huggingface.co/datasets/tower-benchmark/TOWER-SimData/commits/main
   - History shows v2 paper-aligned release preparation on 2026-11-19; later 2026-12-31 commits update paper/citation metadata.

3. **Official benchmark/runtime documentation**
   - Project and benchmark overview: https://tower-benchmark.com/
   - Public code/docs landing page: https://github.com/tower-benchmark/TOWER
   - Runtime README describes public benchmark revision 2026.11.1, tower-scene-v2, Isaac Sim 6.1, XPolicyLab tower-1.0.3, separate code/assets licensing and the fact that paper SIM results used a different evaluation harness.
   - Code is not used as a source for the research selection or paper claims; it is referenced only for reproducibility/runtime boundaries.

4. **Other candidates checked but not duplicated**
   - FINEST paper: https://arxiv.org/abs/2612.04960
   - FINEST current challenge status: https://awilekong.github.io/FINEST-Challenge/
   - AIRoA official release: https://airoa.org/updates/20261214/925/
   - Bench2Dex official project page: https://bench2dex.github.io/
