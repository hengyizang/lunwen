# FactoryBench — candidate audit (2026-12-26 03:19 Asia/Shanghai)

## Decision
Candidate audit only; no new P/D identifier and no core-index change. FactoryBench is a substantive industrial-robot machine-understanding benchmark with actual zero-shot model evaluation and a public data release, but it is not a newly released underlying telemetry corpus: FactoryWave is separately described in FactoryNet. Do not duplicate FactoryNet's dataset record.

## Paper identity and dates
- Yanis Merzouki et al., “FactoryBench: Evaluating Industrial Machine Understanding”.
- arXiv:2605.07675.
- v1 first submitted 2026-05-08; v2 revised 2026-10-08. The v2 is the appropriate current paper snapshot located in this audit.
- Oral at PUDM @ NeurIPS 2026 (per authors' project page).
- No journal DOI found; arXiv DOI: 10.48550/arXiv.2605.07675.
- Full text: https://arxiv.org/abs/2605.07675
- Author project page: https://www.forgis.com/papers/factorybench
- Dataset: https://huggingface.co/datasets/FactoryBench/FactoryBench

## Actual AI experiments
- Zero-shot panel: Claude Sonnet 4.6, GPT-5.1, DeepSeek V3.2, Mistral Large 3, Qwen3-235B, Qwen3-4B; pinned provider/model snapshots are stated in paper.
- Additional time-series baselines: Chronos-Bolt and TimesFM-2.5 on numeric templates; simple linear/random baseline.
- Evaluation uses balanced FactoryBench-Lite (3,000 items), with chance-corrected scores on L1–L3 and a separate 0/0.5/1 rubric on L4. Do not compare L4 raw scores directly to L1–L3 chance-corrected scores.
- L1: only Claude (+11.8 percentage points) and Mistral (+5.9) exceed empirical baseline (+4.3); four of six fail to clear it.
- L2/L3: Claude leads at +14.6/+45.7; GPT-5.1 +6.9/+27.5; strongest open-weight model Qwen3-235B +4.9/+20.6 on L2/L3.
- L4: GPT-5.1 leads at 21.5%; remaining models 5.6–19.9%. Claude falls to 15.9%.
- Tool-augmented GPT-5.1 agent is statistically level with zero-shot GPT-5.1 (-2.9 pp, CI [-7.4,+1.6]); numerical sandbox helps some L1 templates (~+20 pp) but delegated forecasting harms some L3 templates (-10.5 pp).
- The paper also reports expert checks: 60-item scored human sample (near ceiling L1/L2, weaker L3), 102 audited solution items, and blind re-solving of 20 L1–L2 items with 19 reproduced.

## Data, dates, scale, licence
- FactoryWave is separately published within FactoryNet; FactoryBench uses 8,983 FactoryWave episodes plus AURSAD (4,094 episodes) and voraus-AD (2,122 episodes), total source episodes about 15,199 before QA expansion.
- FactoryWave: two physical robots, UR3 at 125 Hz and KUKA KR10 at 83 Hz; >100 channels; pick-and-place, screwing, peg-in-hole; 27 injected fault types. AURSAD and voraus-AD are older external datasets (2021 and 2024), not new 2026 data.
- Paper's submission snapshot: FactoryBench v1.0.0, 69,691 released QA items grounded in 8,983 FactoryWave episodes. Paper states 15% episode-level private holdout; 85% public. Paper says public portion is released as a single undivided pool alongside a balanced 3,000-item Lite subset.
- Current Hugging Face README reports 70,918 QA items and train/validation/test counts: L1 15,321; L2 40,226; L3 2,939; L4 12,432. These current-card counts differ from paper's v1.0.0 submission snapshot. Do not conflate the current card with paper-reported v1.0.0. Pin an immutable HF revision before reproduction; inspect changelog/version tags.
- Current HF README reports FactoryWave tables: episodes metadata 9,728; KUKA 1,428; UR3 3,076 at ~125Hz; UR3 10Hz 3,984 disjoint episodes; screwdriver 1,240. The paper's Table 3 describes 8,983 FactoryWave episodes for its snapshot. This is a version/snapshot discrepancy requiring reconciliation.
- Licence in paper Appendix N: data and benchmark artefacts CC BY-NC 4.0; generator/evaluation code under Forgis Source Code License (Non-Commercial). Commercial use requires separate author licence. Do not rely on a generic HF licence badge if it conflicts with the paper's per-track terms.
- Public QA distribution: HF dataset, JSONL; includes provenance, context, answer, root cause and template fields. Full source episode data are also distributed there. Dataset page: https://huggingface.co/datasets/FactoryBench/FactoryBench
- Reproducibility: 21 templates; scoring scripts, judge prompts, knowledge graph and generator are described/released. Exact v1.0.0 paper snapshot is identified. Models include hosted APIs; reproducibility depends on provider snapshots and access.

## Evaluation and leakage / validity cautions
1. QAs are generated from episodes; all questions grounded in any private held-out episode are held out at episode level (good protection against cross-level episode leakage). Public card's later split structure must be checked against immutable version and changelog.
2. Paper reports combinatorial template instantiation and noise-substitution solvability checks, reducing but not eliminating template-pattern shortcuts.
3. Counterfactual ground truth is approximate: physical reruns are repeated 3–5 times and selected by pre-injection signature-kernel MMD; it is not a bit-identical intervention.
4. Fault catalogue is 27 injected atomic/fast faults, unlike gradual/compound factory faults.
5. L4 recovery labels combine manufacturer error-code mappings and expert-authored protocols; results mix telemetry reasoning with closed-catalogue manual/protocol knowledge.
6. L3 chance-correction has a known issue: trajectory-prediction template baseline receives +37.2%; authors explicitly warn L3 figures partially reflect this scoring margin.
7. The data is non-commercial (CC BY-NC 4.0); redistribution must retain attribution and NC conditions. No raw files were downloaded, extracted, mirrored or checksummed in this run.

## Related work / duplicate policy
- FactoryNet is already catalogued in this repository (existing D143 and PR #316/#375). FactoryWave underlying data is not assigned a duplicate dataset ID here.
- This audit is for the distinct FactoryBench evaluation artefact and paper, not a second FactoryNet dataset entry.
- No P/D number assigned pending reconciliation of paper v1.0.0 vs current HF count/splits and confirmation that this benchmark audit is not already covered in a different index entry.

## Sources
- Paper full text and submission date: https://arxiv.org/abs/2605.07675
- Author paper page / PUDM oral: https://www.forgis.com/papers/factorybench
- Current dataset card and file structure: https://huggingface.co/datasets/FactoryBench/FactoryBench
- FactoryNet current dataset card (for underlying FactoryWave relation): https://huggingface.co/datasets/Forgis/FactoryNet
