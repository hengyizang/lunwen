# D196 / P189 · ORNL WAAM multimodal build + 2026 agentic-AI experiment

## Old data and new paper are separate

- **Original data:** ORNL Constellation DOI `10.13139/ORNLNCCS/2439935`, released 2024-10-03. The record exposes two files totaling about 103.92 GB through Globus and does not state a version number or public checksum.
- **Dataset description paper:** *Scientific Data*, DOI `10.1038/s41597-025-04638-0`, first published 2025-02-26. Its article license is CC BY-NC-ND 4.0; that article license is not assigned to the raw data.
- **New AI experiment:** *In-situ process monitoring for defect detection in wire-arc additive manufacturing: an agentic AI approach*, arXiv `2604.09889v1`, first submitted 2026-04-10. No journal DOI was found.

The data page's own rights statement says UT-Battelle will not assert rights it holds under United States law or its DOE prime contract against users and asks for academically appropriate attribution. This is a bespoke institutional statement, not CC0, a Creative Commons license or an SPDX identifier.

## Data scale and physical unit

The dataset records one rectangular WAAM build made on one machine with one wire material and shielding gas. It contains 15 layers × 6 unidirectional tracks = 90 track units, with XCT-derived labels for 18 defective and 72 clean tracks. Modalities include approximately 16.7 Hz robot position, 100 Hz welder current/voltage and wire-feed channels, about 50 kHz audio, process parameters and registered XCT.

The AI paper uses a fixed seed-42 stratified track-level 80/10/10 split:

| split | tracks | defective | clean |
|---|---:|---:|---:|
| train | 72 | 14 | 58 |
| validation | 9 | 2 | 7 |
| test | 9 | 2 | 7 |

Two-second windows with 0.5-second stride remain inside their parent track, preventing direct window duplication across the three sets.

## Actual AI experiment

- A 1D CNN operates on current/voltage windows. On the held-out test tracks it reports AUC `0.677`, accuracy `0.5402`, precision `0.0840`, recall `1.0`, F1 `0.1550`.
- A 2D CNN operates on audio STFT images. It reports AUC `0.905`, accuracy `0.7433`, precision `0.1410`, recall `1.0`, F1 `0.2472`.
- GPT-4o-mini/LangGraph processing, monitoring, combined and orchestrated multi-agent configurations call the frozen CNN tools. The multi-agent reports decided-run accuracy `91.6%`, F1 `0.821` and LLM-judge reasoning quality `3.74/5`.

The paper executes each of nine test tracks 15 times for each agent configuration: 135 evaluations per configuration and 540 track-configuration evaluations across the four reported configurations. It reports 100% multi-agent decision consistency. These are repeated model calls over nine fixed tracks, not 540 independent physical experiments.

## Generalization and leakage boundary

- Only two defective tracks occur in the test set, so class-specific estimates are fragile.
- All 90 tracks belong to one physical build. Adjacent tracks/layers share machine, material, shielding gas, toolpath pattern and thermal history. A track-level split stops window leakage but does not create cross-build, cross-machine or cross-material evidence.
- The physical independent unit for external generalization is one build; the 90 track observations are correlated within it.
- XCT-to-sensor registration error can reach about 3 mm, adding label-location uncertainty.
- The model code is linked from the paper, but no non-GitHub institutional artifact or license was found for it; this batch does not redistribute it.

## Delivery boundary

The 103.92 GB data remain at the official Globus entry. This batch stores only source metadata, split and metric audits. It does not invent checksums or mirror raw sensor/XCT files whose public record supplies neither stable file-level checksums nor a standard redistribution license.

