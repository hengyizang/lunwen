# OmniCAD release and licensing audit — 2026-12-30 20:19 Asia/Shanghai

## Finding
OmniCAD (arXiv:2608.22637v1, first posted 2026-08-23) is a high-value mechanical-assembly reasoning benchmark, but it is **not currently a downloadable full dataset** according to the live Hugging Face dataset card checked on 2026-12-30. The card says the repository is initialized for the upcoming release and that dataset files have not yet been uploaded; counts, splits, schema and evaluation instructions are to be added with the release.

## Research evidence
- 25,000 industrial CAD assemblies; approximately 12 component instances per assembly.
- 300,000 component instances, 196,000 unique component-library parts and 289,000 mate relations.
- Native SolidWorks assembly/part files, STEP B-Rep, OBJ meshes, 8-view renders, component 6-DoF poses and mate graphs are described in the paper.
- Tasks: component identification and pose reasoning; mate-graph recovery; agentic constraint-aware assembly refinement.
- Evaluation includes ID-NR/ID-R, Pos@10mm, Rot@10°, Chamfer distance, PA, PairF1, TypeAcc, graph similarity, collision-free rate, runtime and parseable-output rate.
- One-shot and agentic studies evaluate nine LMMs. Example: under the ColorView one-shot setting, best reported Pos@10 is 27.9%; the paper notes repeated-part identification is much harder (average ID-NR 95.1% vs ID-R 26.4%). Agentic conflict/visual feedback improves some metrics but best conflict-free rate is 43.8%, leaving substantial physical-validity failures.
- No train/validation/test split or episode-level held-out protocol was found in the accessible paper text. Do not infer one.

## Release and rights correction
The Hugging Face dataset card displays an MIT badge, and a repository LICENSE.md is an MIT text. However, a separate OmniEDA Dataset License v1.0 (dated 2026-11-08) surfaced in the repository's indexed public material and expressly limits dataset use to non-commercial research, prohibits mirroring the complete unmodified dataset, and preserves third-party terms. The repository must therefore not be described as unconditionally MIT-licensed for all dataset contents. The public card also states that data files have not yet been uploaded. Until maintainers reconcile the conflicting license signals and publish actual files plus immutable revision/file manifest, treat the full dataset as unavailable and do not mirror it. Third-party CAD sources (GrabCAD, 3D ContentCentral, TraceParts, etc.) retain their own terms.

## Reproducibility / leakage cautions
- Benchmark source CAD is collected from public CAD repositories; possible model pretraining exposure and licensing heterogeneity must be considered.
- No public split manifest was available at this check.
- Repeated component instances share library geometry but retain distinct instance IDs and poses; evaluation must preserve instance identity.
- Do not equate reported API success/parseability with assembly correctness.
- Full benchmark is described as 25K assemblies; this is not a verified downloadable file count.

## Decision
Record as a strong research candidate, **not a fully open/reproducible master-list dataset yet**. Keep official links only. No data downloaded, extracted, redistributed or hashed in this run.

## Sources checked
- Paper: https://arxiv.org/abs/2608.22637
- Full paper HTML: https://arxiv.org/html/2608.22637v1
- Official project: https://www.omnieda.com/omnicad/
- HF dataset card: https://huggingface.co/datasets/OmniEDA/OmniCAD
- HF license file: https://huggingface.co/datasets/OmniEDA/OmniCAD/blob/main/LICENSE.md
