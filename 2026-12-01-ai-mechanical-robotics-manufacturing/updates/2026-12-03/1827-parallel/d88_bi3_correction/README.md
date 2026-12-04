# Bi3 cross-domain audit and corrective increment

## Decision

Bi3 is already present as D88/P79 in the current delivery, so this is **not a new-item proposal**. It is a substantive correction and evidence upgrade: the current entry says the public release does not provide a frozen split manifest and cannot establish participant-pair separation. The official Zenodo README does publish a standard split by experiment, and the 41.664-GB archive contains matching `trajectory_prediction/{train,val,test}` paths. Because each of 37 experiments has one unique pair (74 participants total) and all five controller trials stay under that experiment, the official 27/5/5 experiment split is participant-pair disjoint and yields 135/25/25 trials.

## Identity, release and scale

- Data record: <https://zenodo.org/records/24715011>, DOI `10.5281/zenodo.24715011`.
- Data first-public date: 2026-12-01. Zenodo API record creation/update: 2026-12-02 UTC. The dataset paper is older: arXiv `2605.06863v1`, submitted 2026-05-07.
- Landing-page label: v1. The API metadata itself has no separate `version` field, so retain v1 as a landing-page version label rather than inventing an API version value.
- Licence: CC BY-SA 4.0 for the Zenodo dataset. The official README separately states BSD 3-Clause for code.
- Full archive: 41,664,649,988 bytes, MD5 `a1eb255293f26f390fe336ec20f42030`.
- Study: 37 experiments, 185 trials, 74 participants, 10.5 hours, two people plus one autonomous robot in a 3.5 × 3.5 m workspace.
- Sites/platforms: 17 experiments at Michigan with Stretch; 20 at LAAS with PR2. Site/culture and robot embodiment are perfectly coupled.

## Verifiable AI/robot experiment

Every experiment used a practice trial followed by five real closed-loop robot trials in balanced Latin-square order. A common MPPI controller (2,000 samples, maximum 0.3 m/s) changed only the human-motion prediction/planning model: no prediction, static obstacles, constant velocity, Human Scene Transformer (HST), and CoHAN. HST is a transformer checkpoint trained on ETH/UCY ZARA1; it uses 20 modes and deploys the most likely mode. Controller rates were 50/50/50/20/8 Hz respectively. The paper reports physical robot outcomes (minimum distance, acceleration, velocity and path efficiency) and participant RoSAS/NASA-TLX ratings; the release contains 285 surveys and 78 comments from 57 consenting participants.

This is a genuine AI-in-the-loop robotics experiment, but the dataset paper is not a train-on-Bi3 HMP benchmark. HST was pretrained on ZARA1. Any learned benchmark on Bi3 must be cited separately.

## Official split and leakage audit

The README specifies:

| Split | UM experiments | LAAS experiments | Experiments | Five-condition trials |
|---|---:|---:|---:|---:|
| train | 1–13 | 1–14 | 27 | 135 |
| validation | 14–15 | 15–17 | 5 | 25 |
| test | 16–17 | 18–20 | 5 | 25 |

- Participant-pair leakage across these official splits: **not present**, given one unique two-person pair per experiment and experiment-level assignment.
- Controller/carryover risk: the same pair experiences all five controllers; balanced Latin-square ordering mitigates but does not eliminate repeated-measures and carryover effects.
- Site/platform generalization: **not tested**. Both sites/platforms occur in all three splits, and site is perfectly confounded with platform.
- HST pretraining: ZARA1 is external to Bi3; this is not Bi3 train/test leakage, but the main paper's HST trial must not be described as a model trained on the new data.
- The official converter resamples to 2.5 Hz and cuts 9 observed plus 12 future steps.

## Archive and representative extraction

The 41.664-GB ZIP was not downloaded wholesale. Its ZIP64 central directory was fetched by HTTP Range and parsed into `derived/zip_inventory.csv`: 1,391 entries, including 185 JSON trial logs, 185 NDJSON files, 370 NPY files, 139 MP4 videos, 100 ROS1 `.bag` files, 85 ROS2 `.db3` files, 85 metadata YAML files and 37 participant-impression CSVs.

Three complete, legally redistributable CC BY-SA representative files from official **test experiment `um16`** were extracted by exact byte range and verified against central-directory CRC32:

- `um16_cv.json.gz.part-*`: connector-safe chunks of a lossless gzip of the complete 18,034,754-byte `um16_cv.json`; concatenating the parts in lexical order restores the gzip stream. It contains 9,065 records spanning 181.3657 s; uncompressed CRC32 `ed6be3b5`.
- 问卷代表文件已于2026-12-04从当前主分支撤下。官方README/论文称285份问卷来自57名同意参与者，但ZIP实际含37个CSV、370行，即74人×5控制器；在作者澄清额外85行的同意范围前，不再分发任何问卷原始行。历史提交仍可能保留旧对象，使用者不应提取或传播。
- `um16_cv_metadata.yaml`: 1,417 bytes; ROS2 metadata for 44,368 messages over 181.3592 s; CRC32 `841e0312`.

Run `python scripts/audit_bi3.py` to reproduce the structural and CRC audit.

The audit script concatenates the chunks in memory. To reconstruct the gzip file directly, run `cat raw/representative/um16_cv.json.gz.part-* > um16_cv.json.gz` on a POSIX shell.

## Direct merge correction

Replace the existing split-risk sentence with:

> 官方 README 冻结了按实验编号的 27/5/5 训练/验证/测试划分（135/25/25 个五控制器 trial）；每个实验对应唯一两人组合，故参与者对跨分区隔离。三分区均同时包含 UM/Stretch 与 LAAS/PR2，不能据此声称跨站点或跨平台泛化；同一对受试者在分区内重复体验五种控制器，仍有顺序与携带效应。

Also correct the scale from the rounded `41.7 GB` / `41700000000-byte` wording to the exact official value `41,664,649,988 bytes` where machine-readable precision is expected.
