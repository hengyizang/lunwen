# Candidate: GenAI4SimPy on the Trier IoT-enriched smart-factory log

## Decision

**Recommend as a qualified high-value increment**, with a prominent “old data + new paper” label. The 2026 paper contains a concrete, measurable AI experiment and the exact source dataset remains openly accessible under CC BY 4.0. It is not a new dataset release, and it does not establish cross-factory generalization.

## Identity and date control

| Item | Verified identity | Public date/version | Notes |
|---|---|---|---|
| New study | *From Manufacturing Event Logs to Simulation: Enabling SMEs with Agentic AI for SimPy Simulation Generation*; arXiv `2611.27483v1` | submitted 2026-11-20 11:31:12 UTC | Paper self-identifies with WSC 2026; arXiv v1 timestamp is used rather than a future proceedings issue. No publisher DOI located. |
| Source data | *An IoT-Enriched Event Log for Process Mining in Smart Factories*; DOI `10.6084/m9.figshare.20130794.v6` | first online 2022-06-23; v6 2024-06-05 16:10:06 UTC | Pre-existing data, not a 2026 release. CC BY 4.0. |

## Actual AI experiment

The authors run a hierarchical multi-agent pipeline around a locally hosted, open-weight **Qwen 3.6 27B** model. Agents inspect raw manufacturing event logs, infer simulation structure and parameters, write executable SimPy code, and evaluate it. This is not a conceptual LLM proposal: generated programs are executed and compared with the source factory observations.

The study uses three temporally contiguous recording-day blocks from one physical Fischertechnik smart factory. All blocks share the same schema, nine workflow variants, 21 activities, and 15 resource entities.

| Block / recording day | Cases | Events | Failures | Ground-truth p90 wait | Simulation horizon |
|---|---:|---:|---:|---:|---:|
| A / 2021-07-06 | 18 | 576 | 7 | 139 s | 3,183 s |
| B / 2021-06-30 | 38 | 1,383 | 7 | 67 s | 5,944 s |
| C / 2021-07-01 | 37 | 1,137 | 5 | 62 s | 5,462 s |

After one human-in-the-loop pilot per block was used to fix context prompts, the authors performed **one autonomous end-to-end generation run per block** and evaluated each generated simulator with **30 stochastic replications**. Reported activity-duration MAPE is 5.1%–11.8% (mean 7.9%). Failure-rate intervals cover the observed value in all three blocks, while throughput coverage succeeds only for B and C. Block A overpredicts throughput by 500% (18 simulated completions versus 3 observed); Block C mean flow time is 38.7% low; only Block B covers both throughput and mean flow time. Block B still has 32.4% per-replication throughput error against a 5% target, and its variant JSD is 0.052 versus a 0.05 target. Wall-clock generation times are 109/118/145 minutes; emitted programs are 379/658/793 lines.

The manuscript reports BF16 inference requiring about 56 GB VRAM and contexts up to 120k tokens. It provides the pipeline/prompt architecture and generated-program evaluation procedure, but no evidence of repeated independent LLM generations.

## Data access, scale, and license

The official Figshare v6 record contains five files totaling **1,942,783,852 bytes**:

| Official file | Bytes | Official MD5 |
|---|---:|---|
| `LICENSE.txt` | 19,049 | `8ff88658cb98a717f8e36576bb447977` |
| `bpmn-models.zip` | 60,892 | `14700152b85d3050b26225c978df8071` |
| `Cleaned Event Log.zip` | 1,097,196,968 | `13a14516fc84f6265bd0626b69af5029` |
| `Data Quality Issues Event Log.zip` | 845,501,815 | `c8d65a1c74718770c1264b5e401116f1` |
| `README.md` | 5,128 | `d4ae745df90e9f9cf33523f71d29f1ef` |

License is **CC BY 4.0**, confirmed by the Figshare record, official README/license file, and the University of Trier page. The full official archive remains available at the source URL. Redistribution here is limited to official small documentation, metadata, a complete archive inventory, and one deterministic representative XES member with attribution.

## Extracted representative data and coverage

HTTP Range inspection of `Cleaned Event Log.zip` found **3,120 members**: 3,119 XES files and one directory entry. Their declared totals are 71,515,662,546 uncompressed bytes and 1,096,485,716 compressed bytes. `derived/clean_event_log_zip_inventory.csv` is the complete central-directory inventory, not a data-row sample.

The redistributed example is the smallest positive-size XES member, tie-broken lexically:

- archive path: `Cleaned Event Log/1e47d75e-def0-496e-9696-6682788be317.xes`
- 3,181 uncompressed bytes; 714 compressed bytes; ZIP CRC32 `386f24f6`
- SHA-256 `7c36259a1f150df337456d35ba16ac0a8d30af2d5f93647d17de948a80bb4a41`
- valid XML/XES containing one trace and one event: human workpiece review by resource `hw_1` at `2021-07-01T10:53:34.295000`

`extract_remote_zip_member.py` reproduces the API capture, ZIP64 central-directory audit, deterministic selection, decompression, CRC check, and local hashes without downloading or storing the full archive. A transient range-request failure may be retried because Figshare download redirects can expire.

## Split, experimental unit, and leakage audit

This is **not a conventional predictive train/test split**. Each recording-day block is both the evidence from which the agents infer parameters/logic and the reference against which its resulting simulator is checked. Therefore these results measure same-block reconstruction/fidelity, not held-out prediction.

Material validity risks:

- All blocks come from the same physical factory, schema, activity set, resource set, and workflow family; calendar-day separation does not establish factory-level independence.
- Only one autonomous LLM generation run per block is reported, so model-generation variance is unknown; the 30 replications measure simulator stochasticity, not LLM robustness.
- One human-in-the-loop pilot per block fixed the context prompt, introducing block-specific calibration before the autonomous run.
- Observation-window truncation can be mistaken for completed production, directly explaining severe throughput error.
- Evaluation agents use the same model family/contextual ecosystem as generation, leaving same-family evaluator bias possible.
- Cases/traces, events, recording-day blocks, LLM generations, and simulation replications are distinct units and must not be conflated. The effective independent factory count is one.

## Reproducibility assessment

**Partial but auditably useful.** Raw data, exact dataset version, license, block dates/counts, prompt/agent design, compute envelope, horizons, replication count, metrics, and many outputs are reported. Reproduction is constrained by the absence of repeated generation seeds/runs and by dependence on a specific large-model checkpoint/inference setup. Any index entry should avoid calling the three days a held-out benchmark.
