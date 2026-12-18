# Candidate audit — KU Leuven Motor-Bearing drift dataset and LSDD+

**Review date:** 2026-12-19 (Asia/Shanghai)  
**Disposition:** candidate only; no P/D identifier; not admitted to the main index in this batch.

## Why it matters

KU Leuven Research Data Repository exposes a versioned, downloadable motor-bearing vibration collection linked by its creator to the study *Efficient drift detection and model adaptation for edge MLOps leveraging class separability in the latent space*. Unlike many bearing collections, the release deliberately includes two forms of distribution shift: rotational-speed changes and vibration-sensor relocation. This makes it relevant to AI × mechatronics, condition monitoring, and edge MLOps.

## Dataset identity and provenance

- Repository: KU Leuven Research Data Repository (RDR).
- Persistent identifier: [10.48804/AZC8LR](https://doi.org/10.48804/AZC8LR).
- Repository version: 1.0.
- Repository publication date: 2026-10-02 (do not substitute the related paper's journal issue date).
- Download page reports a ZIP of approximately 1.8 GB and Globus transfer of the same size.
- Format: 24 CSV files, one for each combination of four bearing states, three speeds, and two sensor positions.
- States: ideal/normal, misaligned, faulty (damaged balls), and weighted/unbalanced.
- Speeds: 10, 20, and 30 rev/s.
- Sensor positions: original and a second position, indicated by a leading “2” in filenames.
- Each CSV contains 600,001 samples, except ideal / 10 rev/s / first position with 600,000.
- License: CC BY-SA 4.0 as displayed by KU Leuven RDR. Attribution and share-alike obligations apply; do not treat this as CC BY 4.0 or MIT.
- The repository shows per-file MD5 values and public file access. These are provider checksums, not locally recomputed SHA-256 values.

## Related AI study and publication chronology

The RDR record links the data to *Efficient drift detection and model adaptation for edge MLOps leveraging class separability in the latent space* by Lara Luys, Prangon Ghose and Mathias Verbeke (DOI [10.1016/j.future.2026.108872](https://doi.org/10.1016/j.future.2026.108872)).

KU Leuven's institutional record currently assigns the article to *Future Generation Computer Systems*, volume 188, with issue/publication date 2027-03-01. The DOI contains 2026, and KU Leuven's 2026 publication lists include it, but the publisher's first-online date was not independently retrieved in this audit. Therefore do not label 2026-03-01 or any 2026 date as the verified first-public date; keep the 2027 issue date separate until publisher metadata confirms online-first publication.

The institutional abstract says LSDD+ is evaluated against other drift detectors on three semi-synthetic datasets and reports improved efficiency while maintaining drift-detection ability. The dataset repository explicitly links the Motor-Bearing collection as replication data. The publisher/institutional abstract does not expose enough detail to verify which exact file sequences, chronological drift schedule, training/test intervals, baseline metrics, and repeated-run protocol correspond to this 1.8-GB version. For that reason, this audit does **not** copy metrics from the earlier 2025 LSDD workshop paper onto the 2026 LSDD+ study.

An earlier 2025 workshop paper, *Disentangled Latent Space-based Drift Detection for Efficient Model Monitoring in Edge MLOps*, describes an orthogonal autoencoder (OAE), latent-space class centroids, and comparison against D3 on an earlier motor-bearing demonstrator. It reports mean time to detection 2.666 versus 8.5 for D3, zero missed detections for LSDD versus one-third for D3, mean memory around 224 KB, and approximately 23× faster drift-detection computation. These are **older-paper results**, not verified measurements on the October 2026 RDR v1 dataset or the newer LSDD+ paper. They must not be merged.

## Reproducibility and leakage audit

What is documented:
- The physical bearing state, speed, and sensor position are represented in the file naming/description.
- The dataset contains raw vibration CSVs, not only precomputed features.
- The repository provides a README and per-file metadata/checksum entries.
- The study context concerns drift detection and model adaptation rather than only static random-window classification.

What remains unverified:
1. Exact sample rate, sensor model/axis, acquisition duration, and whether all files have identical channel schemas need to be read from the full README/CSV headers.
2. Exact temporal order and ground-truth drift transition timestamps for the 2026 LSDD+ experiments.
3. Which recordings are used for offline model training, online drift detection, adaptation, and final evaluation.
4. Whether the reported three semi-synthetic datasets include this exact v1.0 release or a predecessor capture.
5. Full hyperparameters, random seeds, baseline configurations, edge hardware, and trial-level result files for the new LSDD+ paper.
6. Whether the RDR package has a separate code/data license relationship beyond the dataset-level CC BY-SA 4.0.

Recommended independent reproduction:
- Treat a complete CSV recording as the minimum indivisible evaluation unit.
- Never randomly split individual vibration samples or overlapping windows from the same CSV across train and test.
- Train the initial classifier only on the documented source condition(s); replay the speed and sensor-position changes chronologically.
- Report detection delay in samples and seconds, missed drift events, false alarms per hour, adaptation duration, and recovery accuracy.
- Keep speed drift and sensor-position drift as separate OOD axes; do not pool them into one headline score.
- If the same physical bearing is measured at several speeds/positions, group by physical bearing identity for claims about unseen-bearing generalization. The current public description does not establish multiple independent bearings per class, so no unseen-bearing claim should be made without further evidence.

## Redistribution decision

The data is public and labeled CC BY-SA 4.0, but this batch did not download or extract the 1.8-GB archive. No data mirror, cleaned subset, local SHA-256, or file-level verification is claimed. If a small excerpt is later prepared, it must retain attribution and the same CC BY-SA 4.0 license, and should include the exact source version and transformation log.

## Admission decision

**Do not add a formal paper/data row yet.** The raw dataset itself is accessible and licensed, but the new LSDD+ paper's exact experiment-to-file mapping, first-online publication date, split schedule, and reproducibility package are not sufficiently verified from the accessible primary record. Revisit admission when the full publisher PDF or author replication scripts/results expose those details.
