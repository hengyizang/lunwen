# MachinePlan-10K availability audit — 2026-12-19

## Decision: exclude from the public-data main list for now

**Candidate:** *MachinePlan-10K: A BRep-Based Synthetic Dataset for Machining Process Planning with Tool-Aware Feature Sampling*  
**Paper:** arXiv:2612.25209, first posted 2026-10-15.  
**Dataset DOI:** 10.5281/zenodo.21653081.

### Verified claims
- The paper describes 10,000 unique, validated 2.5-axis CNC parts generated with Siemens Designcenter NX 2512.
- Each part is intended to include STEP/B-rep geometry, four CAD views, ordered CAM operations, tool assignments, intermediate workpiece (IPW) meshes, machining times, and tool paths.
- The paper documents deterministic per-part seeds (starting at 12345), NX Open/Python 3.12 generation, geometric feasibility checks, and NX CAM-based IPW simulation.
- Dimensions are in mm. It reports 58,086 total features and a mean of 9.17 operations per part.

### Material correction: data are not currently downloadable
The paper's arXiv abstract says the dataset is publicly available at the DOI. The Zenodo record currently marks the files **Embargoed**, reports **0 Bytes**, and says the files will be made public on **2026-08-13** (a date already passed at this audit date). No actual archive is available from the record in the current check. Therefore the paper's availability statement is not confirmed by the repository's current file state.

### AI-experiment qualification
The paper describes potential learning tasks (feature recognition, operation classification and sequencing, tool selection, machining-time estimation, IPW prediction, toolpath generation). It mentions a hackathon use case, but this audit did not verify a published, reproducible model comparison with named model configurations, fixed evaluation split, and quantitative benchmark results. The dataset therefore does not yet satisfy the project's main-list requirement for a verifiable AI experiment.

### License and redistribution
The Zenodo record currently exposes no downloadable data files and no independently verifiable license for the binary package. Do not mirror or redistribute anything until the record is unembargoed and the actual file-level license and third-party NX assets are checked.

### Re-entry conditions
1. Zenodo serves the actual files and their checksums.
2. A clear dataset license is visible on the record and compatible with the intended reuse.
3. A paper or official benchmark report publishes a named AI baseline, task-specific metrics, and reproducible split/protocol.
4. Train/test partitioning is grouped by unique part/seed or geometry family, not by derived views or per-operation artifacts from the same part.

This is an availability/qualification correction only. No D-number or P-number is assigned; no dataset was downloaded, extracted, or redistributed, and no local checksum is claimed.
