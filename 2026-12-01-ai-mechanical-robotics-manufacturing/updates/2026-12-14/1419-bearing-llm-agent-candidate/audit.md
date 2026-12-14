# Candidate audit — Rule-verified LLM agents for bearing fault diagnosis

**Disposition: candidate only; no P/D identifier assigned in this batch.**

## Paper and chronology
- Md Mohsin Uddin Fahim, Md Abubakar Siddique, Sonia M. Pol, Amit J. Lopes, “Bearing Fault Diagnosis with Tool-Augmented LLM Agents: A Rule-Verified Multi-Agent System for Collaborative Manufacturing”.
- Publisher publication date: 2026-11-23 (MDPI *Information* 17(12), 1197).
- Journal DOI: https://doi.org/10.3390/info17121197
- Open-access article licence: CC BY. This is the paper licence, not automatically the licence of the Zenodo package or upstream vibration recordings.

## Actual AI experiment
- Frozen evaluation: 360 one-second test cases derived from 33 bearings in the Paderborn and XJTU-SY datasets.
- Whole-bearing split; test groups include seen conditions, unseen speed, real damage, and another test rig. The authors explicitly warn that the effective sample size is closer to the bearing count (18 in E1, 33 overall) than to 360 correlated windows.
- LLM backbones: Qwen3-8B, Qwen3-14B, Granite 3.3 8B Instruct; 4-bit NF4, greedy decoding, one NVIDIA A100 40GB. Qwen3-8B ran all 360 cases; ablations and other backbones used a fixed 120-case subset.
- Main MAS location accuracy 0.673, effectively matching the classical peak matcher and rules-only pipeline (0.664); a post-hoc single agent under the same rules reached 0.655. LLM baselines without the deterministic rules were more than 30 percentage points worse.
- Important negative finding: 79% of MAS reports contained at least one statement contradicted by tool outputs, even though 95–100% of quoted numeric values were correct; self-reported confidence had AUROC 0.53 for error detection.
- Thus the paper's main contribution is rule-governed, tool-grounded reporting and a careful evaluation, not evidence that adding multiple LLM agents improves diagnostic accuracy.

## Data, version and licence boundary
- Primary upstream recordings: Paderborn Bearing Data Center and XJTU-SY run-to-failure bearing data, accessed under each provider's own terms.
- The authors release code, frozen prompts, case manifest, bearing-level split, run logs and analysis results at Zenodo DOI https://doi.org/10.5281/zenodo.24069799 (version 1.3, the archive revision used for the paper); earlier archive DOI https://doi.org/10.5281/zenodo.23546894.
- The Zenodo record's exact file inventory, byte size and record-level licence could not be independently verified in this run. Do not infer CC BY for that archive from the article's CC BY licence. This missing licence verification blocks formal dataset admission and redistribution.
- Reproduction environment stated by authors: Python 3; PyTorch >=2.2, Transformers >=4.51, Accelerate >=0.30, bitsandbytes >=0.43, scikit-learn >=1.4, statsmodels >=0.14, pandas >=2.1, NumPy >=1.26, SciPy >=1.11, Matplotlib >=3.8. Exact environment is said to be in the Zenodo archive.

## Protocol caveats
- Case = one-second window plus bearing geometry, speed, load and sampling rate; do not count 360 cases as independent machines.
- Whole-bearing isolation is a strong leakage control, but XJTU-SY stage labels are threshold-derived and fault-location labels assume the terminally observed damage was present from the first-predicting time.
- Greedy decoding means each configuration was run once, not multiple stochastic seeds.
- Granite MAS was rerun after a parser correction (v1.2), and the single-agent-under-rules comparator was added post hoc (v1.3); authors mark these comparisons exploratory.
- The 79% contradicted-report finding should be retained prominently; numeric grounding is not equivalent to semantic correctness.

## Admission decision
Keep as a high-priority candidate until the Zenodo v1.3 record's licence and file manifest are verified. Do not mirror the upstream vibration recordings or Zenodo files in the absence of confirmed rights. No raw files were downloaded, extracted or hashed in this run.
