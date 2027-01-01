# AssemblyBench / AssemblyDyno audit — 2027-01-01 22:38 Asia/Shanghai

## Decision
Qualifying new paper + public dataset. Assign P267 / D477. Do not mirror the 4.3 GB archive in this batch: upstream Fusion 360 Gallery assets retain their own license and need per-asset provenance review. The released annotations/modifications are CC BY-SA 4.0. Treat this as a mixed-provenance dataset, not blanket permission to redistribute every inherited CAD asset.

## Paper chronology and identity
- Danrui Li, Jiahao Zhang, Bernhard Egger, Moitreya Chatterjee, Suhas Lohit, Tim K. Marks, Anoop Cherian.
- *AssemblyBench: Physics-Aware Assembly of Complex Industrial Objects*.
- arXiv:2605.12845 v1 first submitted 2026-05-13; CVPR 2026 proceedings, June 2026, pp. 17326–17335. Do not confuse the arXiv date, conference publication, and data release.
- arXiv DOI: 10.48550/arXiv.2605.12845.
- Dataset Zenodo record: 10.5281/zenodo.19742725, v1, published 2026-04-24.
- Important identifier discrepancy: MERL download page links 10.5281/zenodo.19742724, while the accessible Zenodo record, its DOI field and dataset citation show 10.5281/zenodo.19742725. Use the accessible record 19742725 provisionally; report 19742724 as unresolved publisher-page typo/alternate identifier, not as a second dataset.

## Dataset scope and units
- 2,789 assemblies; train 2,231, validation 278, test 280.
- Each assembly has 2–20 parts, mean 6.7.
- Synthetic industrial assemblies, multimodal step manuals (diagrams + text), CAD parts/point clouds, assembly order and 6-DoF trajectories.
- Zenodo metadata summary says 2.3 GB zipped / 4.6 GB extracted, but file listing reports AssemblyBench.zip 4.3 GB and MD5 9b79eb2f87d0e9e6704ec97e81d2ecf6. Preserve this discrepancy; do not invent a corrected byte size.
- Version v1; Zenodo created/modified 2026-04-24. No later version shown in the record inspected.

## License and provenance
- Zenodo Rights: CC BY-SA 4.0 for new annotations and modifications.
- Original Assemble-Them-All data remains MIT.
- The upstream Assemble-Them-All dataset uses Fusion 360 Gallery Dataset assets; its license must be checked for the inherited CAD assets. Do not assume CC BY-SA or MIT supersedes upstream asset restrictions.
- MERL code repository license is AGPL-3.0-or-later (separate from dataset license), with explicitly listed third-party components under their own licenses.
- No raw archive redistributed; the archive is large and mixed provenance.

## AI method and reported evaluation
- AssemblyDyno: transformer-based joint assembly-order and 6-DoF part-motion trajectory prediction. PointNet-style point-cloud encoder; manual diagram/text embeddings; soft attention / matching between instructions and parts; transformer decoder and pose head; supervised trajectory learning with Chamfer, translation, rotation and trajectory-smoothing losses.
- Baseline: Manual-PA. Baseline does not predict full trajectories; authors construct a heuristic outward-translation path from predicted final pose, then reverse it for assembly. This is an important comparison limitation.
- Test split Table 4: AssemblyDyno final-pose PA 79.69%, SR 44.29%; physics-simulator assembly PA 70.15%, SR 33.57%. Manual-PA final-pose PA 70.04%, SR 33.57%; simulator PA 23.24%, SR 1.79%.
- Standard-setting Table 3 simulator PA by trajectory: overall 42.9 vs 23.2; rotational 30.6 vs 5.6; insertion 48.8 vs 26.7; insert+rotate 14.3 vs 0.0 (AssemblyDyno vs Manual-PA). GT-order setting overall simulator PA 70.1 vs 31.3.
- The abstract's “about 33% vs about 3%” refers to simulator success rate with diagram+text and trajectory smoothing; distinguish this SR from PA and from final-pose metrics.
- Training: supervised; training code, configs and pretrained checkpoint are published. Inference commands and simulator evaluation are documented in official repository. No claim of real-robot validation: all physics feasibility evidence is simulation.

## Leakage / generalization audit
- Official train/val/test split is assembly-level (2,231/278/280), which is better than splitting parts/frames. Still inspect CAD source lineage and near-duplicate assemblies across splits before claiming unseen-design generalization.
- The dataset is built from Assemble-Them-All and Fusion 360 Gallery CAD assets; inherited CAD variants or shared component geometry may cross splits. Deduplicate by source assembly/component geometry hash if doing stricter generalization.
- Ground-truth order is used in the trajectory-prediction stage in one setting; report the separate GT-order condition, not as end-to-end order+trajectory performance.
- Simulator success is not physical robot execution or real manufacturing validation.
- The paper's VLM-generated manual text is synthetic/automatically generated; text may encode source CAD labels and is not equivalent to independently authored work instructions.

## Reproducibility
- Official MERL release provides dataset, Python implementation, data-generation code, training and physics-based evaluation.
- Code: https://github.com/merlresearch/AssemblyBench
- Data: https://doi.org/10.5281/zenodo.19742725
- Paper: https://arxiv.org/abs/2605.12845
- No dataset binaries downloaded in this batch; therefore no locally computed SHA-256 or extracted subset is claimed. Zenodo's published MD5 is recorded above only as provider metadata.

## Related candidate not promoted
OmniCAD (arXiv:2608.22637, 2026-08-23) claims 25k assemblies, 300k component instances, 196k unique component-library parts and 289k mate relations, with VLM evaluation. Its Hugging Face card currently says files have not yet been uploaded and only an upcoming release is planned. Therefore it is not a qualifying accessible raw dataset yet; no P/D ID assigned.

## Sources
1. arXiv full text and appendix: https://arxiv.org/abs/2605.12845
2. MERL official data/software page: https://merl.com/research/downloads/AssemblyBench
3. Zenodo dataset record v1: https://zenodo.org/records/19742725
4. MERL publication page: https://www.merl.com/publications/TR2026-076
5. Official code and reproducibility instructions: https://github.com/merlresearch/AssemblyBench
6. OmniCAD paper: https://arxiv.org/abs/2608.22637
7. OmniCAD official HF card (release status): https://huggingface.co/datasets/OmniEDA/OmniCAD
