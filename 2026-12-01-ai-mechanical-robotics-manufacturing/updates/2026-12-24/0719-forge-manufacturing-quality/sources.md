# Primary sources — FORGE and related manufacturing leads

Audit date: 2026-12-24 (Asia/Shanghai)

## FORGE — primary research and dataset sources

1. ACL Anthology, peer-reviewed publication record, DOI, venue and pages:
   https://aclanthology.org/2026.findings-emnlp.888/
   DOI: https://doi.org/10.18653/2026.findings-emnlp.888
2. arXiv original record and version history:
   https://arxiv.org/abs/2604.07413
   v1 first submitted 2026-04-08.
3. Author project page, task case counts, evaluation tables and key findings:
   https://ai4manufacturing.github.io/forge-web/
4. Author-linked Hugging Face dataset:
   https://huggingface.co/datasets/AI4Manufacturing/forge
   Inspected tree snapshot:
   https://huggingface.co/datasets/AI4Manufacturing/forge/tree/4463437056ba0f69fdb49a2c72357687c2d6ca63
   The inspected page labels licence MIT and reports 11.5 GB; current README is placeholder text.
5. Author code:
   https://github.com/AI4Manufacturing/FORGE

## Related new publication screened but not admitted

Learning-augmented robotic automation for real-world manufacturing:
- Nature Communications publisher page: https://www.nature.com/articles/s41467-026-79488-4
- DOI: 10.1038/s41467-026-79488-4
- Received 2026-04-24; accepted 2026-10-21; published online 2026-12-12.
- arXiv first submitted 2026-04-24: https://arxiv.org/abs/2604.22235
- Author project page: https://lee-robotics.github.io/projects/solder/

Publisher reports a hybrid conventional + learned control system deployed on a live electric-motor line: less than 20 minutes of real-world data per task, 5 h 10 min continuous operation, 108 motors, and 99.4% product-level QC pass rate. The author page describes visual-servoing, imitation-learning and neural 3D safety-monitor components. The paper is a major real-world industrial robotics result, but no publicly accessible raw training/evaluation dataset or dataset licence was located; therefore it is not eligible for the user's dataset-linked main list in this run.

## Previously catalogued items checked for duplicate treatment

- FactoryNet v4/v5: existing D143; see open PR #316. Do not create another dataset record.
  Official HF: https://huggingface.co/datasets/Forgis/FactoryNet
- IMPACT: existing P216 / D230 and prior publication correction PRs #264 and #268. Do not duplicate. The July 2026 v1.1 data update is already represented in the existing record.
- The present FORGE paper is distinct from FactoryNet and IMPACT; no existing FORGE PR was returned by the repository PR search.

## Search / validation notes

This run used web search and primary publisher, author project, arXiv and Hugging Face records. GitHub repository contents were used only for duplicate detection and delivery-state checks, not as research discovery evidence. No Exa-specific connector was available/used. No separate parallel subagents were launched. No raw dataset payload was downloaded, so no local file count, extraction, cleaning or SHA-256 result is asserted.
