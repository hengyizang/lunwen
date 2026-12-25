# Sources — FactoryBench candidate audit

1. Paper, full text, v1/v2 history, experimental methods, results, limitations, licence and v1.0.0 snapshot:
   https://arxiv.org/abs/2605.07675
2. Author project page, venue and paper/code/data entry points:
   https://www.forgis.com/papers/factorybench
3. Current public FactoryBench dataset card, Q&A counts, splits and file layout:
   https://huggingface.co/datasets/FactoryBench/FactoryBench
4. FactoryNet / FactoryWave underlying telemetry dataset card:
   https://huggingface.co/datasets/Forgis/FactoryNet
5. arXiv paper DOI:
   https://doi.org/10.48550/arXiv.2605.07675

Audit notes:
- Paper v1 submitted 2026-05-08; v2 revised 2026-10-08.
- Paper's benchmark release snapshot v1.0.0 reports 69,691 QAs; live HF README currently reports 70,918 and exposes train/validation/test counts. Treat these as different snapshots until changelog/version is pinned.
- Paper states CC BY-NC 4.0 for data/benchmark artefacts and a separate non-commercial source-code licence.
- No data bytes were downloaded or checksummed in this audit.
