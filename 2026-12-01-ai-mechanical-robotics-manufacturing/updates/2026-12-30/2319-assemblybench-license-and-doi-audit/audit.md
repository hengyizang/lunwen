# AssemblyBench — 2026-12-30 audit (candidate; no P/D ID)

## Scope and disposition
A new primary-source review of *AssemblyBench: Physics-Aware Assembly of Complex Industrial Objects* (arXiv:2605.12845; CVPR 2026, pp. 17326–17335) and the MERL/Zenodo data release. This is a strong AI × mechanical assembly / CAD-to-robotic-assembly candidate, but it is **not promoted to the formal main list in this batch** because the publisher/author data landing page points to Zenodo DOI 10.5281/zenodo.19742724, while the discoverable matching Zenodo record is 10.5281/zenodo.19742725; the record description and file listing also disagree on archive size. Resolve the canonical DOI and file manifest before assigning permanent P/D identifiers or mirroring any subset.

## Paper and dates
- Title: AssemblyBench: Physics-Aware Assembly of Complex Industrial Objects.
- Authors: Danrui Li, Jiahao Zhang, Bernhard Egger, Moitreya Chatterjee, Suhas Lohit, Tim K. Marks, Anoop Cherian.
- First public arXiv version: 2026-05-13, arXiv:2605.12845.
- MERL technical report: TR2026-076, dated 2026-06-04.
- CVPR 2026 proceedings: pp. 17326–17335 (June 2026).
- Do not substitute conference month or Zenodo deposit date for the first-public arXiv date.

## Dataset
- 2,789 synthetic industrial assemblies; 18,687 parts; mean 6.7 parts/assembly, range 2–20.
- Official split in paper: 80/10/10. Zenodo record describes 2,231 train, 278 validation, 280 test.
- Modalities: stepwise diagram + text manual, 3D part meshes/point clouds, part order, and discretized 6-DoF assembly trajectories (T=12).
- Data release record found: Zenodo record 19742725, DOI 10.5281/zenodo.19742725; described as 2,789 assemblies and all train/validation/test data. Its description says 2.3 GB zipped / 4.6 GB extracted, while the Files panel lists AssemblyBench.zip at 4.3 GB (MD5 9b79eb2f87d0e9e6704ec97e81d2ecf6). Treat this discrepancy as unresolved; do not claim local verification.
- MERL's official downloads page instead links to https://doi.org/10.5281/zenodo.19742724. The 19742724 vs 19742725 discrepancy must be resolved with the publisher/record owner. Do not silently choose one.

## Actual AI experiments
AssemblyDyno is a supervised transformer pipeline:
- PointNet variant encodes 3D part point clouds.
- DINOv3 encodes difference images between successive manual diagrams.
- Qwen-3 embeddings encode text instructions.
- Hungarian matching predicts part order; transformer decoder predicts per-step SE(3) trajectories.
- The instruction-manual text generation pipeline used GPT-4.1 to name parts and generate stepwise text.
- Test split results (standard setting): Kendall's Tau 0.819; static pose part-assembly correctness 71.21%; static pose success 34.64%; simulator-executed PA 42.76%; simulator-executed SR 13.57%.
- Under GT part order, AssemblyDyno simulator-executed PA/SR are 70.15%/33.57%. This is an oracle-order diagnostic, not the end-to-end setting.
- Paper states the ManualPA baseline has about 3% simulator success versus about 33% for AssemblyDyno in the trajectory-feasibility comparison. The table gives 1.79% vs 13.57% in standard setting and 2.14% vs 33.57% in GT-order setting; quote table values with their setting rather than collapsing them.
- Physics execution uses Newton Physics; gravity is ignored, which limits physical realism. This is simulation feasibility, not real-robot assembly success.

## Split, leakage and reproducibility
- Split is by assembly object (2,231/278/280); no train/test overlap is reported at the assembly level.
- Potential lineage risk: source objects derive from Assemble-Them-All and include Fusion 360 Gallery assets. A split by assembled object does not by itself prove deduplication against upstream CAD models, near-duplicate assemblies, or reused part geometries across splits. A cross-source geometry/hash audit was not found.
- Text/diagram annotations are generated with GPT-4.1 from CAD-derived renderings; generated language may encode artifacts or systematic template cues.
- Model uses ground-truth part order for trajectory training; standard inference predicts order first, and order errors propagate. Keep GT-order results separate.
- The authors publish code, configuration and checkpoint instructions; MERL links to a dataset archive. A clean independent reproduction was not run in this audit.

## Licensing and redistribution
- Zenodo record 19742725 describes new annotations/modifications as CC BY-SA 4.0.
- The dataset extends Assemble-Them-All (original data MIT) and includes Fusion 360 Gallery-derived assets. Autodesk's Fusion 360 Gallery Dataset License restricts access/use to non-commercial research and imposes downstream conditions on redistributing portions or modified sets. The CC BY-SA label for new annotations must not be interpreted as overriding upstream asset terms.
- Do not upload a representative subset or raw CAD files to this repository until per-asset provenance and the applicable source licence are mapped. Keep official download links only.
- No data was downloaded, extracted, cleaned, hashed or mirrored in this run.

## Related candidate deduplication
- IMPACT is already tracked in the repository (P216/D230 and subsequent v1.1 updates); do not duplicate.
- SAGE-LabBench remains candidate-only: 2,000 real-robot demonstrations / 53.67 h and VLA/WAM experiments are documented, but no verified public raw archive and dataset-specific licence were found.
- FINEST remains candidate-only: the project/challenge site describes the 7,500-demo starter kit as coming soon; current code/docs do not establish a downloadable immutable demonstration archive.
- UnloadBench is already audited in prior repository PR #449; no duplicate.
- AIRoA-0/YUBI 16K has multiple existing audit PRs; no duplicate.

## Decision
Retain AssemblyBench as a high-priority candidate, not a formal main-list item, until (1) canonical Zenodo DOI is reconciled, (2) archive-size/file manifest is reconciled, and (3) the upstream Fusion 360 asset provenance is documented sufficiently to define what can lawfully be redistributed.
