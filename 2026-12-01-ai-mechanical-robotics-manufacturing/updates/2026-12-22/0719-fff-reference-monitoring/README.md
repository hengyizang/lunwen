# 2026-12-22 07:19 — FFF reference-based monitoring

**P312 / D511** — Bast et al., *Reference-based monitoring for defect detection in fused filament fabrication using image feature classification* (first online 2026-04-10; DOI 10.1007/s00170-026-17844-w), linked to the public Zenodo FFF image dataset v2.0.0 (10.5281/zenodo.18628777; released 2026-02-13; CC BY 4.0).

ResNet-50 feature extraction + kNN classifies extrusion errors, layer shifts, stringing and error-free prints; publisher reports class F1 0.757–0.990 and weighted F1 0.812. The v2 dataset adds a 16.1 GB additional-defect archive to the two predecessor archives, reaching approximately 48.4 GB total. Split manifest and independent print/part counts are not visible in the publisher's public abstract/supplement; grouping by complete print/part and keeping all camera views/derived crops together is essential. No raw files downloaded or mirrored; no local SHA-256 claimed.

See [audit](audit.md) and [sources](sources.md).
