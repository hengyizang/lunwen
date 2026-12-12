# PHMForge / ISP-AD / Open IIoT audit — 2026-12-12 15:19 Asia/Shanghai

## New primary entry: P264 / D476 — PHMForge

- Paper: Yusheng Li et al., “PHMForge: Evaluating LLM Agents on Industrial Prognostics through MCP-Native, Algorithm-Grounded Tools.”
- arXiv v1 first submitted 2026-04-02; v2 2026-05-08; v3 2026-08-24. DOI: 10.48550/arXiv.2604.01532.
- IBM Research lists NeurIPS 2026 conference date 2026-12-06. This is the conference date, not first public date.
- 99 SME-authored scenarios, eight asset classes, 39 MCP tools. Scenario categories: health analysis 39, RUL 20, fault classification 20, safety/policy 13, cost-benefit 7. Asset classes: aero-engine 30, lithium-ion cell 24, bearing 22, turbofan 14, electric motor 3, gearbox 3, induction motor 2, industrial engine 1.
- Actual AI evaluation: three agentic frameworks × six LLM backbones; strongest configuration 80.8% pass@1. Battery RUL pass-all-3 was 5/5 using MCP computation vs 1/5 with text-only evidence RAG. Human SME agreement pooled alpha 0.75 on a stratified sample of 30 rotating/aero scenarios; battery extension separately rated.
- Dataset: https://huggingface.co/datasets/ibm-research/PHMForge. Scenario files CC BY 4.0. Source sensor datasets are not bundled and retain their own licenses. 99 scenario records in the official datasheet; 123 Harbor task packaging includes two phrasings for each of 24 battery scenarios, not 123 independent scenarios.
- Critical quality caveat: 61/99 scenarios have non-empty known_issue; 33 have generic/incomplete ground truth. Issues include wrong dataset name in question vs source_dataset, contradictory aero-engine ground truths, battery spec/ground-truth errors, placeholder fault labels and generic ranges. The paper scores all scenarios as released. Reproduction must report all scenarios and a sensitivity analysis excluding flagged cases.
- Reproducibility: scenario JSON, deterministic ground truth and Harbor task packaging are available; MCP server implementations and full evaluation harness are not included in HF release. Underlying sensor data are referenced but not included.
- HF page inconsistency: viewer shows 99 rows for all/test, while page footer reports 198 rows and 1.95 GB. This audit uses datasheet's 99 independent scenarios; do not infer episode count or source-data size from the footer.
- No original source sensor data downloaded, no subset extracted, no SHA-256 generated.

## Candidate only: Open Industrial IoT Datasets for Smart Manufacturing Systems

- arXiv:2612.16578, submitted 2026-12-10 11:37 UTC, updated 2026-12-11; DOI 10.1016/j.iot.2026.102189.
- Six full-plant IIoT datasets, 24h production cycles, time-aligned device messages, spatial positions, operational states, production activities, AGV counts and failure scenarios; digital model plus message-generation/logging extensions.
- The abstract reports communication-pattern reproduction and causal relationship analysis, but no specific AI model, train/test benchmark or quantified AI task result was verified. Excluded from primary list under the actual-AI-experiment gate.
- Dataset exact bytes, sample/message counts and separate data license not verified. arXiv manuscript license CC BY-NC-ND 4.0 is not assumed to govern the datasets.

## Existing dataset correction note: ISP-AD

- Krassnig & Gruber, DOI 10.1007/s10845-025-02778-z. Version of record first published 2026-01-31; December 2026 is issue date only.
- 312,674 fault-free patches; 246,375 defective patches (245,664 synthetic; 711 real), three optical modalities.
- Zenodo DOI 10.5281/zenodo.14911042. Dataset license CC BY-NC-SA 4.0; paper itself CC BY 4.0.
- Actual models: EfficientAD, U-Flow, GLASS, DDAD; supervised ResNet/EfficientNet/ConvNeXt. ConvNeXt-Tiny MCC 0.96 with 10 injected real defects on LSM-1; ResNet-18 MCC 0.96 using all 172 real defects; ASM reaches MCC >0.95 with fractions >=1/8, and nine real area defects yield MCC 0.91.
- Important evaluation caveat: no validation split; test set used for model selection/thresholding. Same defects may occur at different patch positions; ASM manually extracted patches have masked borders. These affect strict benchmark claims.
- No new ID assigned because the dataset already exists in the core index. No raw image package downloaded in this run.

## Sources
1. https://arxiv.org/abs/2604.01532v3
2. https://research.ibm.com/publications/phmforge-evaluating-llm-agents-on-industrial-prognostics-through-mcp-native-algorithm-grounded-tools
3. https://huggingface.co/datasets/ibm-research/PHMForge
4. https://arxiv.org/abs/2612.16578
5. https://link.springer.com/article/10.1007/s10845-025-02778-z
6. https://doi.org/10.5281/zenodo.14911042
