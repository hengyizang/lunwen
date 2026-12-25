# OmniMech 5K public release — candidate audit

Audit date: 2026-12-24 (Asia/Shanghai)
Status: candidate only; no formal P/D identifier assigned.

## Why this is a substantive update
The earlier review of arXiv:2608.05539 treated the benchmark artifacts as not yet publicly downloadable. The current author-linked Hugging Face release now exposes an "OmniMech — 5K Dataset and Evaluation Code" package. This is a material access correction, but it does not establish that the full 251K benchmark is released.

## Primary identity and dates
- Paper: Taiting Lu et al., "OmniMech: All-in-one Multimodal Mechanical Benchmark for 3D Reconstruction".
- arXiv:2608.05539v1; first submitted 2026-08-06 (UTC). DOI: 10.48550/arXiv.2608.05539.
- Dataset release currently described by the author-linked Hugging Face card as 5,000 CAD samples. The page does not expose a stable semantic release version/date in the visible card; record the exact repository commit/revision before any future reproducibility claim.
- Do not confuse the paper's 251K paired drawing/model benchmark claim with the currently visible 5K downloadable package.

## Accessible package and scale
Official dataset page: https://huggingface.co/datasets/OmniEDA/OmniMech
- 5,000 sample folders, identifiers 000001–005000.
- Total repository size reported by the page: 26.4 GB.
- Each sample may include native SolidWorks .sldprt, STEP B-rep, STL mesh, engineering drawing PDF and bitmap, 8-view and 20-view renderings (color/plain), single-view renderings, video, metadata, feature JSON and matching Python reconstruction script.
- Preview Parquet has one row per sample.
- The "all" split is explicitly the complete release, not a train/evaluation partition.
- Python reconstruction completeness: 1,871 full; 3,129 partial. "Full" is an exporter status, not a guarantee of successful execution or geometric equivalence.

## Actual AI experiments reported by the paper / author benchmark
The author benchmark page reports zero-shot CAD reconstruction results on N=5,000 for several model/input configurations, plus agentic results on N=2,000. Metrics include Chamfer distance, surface/volume IoU, F-score, surface and volume dimensional error, execution time, pass rate, token counts and CAD operations. The paper evaluates drawing-to-executable-CAD reconstruction and tool-assisted iterative refinement, not merely image classification.
- The author benchmark's currently displayed model table includes newer model labels than the original August paper. Treat these as a later benchmark-page update, not as the original arXiv v1 experimental cohort.
- The benchmark site currently reports GPT-5.5 fixed-eight-render agentic results on N=2,000: CD 2.92, SIoU 0.63, VIoU 0.82, F-score 0.77, pass rate 92.37%; adaptive-render result has pass rate 94.40% but different geometry metrics. These figures are site-reported and need a pinned benchmark revision and prompt/config record before exact reproduction.
- Current zero-shot table includes selected model comparisons on N=5,000; some strongest model rows are explicitly marked as first-200-sample evaluations. Do not compare those rows directly with full-N rows without preserving the dagger/sample-size distinction.

## License and provenance gate
- Hugging Face dataset card labels OmniEDA's released dataset materials MIT.
- The same card explicitly says separately identified third-party materials retain their original license terms.
- The paper's source models were collected from open-access repositories including GrabCAD, 3D ContentCentral and TraceParts. "Open access" is not equivalent to public-domain or blanket redistribution permission.
- Therefore MIT must not be applied indiscriminately to all source CAD assets. Review per-item provenance/metadata and original source terms before redistribution or bulk mirroring.
- Hugging Face requires the user to agree to share account information to access file contents. The repository is publicly listed, but file access is gated by this acknowledgement.

## Split, leakage and reproducibility risks
- The public card explicitly says the preview "all" split is not a train/test partition. No authoritative train/validation/test manifest was identified in the visible package description.
- Paper-level N=5,000 and agentic N=2,000 evaluations need exact sample IDs and prompt/configuration records to reproduce. Do not infer a random or disjoint split from the sample counts.
- Mechanical parts from public CAD repositories may have near-duplicates, families, revisions or shared templates. Random sample splitting could leak geometry families or source-repository fingerprints. Prefer source/project-family and geometry-family grouped holdouts; deduplicate by CAD topology/shape hashes and normalized drawing dimensions.
- Native SolidWorks conversion requires Windows, SolidWorks and pywin32; evaluation dependencies and CAD tooling are documented in the package.
- 3,129/5,000 samples have partial Python feature reconstruction coverage. This can bias executable-code metrics if failures are not stratified by completeness.
- The benchmark uses real-world drawings and editable CAD assets, but a successful script export is not proof of manufacturing validity or tolerance compliance.

## Disposition
Candidate-only. No formal P/D identifier and no core-index admission in this batch because the release is a 5K subset of the claimed 251K benchmark, the benchmark split is not established in the visible release, and per-asset third-party rights require review. Do not mirror the 26.4 GB package. No data extraction, cleaning or SHA-256 claim was made.

## Primary sources
1. arXiv paper and submission date: https://arxiv.org/abs/2608.05539
2. Author benchmark, current result tables: https://omnimech.dev/
3. Author-linked dataset card, package structure, scale, license and completeness: https://huggingface.co/datasets/OmniEDA/OmniMech
4. Microsoft Research author/institution record: https://www.microsoft.com/en-us/research/publication/omnimech-all-in-one-multimodal-mechanical-benchmark-for-3d-reconstruction/
