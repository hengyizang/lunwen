# FactoryBench canonical release reconciliation — 2027-01-02 01:19 CST

## Why this addendum exists
This is a source-side correction to the existing FactoryBench candidate audit (PR #390), not a new benchmark and not a new P/D record. The current public Hugging Face namespace `FactoryBench/FactoryBench` and the separate `Forgis/FactoryBench` mirror expose different licence metadata. They must not be conflated.

## Canonical namespace snapshot checked on 2027-01-02
- Dataset: https://huggingface.co/datasets/FactoryBench/FactoryBench
- Current dataset card declares **CC BY 4.0** in both the Hub metadata and README.
- Current README describes **69,691 Q&A items**, a 3,000-item FactoryBench-Lite subset, and a **single undivided public pool** (no public train/validation/test split).
- Per-level totals: L1 15,321; L2 40,226; L3 2,939; L4 11,205; total 69,691.
- Current README says underlying FactoryWave metadata has 9,728 episodes, including KUKA KR10 (~83 Hz, 1,428 episodes), UR3 ~125 Hz (3,076), UR3 10 Hz (3,984, disjoint from the ~125 Hz subset), and UR screwdriver ~125 Hz (1,240).
- HF viewer currently fails dataset conversion because of a schema mismatch in nested provenance fields; the JSONL and Parquet source files remain listed, but the viewer error should not be mistaken for proof that source files are unavailable.

## Distinct mirror
- Dataset: https://huggingface.co/datasets/Forgis/FactoryBench
- This separate namespace currently declares **CC BY-NC 4.0**, while its README/history also reflects the 69,691-item flattened release.
- Do not infer that the separate mirror's non-commercial restriction applies to the canonical FactoryBench namespace; equally, do not infer that the canonical namespace's CC BY 4.0 authorizes redistribution of the Forgis mirror.
- The canonical namespace's commit history records an explicit 2026-07-26 switch to CC BY 4.0 and a 2026-07-27 README correction to match frontmatter. An earlier 2026-06-04 commit switched to CC BY-NC 4.0. Current main is CC BY 4.0.

## Paper and benchmark evidence
- Paper: Yanis Merzouki et al., *FactoryBench: Evaluating Industrial Machine Understanding*, arXiv:2605.07675; first submitted 2026-05-08; v2 revised 2026-10-08.
- Six-model zero-shot comparison covers Claude Sonnet 4.6, GPT-5.1, DeepSeek V3.2, Mistral Large 3, Qwen3-235B, and Qwen3-4B; L1 state, L2 intervention, L3 counterfactual, L4 decision.
- Reported chance-corrected results show no model exceeds 50% on structured levels or 18% on decision-making. LLM-as-judge is used for free-form L4; it is not equivalent to deterministic scoring.
- The current 69,691-item pool is not a public held-out test set. Do not treat the HF default split name `train` as a semantic training split or use this pool as an uncontaminated benchmark test set. The paper describes a private 15% contamination-check slice, not a publicly reproducible split.

## Integrity / reuse guidance
- Preserve the existing P/D and candidate status from PR #390; no new identifier assigned.
- Record canonical dataset licence as CC BY 4.0 only for the FactoryBench/FactoryBench namespace at the current revision. Record Forgis/FactoryBench separately as CC BY-NC 4.0.
- No raw files were downloaded, copied, transformed, or checksummed in this run. No local SHA-256 is claimed.
- No core index changed; this addendum is for the update log and reviewer reconciliation.
