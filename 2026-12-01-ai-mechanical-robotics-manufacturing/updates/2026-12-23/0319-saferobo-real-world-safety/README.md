# SafeRobo — real-world safety learning for generalist robot manipulation

**Status: candidate-only; not assigned a P/D identifier.**  
Research first posted: 2026-12-21 (arXiv:2612.35137 v1). This is a newly surfaced paper, not a verified public dataset release.

## Why it matters
SafeRobo reports 500 hours and 38,148 complete real-robot trajectories across four platforms, 14,924 unique instructions, and 45 tasks. It studies real-world safety interference, stopping/slowing, and task resumption. The paper evaluates continued pretraining (CPT) of VLA/WAM backbones and real-robot safety behavior.

## Main experimental evidence
On five real-robot tasks, CPT improves safety-constrained success for all five evaluated systems. For pi0.5, General SR rises 76.00%→92.00% and Safety SR 3.33%→30.00%. Across four models, mean safety-response correctness (SRC) improves by 25.98–39.88 percentage points and penalized response latency falls by 4.89–7.00 s. A cross-embodiment experiment raises Safety SR 0→20%, SRC 28→68%, and recovery rate 36→68%.

## Release gate
The paper is accessible, but this audit did not verify a public downloadable raw-data endpoint, dataset version tag, or dataset-specific licence. The paper's own open-access status (if any) must not be substituted for a data licence. Therefore this is **not** a main-catalog paper–dataset pair yet. No raw data were downloaded, mirrored, or checksummed.

See [audit.md](audit.md) and [sources.md](sources.md).
