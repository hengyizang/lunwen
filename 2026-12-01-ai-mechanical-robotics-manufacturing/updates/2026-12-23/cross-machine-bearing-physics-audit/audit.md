# Audit notes — cross-machine bearing generalization

## Source-of-truth checks
- Publisher article page gives first publication date 2026-12-18 and DOI 10.3390/vibration9040096.
- Publisher article text reports the methods, metrics, evaluation groups and limitations cited in this audit.
- Publisher supplementary-material link identifies four artefacts: complete prompts; exact model/run configurations; per-window feature tables; detailed preprocessing/split/statistical procedure.
- Publisher data statement points to Paderborn, CWRU and HUST provider sources. No single consolidated licence is claimed.

## Main technical correction
Do not summarize the study as “RF 87–88% generalizes across machines.” The 0.87–0.88 range is in-distribution and grouped, with CWRU/HUST grouping caveats. Cross-machine RF mean is about 0.42–0.46 depending on aggregation. The physics rule is binary for outer/inner race unless supplemented with a local-peak healthy detector.

## Reproducibility boundary
The supplementary materials expose a strong paper-level recipe and per-window tables, but code is only available upon reasonable request. The article CC BY licence applies to the article; it is not evidence that the three upstream raw datasets can be redistributed together.

## Disposition
Candidate-only audit; no P/D identifier, no core-index row, no raw data mirror, no checksum claim.
