# Sources — DRIBench candidate audit
1. arXiv v1 record and first-submission timestamp: https://arxiv.org/abs/2612.34176
2. Full paper text / experiment tables: https://arxiv.org/pdf/2612.34176
3. Author project page: https://zgca-hmi-lab.github.io/DRIBench/
4. Dataset endpoint cited by paper: https://huggingface.co/datasets/CapyPig/DRIData
5. Code endpoint cited by paper: https://github.com/ZGCA-HMI-Lab/DRIBench

Primary evidence extracted from the paper:
- 3,000 demonstrations and 920,872 frames; 1,500 Easy + 1,500 Hard.
- 30 tasks in independent, sequential, collaborative categories.
- Easy2Hard trained checkpoint protocol and eight policy configurations.
- Table 3 task success rates and Table 4 behavior diagnostics.
- Evaluation scenes are prevalidated with expert controllers.

Limitations:
- Current run could not independently read the Hugging Face dataset card/file manifest or confirm the data-specific license.
- No data files were downloaded, so no local byte count or SHA-256 is claimed.
- arXiv v1 only; no journal DOI located.
