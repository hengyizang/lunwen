#!/usr/bin/env python3
from __future__ import annotations

import csv
import hashlib
import json
import random
import shutil
import urllib.request
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
PROJECT = REPO / "2026-12-01-ai-mechanical-robotics-manufacturing"
BATCH = Path(__file__).resolve().parent
SCRATCH = Path("/workspace/scratch/eb8d67226e26")


def copytree(src: Path, dst: Path) -> None:
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


def copyfile(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write_csv(path: Path, rows: list[dict], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)


def prepare_hvi() -> None:
    src = SCRATCH / "hvi_candidate"
    dst = BATCH / "hvi_composite"
    dst.mkdir(parents=True, exist_ok=True)
    copyfile(src / "Source_Data.xlsx", dst / "Source_Data.xlsx")
    copyfile(Path("/tmp/zenodo_20728775.json"), dst / "zenodo_data_v2_api.json")
    copyfile(Path("/tmp/zenodo_20713117.json"), dst / "zenodo_code_v2_api.json")
    for name in ["README.md", "model_card", "train.py", "predict.py", "my_model.h5"]:
        copyfile(src / "extracted" / name, dst / "official_code_selected" / name)

    # Preserve a complete inventory of the official 78.4 MB software archive without
    # duplicating its embedded 3.4 GB of expanded prediction arrays in this repository.
    inv = []
    with zipfile.ZipFile(src / "code.zip") as zf:
        for zi in zf.infolist():
            inv.append({
                "path": zi.filename,
                "uncompressed_bytes": zi.file_size,
                "compressed_bytes": zi.compress_size,
                "crc32": f"{zi.CRC:08x}",
            })
    write_csv(dst / "official_code_archive_inventory.csv", inv,
              ["path", "uncompressed_bytes", "compressed_bytes", "crc32"])

    input_path = src / "extracted" / "input_microstructure.txt"
    output_path = src / "extracted" / "output_SED_Stress.txt"
    inputs = input_path.read_text(encoding="utf-8").splitlines()
    outputs = output_path.read_text(encoding="utf-8").splitlines()
    assert len(inputs) == len(outputs) == 12002

    order = list(range(12002))
    random.Random(4).shuffle(order)
    split = {}
    for i in order[:round(0.8 * len(order))]:
        split[i] = "train"
    for i in order[round(0.8 * len(order)):round(0.9 * len(order))]:
        split[i] = "validation"
    for i in order[round(0.9 * len(order)):]:
        split[i] = "test"

    by_fraction_split = defaultdict(list)
    row_hashes = defaultdict(list)
    fraction_counts = Counter()
    for i, line in enumerate(inputs):
        vals = line.split()
        assert len(vals) == 3375
        stiff_voxels = sum(map(int, vals))
        fraction = round(stiff_voxels / 3375, 2)
        fraction_counts[fraction] += 1
        by_fraction_split[(fraction, split[i])].append(i)
        row_hashes[hashlib.sha256(line.encode()).hexdigest()].append(i)

    chosen = []
    for fraction in sorted(fraction_counts):
        if fraction in (0.0, 1.0):
            idx = next(i for i, line in enumerate(inputs)
                       if round(sum(map(int, line.split())) / 3375, 2) == fraction)
            chosen.append(idx)
        else:
            for s, n in [("train", 4), ("validation", 3), ("test", 3)]:
                chosen.extend(by_fraction_split[(fraction, s)][:n])
    chosen = sorted(chosen)
    assert len(chosen) == 242

    with (dst / "representative_input_microstructure_242.txt").open("w", encoding="utf-8") as f:
        for i in chosen:
            f.write(inputs[i] + "\n")
    manifest = []
    with (dst / "representative_outputs_242.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["original_row_zero_based", "split_seed4", "stiff_fraction", "SED", "stress_scaled_label"])
        for i in chosen:
            a, b = outputs[i].split()
            fraction = sum(map(int, inputs[i].split())) / 3375
            w.writerow([i, split[i], f"{fraction:.2f}", a, b])
            manifest.append({
                "original_row_zero_based": i,
                "split_seed4": split[i],
                "stiff_fraction": f"{fraction:.2f}",
                "input_row_sha256": hashlib.sha256(inputs[i].encode()).hexdigest(),
                "output_row_sha256": hashlib.sha256(outputs[i].encode()).hexdigest(),
            })
    write_csv(dst / "representative_manifest.csv", manifest,
              ["original_row_zero_based", "split_seed4", "stiff_fraction", "input_row_sha256", "output_row_sha256"])

    with zipfile.ZipFile(src / "Source_Data.xlsx") if False else open(Path("/dev/null"), "rb"):
        pass
    import openpyxl
    wb = openpyxl.load_workbook(src / "Source_Data.xlsx", read_only=True, data_only=True)
    sheets = [{"sheet": ws.title, "rows": ws.max_row, "columns": ws.max_column} for ws in wb.worksheets]
    wb.close()

    with __import__("h5py").File(src / "extracted" / "my_model.h5", "r") as hf:
        model_config = json.loads(hf.attrs["model_config"])
        training_config = json.loads(hf.attrs["training_config"])
    dense_units = [layer["config"]["units"] for layer in model_config["config"]["layers"] if layer["class_name"] == "Dense"]
    model_audit = {
        "dense_units": dense_units,
        "distributed_model_output_units": dense_units[-1],
        "released_label_columns": 2,
        "optimizer_training_config": training_config.get("optimizer_config"),
        "mismatch": "Distributed H5 has 3 outputs and decay_steps=30; current training script and labels have 2 outputs and decay_steps=50.",
    }
    (dst / "model_h5_audit.json").write_text(json.dumps(model_audit, indent=2), encoding="utf-8")
    duplicate_groups = {h: rows for h, rows in row_hashes.items() if len(rows) > 1}
    cross_split_groups = {
        h: rows for h, rows in duplicate_groups.items()
        if len({split[i] for i in rows}) > 1
    }
    cross_split_rows = [i for rows in cross_split_groups.values() for i in rows]
    split_hashes = {
        name: {h for h, rows in row_hashes.items() if any(split[i] == name for i in rows)}
        for name in ("train", "validation", "test")
    }
    audit = {
        "full_rows": 12002,
        "input_width": 3375,
        "output_width": 2,
        "seed": 4,
        "split_counts": Counter(split.values()),
        "fraction_counts": {f"{k:.2f}": v for k, v in sorted(fraction_counts.items())},
        "unique_input_rows": len(row_hashes),
        "duplicate_input_rows": sum(len(v) - 1 for v in row_hashes.values() if len(v) > 1),
        "duplicate_groups": len(duplicate_groups),
        "duplicate_rows_total": sum(len(v) for v in duplicate_groups.values()),
        "cross_split_duplicate_groups": len(cross_split_groups),
        "cross_split_duplicate_rows": len(cross_split_rows),
        "cross_split_rows_by_split": dict(Counter(split[i] for i in cross_split_rows)),
        "shared_unique_hashes_train_validation": len(split_hashes["train"] & split_hashes["validation"]),
        "shared_unique_hashes_train_test": len(split_hashes["train"] & split_hashes["test"]),
        "shared_unique_hashes_validation_test": len(split_hashes["validation"] & split_hashes["test"]),
        "duplicate_groups_with_conflicting_outputs": sum(
            1 for rows in duplicate_groups.values() if len({outputs[i] for i in rows}) > 1
        ),
        "representative_rows": len(chosen),
        "source_data_sheets": sheets,
        "official_data_sha256": sha256(src / "Source_Data.xlsx"),
        "official_code_zip_sha256": sha256(src / "code.zip"),
    }
    (dst / "audit_summary.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2, default=dict), encoding="utf-8")

    provenance = """# HVI biphasic-composite provenance

- Publisher article: <https://doi.org/10.1038/s41467-026-76632-y>, first published online 2026-08-15; Version of Record marker 2026-09-15. The later volume/article assignment is not used as the first-public date.
- Data: <https://doi.org/10.5281/zenodo.20728775>, v2.0.0, 2026-06-17, CC BY 4.0. `Source Data.xlsx` is 9,628,943 bytes (MD5 `1b8db29c58035021c7a7a466ad6ae327`) and contains 19 figure/table sheets, not the full training tensors.
- Software/training assets: <https://doi.org/10.5281/zenodo.20713117>, v2.0.0, 2026-06-16, MIT. Official ZIP: 78,403,486 bytes, MD5 `9137ca77e3ea56e6dc96223bec7f4034`; its complete inventory is retained while a deterministic 242-row split-aware subset is extracted from the 12,002×3,375 tensor and 12,002×2 labels.
- Article license is CC BY-NC-ND 4.0; data CC BY 4.0 and code MIT are recorded separately.
- Published experiment: 3D-CNN on 12,002 Abaqus/Explicit simulations, random 80/10/10; test MARE about 3.9% and R² > 0.98 for strain-energy density and peak stress. Split seed 4 in the released script yields 9,602/1,200/1,200 rows.
- Leakage/validity: the 12,002 rows contain only 11,159 unique input tensors (843 duplicate extras). Under released seed 4, 146 duplicate groups / 685 rows cross splits; train shares 84 exact tensors with validation and 84 with test. Duplicate targets are consistent, but the reported random test is directly contaminated. All 26 stiff-fraction families also cross splits, so this is not unseen-material or unseen-volume-fraction validation.
- Reproduction conflict: the paper uses LR 0.01→0.001 at epoch 50, log-MSE and best epoch 81; the current script uses LR 0.001 with exponential decay and ordinary MSE. The distributed H5 has three outputs although the released labels/current code have two. Data and inference are auditable, but exact paper retraining is not established.
"""
    write_text(dst / "PROVENANCE.md", provenance)


def prepare_external_packages() -> None:
    copytree(SCRATCH / "agent_mechanical_0954" / "ready" / "aerostruct", BATCH / "aerostruct")
    copytree(SCRATCH / "agent_mechanical_0954" / "ready" / "pino_wall", BATCH / "pino_wall")
    copytree(SCRATCH / "agent_dataset_0954" / "dcase2026", BATCH / "dcase2026")
    copytree(SCRATCH / "agent_robotics_0954", BATCH / "tirod")
    copytree(SCRATCH / "agent_manufacturing_0954" / "milling_monitor", BATCH / "milling_monitor")

    kv_src = SCRATCH / "agent_mechatronics_0954"
    kv_dst = BATCH / "kv950_correction"
    kv_dst.mkdir(parents=True, exist_ok=True)
    for name in ["PROVENANCE.md", "concise_report.md", "audit_summary.json", "mendeley_dataset_v1.json", "mendeley_files_v1.json", "archive_inventory.csv", "RStudio_Reproducibility_KV950.zip"]:
        copyfile(kv_src / name, kv_dst / name)
    selected = [
        "README.md", "BUGFIX_v1_1.md", "BUGFIX_v1_2.md", "CODEBOOK.md", "IMPLEMENTATION_DIFFERENCES.md",
        "REVIEWER_REPRODUCIBILITY_NOTE.txt", "run_all.R",
        "R/00_utilities.R", "R/01_extract_steady_state.R", "R/02_predictive_models.R", "R/03_validation.R",
        "data/RAW_MANIFEST_SHA256.csv",
        "outputs/tables/01_steady_state_45_conditions.csv", "outputs/tables/02_predictions_out_of_fold_630.csv",
        "outputs/tables/03_benchmark_metrics_18.csv", "outputs/tables/04_metrics_by_propeller.csv",
    ]
    for name in selected:
        copyfile(kv_src / "RStudio_Reproducibility_KV950" / name, kv_dst / "selected_extracted" / name)

    milling_prov = """# Milling monitoring-scheme research artifact provenance

- Official Mendeley Data: <https://doi.org/10.17632/tczdvdhtvh.1>, Version 1, published 2026-11-17, CC BY 4.0; creator Yuhong Du, Tiangong University.
- No formal paper or paper DOI was located. The internal directory name `ESWA_41633_reproducibility` is not treated as evidence of journal acceptance or publication.
- Official split archives total 7,370,044,126 bytes. The retained representative data include one complete 110,000-row, 4.4 s, 25 kHz three-axis cutting-force trace plus the complete 3,347-cut log and all 216 edge wear readings.
- Actual AI artifact: RidgeCV-skip + MLP and physics-residual model, three seeds, source-domain 160 fit/40 validation/100 held-out, with T01–T03 labels excluded from main training/model selection. M2 force RMSE/MAE/R² is 16.1997/12.1044/0.92348 µm.
- Negative evidence is preserved: PDE variants passed tolerance gates but 0/5 predictive-margin gates; prefix25 adaptation worsened RF, ExtraTrees and ridge. The fixed 152-cut pilot has only three independent tools and sign-flip p=1.0.
- Independence unit is tool trajectory (three tools), not 3,347 cuts or 120 decisions. Retrospective and future-information-free prefix analyses are separated.
"""
    write_text(BATCH / "milling_monitor" / "PROVENANCE.md", milling_prov)


DATASET_FIELDS = [
    "dataset_id", "domain_zh", "dataset_title", "official_url", "doi", "version_or_revision",
    "first_release_date", "version_release_date", "repository_snapshot_date", "data_origin_zh", "count",
    "unit_zh", "dataset_license", "paper_id", "relationship_zh", "access_zh", "included_directory",
    "scope_note_zh", "ai_model_zh", "tested_protocol_or_result_zh", "evidence_type_zh", "ai_evidence_url",
]
PAPER_FIELDS = [
    "paper_id", "domain_zh", "title", "authors_bibtex", "venue", "publication_type", "primary_date",
    "date_type_zh", "revision_date", "identifier", "dataset_ids", "canonical_url",
    "publisher_or_fulltext_url", "pdf_url", "method_zh", "limitation_zh",
]


def dataset_rows() -> list[dict]:
    return [
        dict(zip(DATASET_FIELDS, [
            "D176", "机械", "High-velocity impact biphasic-composite 3D-CNN dataset and source data",
            "https://zenodo.org/records/20728775", "10.5281/zenodo.20728775", "data v2.0.0；code v2.0.0",
            "2026-06-17", "2026-06-17", "2026-12-04", "12,002个Abaqus/Explicit双相复合结构；SHPB实测用于物理验证", "12002",
            "15×15×15微结构FEM样本；实测条形图每配置n=3", "数据CC BY 4.0；代码MIT", "P170",
            "论文2026-08-15首次在线；数据与代码分别于6月发布，许可分列",
            "完整9.63MB source workbook、训练代码/权重及242行split-aware代表张量；78.4MB官方软件包保留入口与全目录",
            "updates/2026-12-04/0954-parallel/hvi_composite/",
            "seed4随机9602/1200/1200，但12,002行只有11,159个唯一输入；146个重复组/685行跨split，train与val/test各共享84个精确张量。26个体积分数族也跨split。论文、脚本与H5配置冲突，不能称无泄漏或精确重训。",
            "3D-CNN预测峰值应力与应变能密度并搜索微结构", "独立test MARE约3.9%、R²>0.98；优化结构应力均匀度21.54%→97.45%。",
            "Nature全文、Zenodo data/code固定记录、完整source workbook、官方训练张量审计", "https://doi.org/10.1038/s41467-026-76632-y",
        ])),
        dict(zip(DATASET_FIELDS, [
            "D177", "机械", "Transonic Wing Aerostructural Dataset", "https://huggingface.co/datasets/computationaldesignlab/transonic-wing-aerostruct-dataset", "", "fixed rev 9dc72537d3886f0afad68e2750ca88ab456cc518",
            "2026-10-22", "2026-10-28", "2026-12-04", "ADFlow RANS与TACS/FUNtoFEM耦合CFD-FEM", "2474",
            "2471 IID翼型案例+3 OOD案例；14,848文件", "CC BY 4.0", "P171", "2026-10-27 arXiv v1使用固定数据版本",
            "完整metadata parquet及一例IID+一例OOD的各6个原始文件；全量7.191GB保留官方固定入口",
            "updates/2026-12-04/0954-parallel/aerostruct/",
            "随机约80/10/10、无冻结manifest；仅3个OOD且只作视觉展示。固定铝翼盒/共同基线网格；结构failure对网格仍敏感。",
            "MHA-Net、UQAeroNet、AE-NIROM、POD-NIROM", "MHA-Net Cp/Cf NRMSE 0.0213/0.0307；结构AE/POD NRMSE 0.1138/0.1189，10 seeds。",
            "arXiv全文、HF固定API/数据卡、原始场代表案例和全量清单", "https://arxiv.org/abs/2610.36442",
        ])),
        dict(zip(DATASET_FIELDS, [
            "D178", "机械", "PINO wall-thermal replication package", "https://zenodo.org/records/23100380", "10.5281/zenodo.23100380", "v1.2.0",
            "2026-07-11", "2026-10-02", "2026-12-04", "一维Crank–Nicolson墙体热传导模拟", "1500",
            "65×121温度场；seed0固定1200/150/150", "MIT", "P172", "论文v1 2026-07-28配v1.1；v1.2是10月实质复现更新，结果不冒充原论文",
            "官方80.45MB包保留入口/哈希；保存完整结果表、上游说明和10/5/5 split-aware代表NPZ",
            "updates/2026-12-04/0954-parallel/pino_wall/",
            "随机参数域插值、单一1D模拟器；小样本实验共用完整1200训练标签的输出归一化统计。代表seed按test中位数选择，且精确解更快。",
            "FNO与PINO三seed、七训练规模", "v1.2中N≥100的18个配对PINO全胜、J-MAE汇总降23%；N=50变差。完整test FNO/PINO R² 0.9955/0.9976。",
            "arXiv v1、Zenodo版本链、v1.2结果/验证表与代表原始字段", "https://arxiv.org/abs/2607.25668",
        ])),
        dict(zip(DATASET_FIELDS, [
            "D179", "机器人", "TiROD v3: Tiny Robotics Dataset for Continual Object Detection", "https://zenodo.org/records/19102416", "10.5281/zenodo.19102416", "v3",
            "2024-09-24", "2026-03-18", "2026-12-04", "移动机器人真实约8FPS视频帧及天气域派生", "16804",
            "PNG图像；6664原始+10140雾雨派生；17,891实际boxes", "CC BY 4.0", "P173", "旧数据2024首发；v3与Springer论文2026分别标明",
            "固定HF镜像全部64个COCO标注、30张跨任务/划分代表原图及时间邻帧审计；5.216GB v3官方入口",
            "updates/2026-12-04/0954-parallel/tirod/",
            "逐序列随机80/10/10；原始val/test中96.03%在train±1帧内，非sequence-disjoint。实际16,804图与论文/站点17.4k口径不同。",
            "NanoDet-plus-m；FT/LwF/IncDet/SID/replay/latent replay/K-Means replay", "cross-domain final mAP：ResNet K-Means Replay 42.7±0.20、FT 13.4±1.34、cumulative 63.2±0.34；3 seeds。",
            "Zenodo版本链、Springer/arXiv全文、HF固定标注与原图、独立邻帧审计", "https://doi.org/10.1007/s10846-026-02430-9",
        ])),
        dict(zip(DATASET_FIELDS, [
            "D180", "智能制造", "DCASE 2026 Task 2 noise-aware machine-condition audio bundle", "https://dcase.community/challenge2026/task-first-shot-unsupervised-anomalous-sound-detection-for-machine-condition-monitoring", "10.5281/zenodo.19336329; 10.5281/zenodo.20151556; 10.5281/zenodo.20437238", "三固定record；dev 2026-04-08就地更正ToyCar r2",
            "2026-04-01", "2026-06-01", "2026-12-04", "真实/实测IR卷积的工业机器近远场同步双通道声音", "14400",
            "双通道clips；dev8400+additional5000+blind eval1000", "CC BY-NC-SA 4.0", "P174", "arXiv v1仅含基线；最终blind结果来自2026-10 DCASE workshop/官网",
            "三record共8,157,285,315 bytes保留官方入口；实际抽取完整10s/16kHz/stereo WAV、17文件MD5清单和1204-member ZIP目录",
            "updates/2026-12-04/0954-parallel/dcase2026/",
            "dev与blind eval机器类型完全不重叠；near/far必须保持同一clip。5个dev Emu类重用机器/噪声源并卷积实测IR；挑战结束后公开标签不能再称原始盲评。",
            "AE-MSE/Selective Mahalanobis基线；冠军Dis NA-BEATs双通道noise-aware SSL", "blind official score：MSE 59.802896、Mahala 54.762772、冠军70.241151；173提交/52队。",
            "DCASE最终workshop全文/官网结果、Zenodo三固定API、官方完整代表WAV", "https://dcase.community/documents/workshop2026/proceedings/DCASE2026Workshop_Nishida_20.pdf",
        ])),
        dict(zip(DATASET_FIELDS, [
            "D181", "智能制造", "Measured milling-force and tool-wear data with monitoring-scheme reproducibility materials", "https://data.mendeley.com/datasets/tczdvdhtvh/1", "10.17632/tczdvdhtvh.1", "v1",
            "2026-11-17", "2026-11-17", "2026-12-04", "三把真实TiN–TiAlN铣刀加工球墨铸铁的力/磨损轨迹", "3347",
            "cuts；54磨损检查点/216刀刃读数；独立实验单位仅3把刀", "CC BY 4.0", "P175", "无正式论文；仅按Mendeley公开研究工件收录，内部ESWA目录名不视为发表证据",
            "两官方分卷包共7.370GB保留入口/哈希；保存完整单cut 110,000行三轴力、完整cut log/磨损表和关键复现输出",
            "updates/2026-12-04/0954-parallel/milling_monitor/",
            "目标T01–T03不进主训练/选择，但仅3把刀。全量audit回顾式；prefix25更接近部署。源域proxy标准化和PDE scale使用全部源域行，存在轻度共享。",
            "RidgeCV-skip+MLP、PDE residual MLP、RF、ExtraTrees及适配方案", "M2 force RMSE/MAE/R² 16.1997/12.1044/0.92348µm；PDE 0/5 margin gates；fixed152三刀sign-flip p=1.0。",
            "Mendeley v1固定清单、完整代表实测波形/磨损日志、公开checkpoint结果重放", "https://doi.org/10.17632/tczdvdhtvh.1",
        ])),
    ]


def paper_rows() -> list[dict]:
    return [
        dict(zip(PAPER_FIELDS, ["P170", "机械", "Machine learning-driven optimization of high-velocity impact resistance for three-dimensional biphasic composites", "Bu, Lehu and Wang, Pengfei and Hao, Sida and Li, Shan and Wu, Yangfan and Wang, Deya and Liu, Mao and Luo, Tianzhi and Xu, Songlin", "Nature Communications", "journal article", "2026-08-15", "publisher first online", "2026-09-15 Version of Record", "10.1038/s41467-026-76632-y", "D176", "https://doi.org/10.1038/s41467-026-76632-y", "https://www.nature.com/articles/s41467-026-76632-y", "https://www.nature.com/articles/s41467-026-76632-y.pdf", "3D-CNN预测12,002个动态FEM微结构的峰值应力/SED并做逆向搜索，SHPB实测检验代表结构。", "seed4随机test含精确输入重复：146重复组/685行跨split；公开脚本、论文训练配置与分发H5输出维度也冲突，无法声称无泄漏或精确复训。"])),
        dict(zip(PAPER_FIELDS, ["P171", "机械", "High-Fidelity Aerostructural Dataset of Transonic Wings in Cruise Conditions", "Koratikere, Pavankumar and Dikshit, Abhijnan and Leifsson, Leifur", "arXiv", "preprint", "2026-10-27", "arXiv v1 first submission", "", "arXiv:2610.36442v1", "D177", "https://arxiv.org/abs/2610.36442", "https://arxiv.org/html/2610.36442", "https://arxiv.org/pdf/2610.36442", "MHA-Net/UQAeroNet预测气动场和系数，AE/POD-NIROM预测翼盒failure；10 seeds。", "随机IID插值；3个OOD只有可视化，无量化泛化；共同baseline mesh和固定铝翼盒限制跨拓扑/材料外推。"])),
        dict(zip(PAPER_FIELDS, ["P172", "机械", "A Physics-Informed Neural Operator for Thermal Ranking of Low-Cost Wall Materials in Hot-Dry Climates", "Khan, Muhammad Akbar and Raees, Fahim and Fatima, Ubaida", "arXiv", "preprint", "2026-07-28", "arXiv v1 first submission", "2026-10-02 replication package v1.2.0", "arXiv:2607.25668v1", "D178", "https://arxiv.org/abs/2607.25668", "https://arxiv.org/html/2607.25668", "https://arxiv.org/pdf/2607.25668", "FNO/PINO学习一维周期墙体热响应并比较材料排序与小样本效率。", "论文v1与v1.2修订结果分开；v1.2小样本归一化使用完整1200训练标签统计，且仅同模拟器参数域插值。"])),
        dict(zip(PAPER_FIELDS, ["P173", "机器人", "TiROD: Tiny Robotics Dataset and Benchmark for Continual Object Detection", "Pasti, Francesco and De Monte, Riccardo and Dalle Pezze, Davide and Susto, Gian Antonio and Bellotto, Nicola", "Journal of Intelligent & Robotic Systems", "journal article; earlier arXiv", "2024-09-24", "arXiv v1 first public", "2026-07-17 Springer first online", "10.1007/s10846-026-02430-9", "D179", "https://doi.org/10.1007/s10846-026-02430-9", "https://link.springer.com/article/10.1007/s10846-026-02430-9", "https://arxiv.org/pdf/2409.16215v4", "NanoDet上的多种continual/replay方法，跨域十任务与天气四任务，3 seeds。", "随机帧划分导致96.03%原始评估帧在训练帧±1邻域；旧数据、v3和正式论文日期必须分开。"])),
        dict(zip(PAPER_FIELDS, ["P174", "智能制造", "Description and Discussion on DCASE 2026 Challenge Task 2: Noise-Aware Unsupervised Anomalous Sound Detection for Machine Condition Monitoring", "Nishida, Tomoya and Harada, Noboru and Takeuchi, Daiki and Niizumi, Daisuke and Imoto, Keisuke and Dohi, Kota and Purohit, Harsh and Endo, Takashi and Kawaguchi, Yohei", "DCASE Workshop 2026", "conference workshop paper", "2026-06-01", "arXiv v1 task description", "2026-10-28 final workshop results", "arXiv:2606.01578v1", "D180", "https://arxiv.org/abs/2606.01578", "https://dcase.community/documents/workshop2026/proceedings/DCASE2026Workshop_Nishida_20.pdf", "https://dcase.community/documents/workshop2026/proceedings/DCASE2026Workshop_Nishida_20.pdf", "AE基线与173份盲测提交比较；近/远场双通道用于噪声鲁棒机器异常检测。", "arXiv v1不含最终排名；冠军使用外部模拟数据。开发Emu音频共享源池，clip并非独立机器。"])),
        dict(zip(PAPER_FIELDS, ["P175", "智能制造", "Measured milling-force and tool-wear data with reproducibility materials for monitoring-scheme selection", "Du, Yuhong", "Mendeley Data", "research artifact", "2026-11-17", "dataset/artifact v1 publication", "", "10.17632/tczdvdhtvh.1", "D181", "https://doi.org/10.17632/tczdvdhtvh.1", "https://data.mendeley.com/datasets/tczdvdhtvh/1", "", "用神经代理、物理残差和多种适配/决策协议比较铣削刀具监测方案，并保存checkpoint与复现结果。", "未发现正式论文；独立目标轨迹只有3把刀。全量回顾分析与prefix部署分析必须区分，多种适配对树模型反而恶化。"])),
    ]


def integrate_indexes() -> None:
    datasets_path = PROJECT / "datasets.csv"
    papers_path = PROJECT / "papers" / "papers.csv"
    with datasets_path.open(encoding="utf-8") as f:
        datasets = list(csv.DictReader(f))
    assert len(datasets) == 168 and datasets[-1]["dataset_id"] == "D175"
    d01 = next(r for r in datasets if r["dataset_id"] == "D01")
    d01.update({
        "version_or_revision": "Mendeley v1；包内BUGFIX v1.1/v1.2但未形成外部v2",
        "repository_snapshot_date": "2026-12-04",
        "unit_zh": "原始传感器行；9 CSV/9桨型/45完整PWM工况；每桨仅1 run",
        "relationship_zh": "无独立论文记录；Mendeley研究工件自身含实际模型、源码和输出",
        "access_zh": "完整CC BY 4.0官方ZIP 6,472,095 bytes已保存；含630折外预测与18指标，9个raw哈希核验",
        "included_directory": "updates/2026-12-04/0954-parallel/kv950_correction/",
        "scope_note_zh": "interior-PWM按工况留出27点；LOPO每折留一整桨型5点/合计45，无raw-row重叠。仍为同一电机/台架且每桨单run，不支持跨电机、飞行或重复实验泛化。外部仍标v1，内部含v1.1/v1.2修补。",
        "tested_protocol_or_result_zh": "GPR interior power MAE/R² 5.026W/.98134、thrust 19.979gf/.99111；ExtraTrees LOPO power 11.849W/.93310、thrust 44.096gf/.96901。归档R输出与旧Python稿数字不一致，R未在作者创作环境执行。",
        "evidence_type_zh": "官方完整数据包、raw SHA manifest、split源码、630 OOF预测与18指标审计",
    })
    additions = dataset_rows()
    assert [r["dataset_id"] for r in additions] == [f"D{i}" for i in range(176, 182)]
    write_csv(BATCH / "datasets_added.csv", additions, DATASET_FIELDS)
    write_csv(BATCH / "datasets_corrected.csv", [d01], DATASET_FIELDS)
    write_csv(datasets_path, datasets + additions, DATASET_FIELDS)

    with papers_path.open(encoding="utf-8") as f:
        papers = list(csv.DictReader(f))
    assert len(papers) == 169 and papers[-1]["paper_id"] == "P169"
    p_add = paper_rows()
    assert [r["paper_id"] for r in p_add] == [f"P{i}" for i in range(170, 176)]
    write_csv(BATCH / "papers_added.csv", p_add, PAPER_FIELDS)
    write_csv(papers_path, papers + p_add, PAPER_FIELDS)


def write_reports() -> None:
    candidate_rows = [
        ["HVI biphasic composite", "机械", "include D176/P170", "12,002 full tensors and actual 3D-CNN test; preserve paper/code/H5 mismatch", "https://doi.org/10.1038/s41467-026-76632-y"],
        ["Transonic Wing Aerostructural", "机械", "include D177/P171", "2471+3 cases; quantitative IID results, qualitative-only OOD", "https://arxiv.org/abs/2610.36442"],
        ["PINO wall thermal v1.2", "机械", "include D178/P172", "old paper plus substantive new package; small-N normalization fairness caveat", "https://doi.org/10.5281/zenodo.23100380"],
        ["TiROD v3", "机器人", "include D179/P173", "formal benchmark and full annotations; severe temporal-neighbor dependence documented", "https://doi.org/10.1007/s10846-026-02430-9"],
        ["DCASE 2026 Task2", "智能制造", "include D180/P174", "three official records and final blind challenge paper/results", "https://dcase.community/challenge2026/task-first-shot-unsupervised-anomalous-sound-detection-for-machine-condition-monitoring-results"],
        ["Milling monitoring scheme", "智能制造", "include D181/P175 research artifact", "real force/wear data and saved model evidence; no formal paper claimed", "https://doi.org/10.17632/tczdvdhtvh.1"],
        ["KV950", "机电一体化", "correct D01", "complete official package replaces earlier download-failure limitation", "https://doi.org/10.17632/bp74p26g7w.1"],
        ["Synthetic furnace fusion", "智能制造", "defer", "fully reproducible but entirely simulated and no published/accepted manuscript", "https://doi.org/10.17632/9tm7c833vw.1"],
        ["DARRL / DC-servo / NMI benchmark", "mixed", "defer", "public data but no qualifying paired actual AI benchmark found for this batch", ""],
        ["RoboPRO", "机器人", "defer", "papered scripted demonstrations and released Aloha teleoperation artifact still lack safe identity match", "https://arxiv.org/abs/2611.26971"],
    ]
    with (BATCH / "candidate_review.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["candidate", "domain_zh", "decision", "reason", "official_url"]); w.writerows(candidate_rows)

    readme = """# 2026-12-04 09:54（上海）四方向并行增量

本批新增 6 个核心数据条目（D176–D181）、6 条研究记录（P170–P175），并实质修正 D01。选题与事实核验来自出版方全文、学术全文、DCASE 官方页、Zenodo/Mendeley/Hugging Face 固定记录；GitHub 和本地资料只用于发现后的核重与交付。

## 新增

- **D176/P170 HVI 复合材料（机械）**：12,002 个 15×15×15 FEM 微结构配 Nature Communications 3D-CNN 实验。实际保存 CC BY 4.0 source workbook、官方代码/权重和 242 行 split-aware 张量。审计发现仅11,159个唯一输入、146个重复组/685行跨split，且论文、脚本与 H5 的学习率、损失和 2/3 输出维度冲突，因此不声称无泄漏或精确复训。
- **D177/P171 Transonic Wing（机械）**：2,471 个耦合 CFD–FEM 案例和 3 个 OOD；保存完整 metadata 及一例 IID/一例 OOD 全六文件。10-seed AI 实验可核，但 OOD 只有定性图，结构 failure 仍有网格偏差。
- **D178/P172 PINO wall thermal（机械）**：把 2026-07 arXiv v1 与 2026-10 Zenodo v1.2.0 实质更新分开。保留 1,200/150/150 划分和原始字段代表子集；指出小样本实验使用完整训练集输出统计、N=50负结果及精确解更快。
- **D179/P173 TiROD v3（机器人）**：旧数据2024首发、v3与2026正式论文分列。保存全部 COCO 标注和 30 张 CC BY 原图；实际16,804图/17,891 boxes，并发现96.03%原始评估帧在训练帧±1邻域。
- **D180/P174 DCASE 2026 Task 2（智能制造）**：三正式数据record合计14,400个同步双通道clip；实际从官方大ZIP抽取完整WAV。最终blind结果使用10月workshop/官网，未把6月arXiv v1冒充结果论文。
- **D181/P175 铣削监测研究工件（智能制造）**：真实3把刀、3,347 cuts、54检查点；保存完整单cut三轴力和全部磨损日志。PDE方案0/5 predictive-margin gates、prefix25对树模型恶化及三刀p=1.0负结果均保留，未从内部目录名臆测期刊发表。

## 实质修正

- **D01 KV950（机电一体化）**：实际下载并保存6,472,095-byte官方ZIP，核验9个raw/40,309行/45工况、630折外预测和18指标；补入精确GPR/ExtraTrees结果、工况级split及同一电机/单run边界。外部仍为v1，包内v1.1/v1.2修补和R未在作者环境执行的缺口分列。

## 暂缓

- 合成真空扩散焊炉包虽完整可复现，但完全模拟且无正式/已接受论文，本轮不升主清单。
- DARRL、DC伺服和NMI数据本轮未找到满足门槛的配套实际AI基准；RoboPRO论文演示与公开数据身份仍不安全。

`datasets_added.csv`、`datasets_corrected.csv`、`papers_added.csv`、`candidate_review.csv` 记录本批索引变化；各目录保留来源、许可、版本、规模、split、代表原始数据和校验和。
"""
    write_text(BATCH / "README.md", readme)


def update_project_readme() -> None:
    path = PROJECT / "README.md"
    text = path.read_text(encoding="utf-8")
    text = text.replace("**核心清单含 168 个数据集，文献表含 169 条研究记录。**", "**核心清单含 174 个数据集，文献表含 175 条研究记录。**", 1)
    old = "最新增量：[12 月 4 日 08:48 七项并行增量、AMVOS、Robot40、RAM与机械代理审计](updates/2026-12-04/0848-parallel/)。"
    new = "最新增量：[12 月 4 日 09:54 六项新增与D01实质补证、HVI、Transonic Wing、PINO、TiROD、DCASE和铣削监测](updates/2026-12-04/0954-parallel/)。\n\n上一轮：[12 月 4 日 08:48 七项并行增量、AMVOS、Robot40、RAM与机械代理审计](updates/2026-12-04/0848-parallel/)。"
    assert old in text
    text = text.replace(old, new, 1)
    text = text.replace("| AI × 机械 | 35 |", "| AI × 机械 | 38 |", 1)
    text = text.replace("| AI × 机器人 | 60 |", "| AI × 机器人 | 61 |", 1)
    text = text.replace("| AI × 智能制造 | 39 |", "| AI × 智能制造 | 41 |", 1)
    text += "\n\nD176–D181/P170–P175 于 2026-12-04 09:54 批次并行复核。HVI公开配置与H5不一致、PINO v1/v1.2和小样本归一化边界、TiROD时间邻帧依赖、DCASE blind结果证据链、Transonic Wing定性OOD与铣削三刀统计边界均未隐藏；同期以完整官方包实质补正D01。\n"
    path.write_text(text, encoding="utf-8")


def checksum_manifests() -> None:
    # Candidate manifests use candidate-relative paths.
    for candidate in ["hvi_composite", "milling_monitor", "kv950_correction"]:
        root = BATCH / candidate
        lines = []
        for p in sorted(root.rglob("*")):
            if p.is_file() and p.name != "SHA256SUMS":
                lines.append(f"{sha256(p)}  {p.relative_to(root).as_posix()}")
        write_text(root / "SHA256SUMS", "\n".join(lines) + "\n")

    # Batch checksum uses repository-root-relative paths, matching prior batches.
    lines = []
    for p in sorted(BATCH.rglob("*")):
        if p.is_file() and p.name != "SHA256SUMS":
            lines.append(f"{sha256(p)}  {p.relative_to(REPO).as_posix()}")
    write_text(BATCH / "SHA256SUMS", "\n".join(lines) + "\n")

    lines = []
    for p in sorted(PROJECT.rglob("*")):
        if p.is_file() and p != PROJECT / "SHA256SUMS":
            lines.append(f"{sha256(p)}  {p.relative_to(PROJECT).as_posix()}")
    write_text(PROJECT / "SHA256SUMS", "\n".join(lines) + "\n")


def main() -> None:
    prepare_external_packages()
    prepare_hvi()
    integrate_indexes()
    write_reports()
    update_project_readme()
    checksum_manifests()
    print("prepared", BATCH)


if __name__ == "__main__":
    main()
