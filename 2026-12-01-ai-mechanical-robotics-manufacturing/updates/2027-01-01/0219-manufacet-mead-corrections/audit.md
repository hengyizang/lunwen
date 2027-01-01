# Incremental correction: ManuFacet-1K release accounting and ME-AD DOI reconciliation

Date: 2027-01-01 (Asia/Shanghai)

## 1. ManuFacet-1K: derivative Lance edition provides a verifiable inventory

This is not a new independent dataset and must not receive a new dataset identifier. It is a format-preserving derivative/access edition of the publisher's ManuFacet-1K release.

Official project page currently reports:
- headline corpus: approximately 1,000 h;
- trainable duration shown live: 641.911 h;
- curated episodes: 25,153;
- QA pass rate: 90%;
- task durations: CPU 239.724 h; RAM 140.548 h; disk 150.280 h; GPU 111.360 h.

The Lance-format HF edition states it preserves all 25,153 episodes and 34,663,189 frames in the pinned publisher release, retaining 20 original Facet0-1 ... Facet0-20 partitions, their train split, frame indices, episode IDs and task IDs. It also inventories 75,459 three-view MP4 byte references and 100,754 pinned source-file paths with original byte counts and checksums. Camera blobs remain upstream and are read on demand; the Lance typed frame tables are directly stored.

Important interpretation:
- 34,663,189 is frame count, not episodes or viewer rows.
- 75,459 is video-file count, not independent episodes.
- 100,754 is source-path inventory count, not unique demonstrations.
- The derivative is useful for scalable tabular access and provenance checks; it does not turn the source's train-only public split into an independent held-out test set.
- The Lance dataset card reports CC BY 4.0. Attribute the original PINE Lab dataset and identify the derivative conversion separately.
- No bytes were downloaded in this audit; no local SHA-256 is claimed.

Sources:
- PINE Lab project page: https://pine-lab-ntu.github.io/facet-0/
- Original publisher dataset: https://huggingface.co/datasets/Pinelab/ManuFacet-1K
- Lance derivative and inventory: https://huggingface.co/datasets/lance-format/manufacet-1k-lance
- Paper: https://arxiv.org/abs/2609.01596

## 2. ME-AD: resolve the previously reported Zenodo identifier discrepancy

The current MERL Zenodo landing record is:
- DOI: 10.5281/zenodo.20817531
- record URL: https://zenodo.org/records/20817531
- version: v1, published 2026-06-23
- license: CC BY-SA 4.0
- archive: ME-AD.zip, 10.8 GB
- record-provided MD5: c74dedb954931034d1870db8cd13e33b
- approximately 17,000 pick-and-place cycles, 7 operation groups, 3 motion families, approximately 280 Hz
- six joint positions, velocities, accelerations and torques; raw CSV, cleaned pickle data and seven preconfigured anomaly-detection task splits.

This current primary Zenodo record establishes 20817531 as the dataset DOI. Earlier references to 20817530 should be treated as stale/mistyped and not repeated.

Associated paper:
- Giulio Giacomuzzo et al., “Anomaly detection in industrial robotics: A novel dataset and benchmark method”
- DOI: 10.1016/j.rcim.2026.103453
- online-first date reported as 2026-10-30; later issue metadata points to 2027 volume 104. Do not treat the 2027 issue date as the first-publication date.
- Method: Gaussian Process Regression dynamics model with uncertainty-aware anomaly score; evaluation includes transfer to unseen motion conditions and execution speeds.
- The full publisher page was inaccessible during this run; publication metadata and abstract were cross-checked against scholarly indexing results. Treat detailed metrics and full split protocol as not independently audited here.

Data license is CC BY-SA 4.0, not the paper's copyright terms. This is an existing ME-AD dataset, not a new dataset entry.

Sources:
- Zenodo primary record: https://zenodo.org/records/20817531
- DOI: https://doi.org/10.5281/zenodo.20817531
- Paper DOI: https://doi.org/10.1016/j.rcim.2026.103453
- Bibliographic cross-check: https://dblp.org/rec/journals/rcim/GiacomuzzoLAHTWKR27

## Disposition

- Candidate correction/addendum only; no new P/D identifiers.
- No README/core-index edit: the current README is for the broader Doctoral Research OS and does not expose the former subject-specific index in a safe, unambiguous location.
- No raw data was downloaded, extracted or redistributed.
- No local cryptographic checksum was computed. Zenodo's MD5 is reproduced as publisher metadata only.
- This addendum does not claim an independent multi-agent review or Exa-specific retrieval; those were not available as completed operations in this run.
