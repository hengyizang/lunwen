# AI × Mechanical Engineering — 2026-12-23 02:19 (Shanghai)

## Scope
Fresh public-source screening of mechanical engineering AI research, emphasizing finite-element surrogates, composites, metamaterials and structural mechanics. GitHub/local materials were not used to select or substantiate research candidates.

## Outcome
No item passed every mandatory main-catalog gate in this run. This batch therefore records candidates and exclusion reasons only; it does not allocate P/D identifiers, modify the core index, or mirror raw data.

## Highest-value candidates

1. **Grover (2026), glass/epoxy microstructure-informed vibration surrogates.** Mendeley Data V1, published 2026-12-11, DOI [10.17632/h9kzj9k32w.1](https://doi.org/10.17632/h9kzj9k32w.1), CC BY 4.0. The official record describes FE homogenisation, CNN and U-Net surrogates, laminated-plate vibration modelling and Monte Carlo natural-frequency analysis. It exposes `code.zip` (3.74 MB) and `data.zip` (975 MB), with HDF5 data and trained models. The README in the code archive is stated to contain rerun instructions. **Not promoted to the main list:** the paired paper's full bibliographic record, model metrics, sample counts/units, exact split and leakage controls were not independently verified from a publisher/author full-text source in this run. The data record alone does not establish a reproducible held-out AI experiment. No files downloaded or checksummed.

2. **An et al. (2026), Agentic Discovery of Mechanical Metamaterials via Symmetry-aware Spline Representations.** arXiv:2612.03403v1, first submitted 2026-12-02; arXiv DOI [10.48550/arXiv.2612.03403](https://doi.org/10.48550/arXiv.2612.03403). An AI agent selects structural retrieval, B-spline coefficient perturbation or topology optimisation, then validates candidates by finite-element homogenisation. The paper reports 868,348 screened unit-cell records in the initial atlas and 13,592 agent-added validated records. It spans all 17 2-D crystallographic plane groups. Component-level feedback reduced displacement NRMSE from 15.59% to 8.96% (301 beam-midline sample points); this is an FE-driven design demonstration, not a conventional held-out predictive benchmark. **Not promoted:** the full structured atlas/data download and an explicit reuse licence were not verified; the arXiv supplementary material describes an interactive atlas and supporting data, but a public, versioned data package with clear redistribution terms was not established. The authors themselves state that experimental characterisation and quantitative benchmarking of autonomous exploration remain future work.

3. **Cram et al. (2026), transfer learning on vehicle FE vibroacoustic frequency-domain data.** Engineering Applications of Artificial Intelligence 186, article 116546, DOI [10.1016/j.engappai.2026.116546](https://doi.org/10.1016/j.engappai.2026.116546), institution record says published 2026-12-15. A neural-network surrogate is pretrained on vehicle A and transferred to vehicle B using fewer target-vehicle simulations. **Not promoted:** evidence describes real production FE simulation data, but no accessible original data package, version, sample scale, explicit licence, split manifest or detailed quantitative metric table was verified. This is a useful study lead, not an open-data main-list item.

4. **Dick et al. (2026), decomposition-based robust PINNs for nearly incompressible linear elasticity.** SIAM Journal on Scientific Computing 48(6), DOI [10.1137/25M1817601](https://doi.org/10.1137/25M1817601); publisher says first published online 2026-11-13. The publisher reports forward and inverse numerical experiments across constant, variable and parametric Lamé coefficients, and a SIAM reproducibility badge. Code/data are available as a 733 KB supplementary ZIP and linked repository. **Not promoted:** the supplementary computational artefact is not a separately versioned raw dataset with an explicit redistribution licence; the current public summary does not give a sufficiently detailed experiment-unit/split manifest for the requested dataset catalogue.

## Data handling
- No source archive was downloaded, extracted, cleaned or redistributed.
- No SHA-256 was computed; no checksum is claimed.
- The 975 MB Mendeley HDF5 archive was deliberately not downloaded because this run could not first verify the associated paper's experiment table and split protocol.
- Dataset licences are not inferred from article licences. Mendeley V1 explicitly declares CC BY 4.0; the metamaterial supplementary data and SIAM artefact do not have a verified standalone data licence in the sources inspected.

## Index decision
No core-index or CSV change. No P/D identifiers assigned. Revisit the Grover dataset when the corresponding full paper and split/metric details are discoverable; revisit the metamaterial atlas when the authors provide a versioned downloadable archive and explicit data terms.
