# RCT provenance and fixed snapshot

- Paper: `RCT: A Robot-Collected Touch–Vision–Language Dataset for Tactile Generalization`, arXiv:2606.31694v1, first submitted 2026-06-30 14:05:33 UTC.
- Author project/data page: <https://faerber-lab.github.io/RCT/>.
- Full dataset link: <https://figshare.com/s/a5ed417ba6602ccad0f6>.
- Fixed delivery identity: Figshare shared-link `a5ed417ba6602ccad0f6`, file ID `65037834`, platform modification time `2026-05-28 13:57`, displayed size 9.23 GB. The shared record has no public data DOI or semantic version; no `v1` is invented here.
- License: CC BY 4.0 as stated by the author project page and its machine-readable metadata.
- Scale: 29,279 tactile frames in 1,832 complete contact sequences from 122 materials, 7 categories and 3 DIGIT sensors.

`representative/` preserves one complete robot press rather than scattered near-duplicate frames: 16 contact frames, one rest frame, one material photograph and per-frame author values. `extract_rct_sample.py` records the deterministic source URLs. The author demo names the force channel `|f_z|` without an exposed physical unit, so the derivative retains `force_fz_author_units` and does not relabel it as newtons.

The subset is redistributed under CC BY 4.0 with author/paper/project/Figshare attribution in `representative/README.md`. Its `SHA256SUMS` verifies every included file. It is a format/provenance sample, not a statistical train/test subset.
