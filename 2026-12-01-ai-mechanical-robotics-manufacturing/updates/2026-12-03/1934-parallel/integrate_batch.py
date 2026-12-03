#!/usr/bin/env python3
"""Deterministically integrate the 19:34 Shanghai research batch."""

from __future__ import annotations

import csv
from pathlib import Path


BATCH = Path(__file__).resolve().parent
PROJECT = BATCH.parents[2]
DATASETS = PROJECT / "datasets.csv"
PAPERS = PROJECT / "papers" / "papers.csv"
SNAPSHOT = "2026-12-03"
REL = "updates/2026-12-03/1934-parallel"


def read_one(path: Path) -> dict[str, str]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != 1:
        raise ValueError(f"expected one record in {path}, got {len(rows)}")
    return rows[0]


def read_table(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def write_table(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\r\n")
        writer.writeheader()
        writer.writerows(rows)


dataset_fields, dataset_rows = read_table(DATASETS)
paper_fields, paper_rows = read_table(PAPERS)
dataset_by_id = {row["dataset_id"]: row for row in dataset_rows}
paper_by_id = {row["paper_id"]: row for row in paper_rows}

expected_dataset_ids = [f"D{number}" for number in range(111, 116)]
expected_paper_ids = [f"P{number}" for number in range(98, 103)]
if any(identifier in dataset_by_id for identifier in expected_dataset_ids):
    raise SystemExit("target dataset IDs already exist; refusing duplicate integration")
if any(identifier in paper_by_id for identifier in expected_paper_ids):
    raise SystemExit("target paper IDs already exist; refusing duplicate integration")

# Audited corrections to existing records.
assert dataset_by_id["D88"]["version_release_date"] == "2026-12-01"
dataset_by_id["D88"]["version_release_date"] = "2026-12-02"
assert dataset_by_id["D110"]["version_release_date"] == "2026-09-29"
dataset_by_id["D110"]["version_release_date"] = "2026-10-08"
assert dataset_by_id["D90"]["paper_id"] == "P82"
dataset_by_id["D90"]["paper_id"] = "P82|P98"
assert dataset_by_id["D90"]["relationship_zh"] == "2020旧合成数据新配2026-12-01 RAFS-FL论文；不是新数据或真实多设备实验"
dataset_by_id["D90"]["relationship_zh"] = "2020旧合成数据分别配2026-12-01 RAFS-FL分类论文与2026-11-18温度预测论文；不是新数据或真实多设备实验"


def dataset_from_cn(source: dict[str, str], dataset_id: str, paper_id: str, directory: str) -> dict[str, str]:
    row = {field: "" for field in dataset_fields}
    row.update(source)
    row.update(
        dataset_id=dataset_id,
        repository_snapshot_date=SNAPSHOT,
        paper_id=paper_id,
        included_directory=f"{REL}/{directory}/",
    )
    return row


natural = read_one(BATCH / "natural_plastics" / "candidate_record.csv")
mechanical = read_one(BATCH / "vibration_rms_forecasting" / "proposed_dataset_row.csv")
sparc = read_one(BATCH / "sparc_lrc" / "candidate_record.csv")
new_datasets = [
    dataset_from_cn(natural, "D111", "P99", "natural_plastics"),
    dataset_from_cn(mechanical, "D112", "P100", "vibration_rms_forecasting"),
]

new_datasets.append({
    "dataset_id": "D113",
    "domain_zh": "机器人",
    "dataset_title": "Rapidata World Model Robot Manipulation Human-Feedback Benchmark",
    "official_url": "https://huggingface.co/datasets/Rapidata/image-to-video-robot-manipulation-human-feedback-benchmark",
    "doi": "10.57967/hf/11862",
    "version_or_revision": "2c6d3752ad0c87fe6a92bafa7203078d908eba3f",
    "first_release_date": "2026-11-25",
    "version_release_date": "2026-11-27",
    "repository_snapshot_date": SNAPSHOT,
    "data_origin_zh": "23种图像到视频/世界模型在126条机器人操作任务输入上生成的视频与盲配对人评",
    "count": "1441905",
    "unit_zh": "人类投票；31487模型对；126任务输入；23模型",
    "dataset_license": "任务输入与标注CC BY 4.0；生成视频仍服从各供应方条款",
    "paper_id": "",
    "relationship_zh": "2026-11-25首次提交、11-27文档更新；固定revision；没有独立论文条目",
    "access_zh": "完整固定树44976734170 bytes不镜像；本批保留官方数据卡/树清单/排名与去隐私代表预览",
    "included_directory": f"{REL}/rapidata_robot_video/",
    "scope_note_zh": "无train/val/test；独立单位最多126个task prompt，按行或投票随机拆分会泄漏同任务/同视频；公开prompt还带来榜单调参风险。四个模型存在缺视频或配对缺失；不是实体机器人闭环成功率。",
    "ai_model_zh": "23种视频世界模型；Bradley–Terry/Elo配对排序",
    "tested_protocol_or_result_zh": "同任务盲配对instruction-following与physics评分，919402/522503票并给95% CI；固定预览26组weighted字段均和为1，纠正数据卡所谓unnormalized sum。",
    "evidence_type_zh": "HF固定revision/API/完整树与数据卡、官方排名、去隐私首行抽取和字段语义审计",
    "ai_evidence_url": "https://huggingface.co/datasets/Rapidata/image-to-video-robot-manipulation-human-feedback-benchmark",
})

new_datasets.append(dataset_from_cn(sparc, "D114", "P101", "sparc_lrc"))

new_datasets.append({
    "dataset_id": "D115",
    "domain_zh": "机电一体化",
    "dataset_title": "Induction motor fault detection dataset - Startup currents for mains powered motors",
    "official_url": "https://zenodo.org/records/17048028",
    "doi": "10.5281/zenodo.17048028",
    "version_or_revision": "落地页v1；API metadata.version为空；fixed record 17048028",
    "first_release_date": "2025-09-03",
    "version_release_date": "2025-09-03",
    "repository_snapshot_date": SNAPSHOT,
    "data_origin_zh": "四台相同2.2kW感应电机的真实启动电流；每类仅一台实体电机",
    "count": "43",
    "unit_zh": "启动记录；102921信号点；健康/1断条/2断条/端环损伤为10/10/10/13条",
    "dataset_license": "CC BY 4.0",
    "paper_id": "P102",
    "relationship_zh": "2025-09旧数据配2026-03-06新论文；公开43条而论文分类实验只用25条",
    "access_zh": "11286452-byte官方ZIP不重复镜像；保留Zenodo固定元数据、平台MD5/SHA-256和每类一条共18074行无损gzip代表子集",
    "included_directory": f"{REL}/startup_bayesian/",
    "scope_note_zh": "每类标签与单台物理电机身份完全混杂；论文25条与公开43条没有文件映射。后验预测增强是否每split只拟合训练集无法从公开代码审计，K=10也未做嵌套选择。",
    "ai_model_zh": "Bayesian B-spline生成模型、半监督Bayesian GMM、logistic与soft-max回归",
    "tested_protocol_or_result_zh": "论文用25条频谱(6/9/10)、100次随机留出、4链×1000 post-warmup；先对100次概率取均值再阈值时GMM二/三分类均25/25，logistic 22/25、soft-max 20/25；不是普通逐次test accuracy。",
    "evidence_type_zh": "MDPI全文、Zenodo完整原件/元数据、频谱计数与Table 1逐样本概率复核",
    "ai_evidence_url": "https://doi.org/10.3390/en19051328",
})

assert all(set(row) == set(dataset_fields) for row in new_datasets)
dataset_rows.extend(new_datasets)


manufacturing_paper = read_one(BATCH / "ai4i_leakage_controlled" / "proposed_papers.csv")
new_papers = [manufacturing_paper]

new_papers.append({
    "paper_id": "P99",
    "domain_zh": "智能制造",
    "title": "A robotics- and machine learning-integrated workflow for discovering all-natural plastic substitutes",
    "authors_bibtex": "Li, Yang and Sose, Abhishek Tejrao and Chen, Tianle and Chen, Po-Yen",
    "venue": "Nature Protocols",
    "publication_type": "protocol",
    "primary_date": "2026-11-16",
    "date_type_zh": "Version of Record",
    "revision_date": "",
    "identifier": "10.1038/s41596-026-01449-4",
    "dataset_ids": "D111",
    "canonical_url": "https://doi.org/10.1038/s41596-026-01449-4",
    "publisher_or_fulltext_url": "https://www.nature.com/articles/s41596-026-01449-4",
    "pdf_url": "https://www.nature.com/articles/s41596-026-01449-4.pdf",
    "method_zh": "把2024年Nature Nanotechnology首次报告的OT-2机器人+SVM/ANN实验整理为可执行protocol：286个可行域膜、14轮主动学习/135个膜、多属性正反向设计。",
    "limitation_zh": "实际AI实验首次发表于2024年(10.1038/s41565-024-01635-z)，2026是新protocol/复现包。当前公开active-learning test的15/15组成全部在train中且标签可由训练行变换复原；固定记录也没有protocol所称Python代码。",
})

mechanical_paper = read_one(BATCH / "vibration_rms_forecasting" / "proposed_paper_row.csv")
new_papers.append({
    "paper_id": "P100",
    "domain_zh": mechanical_paper["domain_zh"],
    "title": mechanical_paper["title"].replace("Statistical Deep", "Statistical, Deep"),
    "authors_bibtex": mechanical_paper["authors"].replace("; ", " and "),
    "venue": mechanical_paper["venue"],
    "publication_type": mechanical_paper["type"],
    "primary_date": mechanical_paper["primary_date"],
    "date_type_zh": mechanical_paper["date_basis"],
    "revision_date": "",
    "identifier": mechanical_paper["doi"],
    "dataset_ids": "D112",
    "canonical_url": "https://doi.org/10.3390/s26165118",
    "publisher_or_fulltext_url": "https://www.mdpi.com/1424-8220/26/16/5118",
    "pdf_url": "https://www.mdpi.com/1424-8220/26/16/5118/pdf",
    "method_zh": mechanical_paper["experiment_summary"],
    "limitation_zh": mechanical_paper["limitations"],
})

sparc_paper = read_one(BATCH / "sparc_lrc" / "paper_candidate.csv")
new_papers.append({
    "paper_id": "P101",
    "domain_zh": sparc_paper["domain_zh"],
    "title": sparc_paper["title"],
    "authors_bibtex": sparc_paper["authors"].replace("; ", " and "),
    "venue": sparc_paper["venue"],
    "publication_type": sparc_paper["type"],
    "primary_date": sparc_paper["primary_date"],
    "date_type_zh": sparc_paper["date_basis"],
    "revision_date": "",
    "identifier": sparc_paper["doi_or_identifier"],
    "dataset_ids": "D114",
    "canonical_url": "https://arxiv.org/abs/2611.15443v1",
    "publisher_or_fulltext_url": "https://arxiv.org/html/2611.15443v1",
    "pdf_url": "https://arxiv.org/pdf/2611.15443v1",
    "method_zh": "SuperOdom/SuperLoc状态估计、RB-TRG地形风险图与A*在真实救援竞赛场地自主导航；平坦配置100%，倾斜配置7/10。",
    "limitation_zh": sparc_paper["limitations"],
})

new_papers.append({
    "paper_id": "P102",
    "domain_zh": "机电一体化",
    "title": "Bayesian Gaussian Mixture Model Classifier for Fault Detection in Induction Motors Using Start-Up Current Analysis",
    "authors_bibtex": "Jarzyna, Kacper and Rad, Michał and Piątek, Paweł and Baranowski, Jerzy",
    "venue": "Energies",
    "publication_type": "journal",
    "primary_date": "2026-03-06",
    "date_type_zh": "Version of Record",
    "revision_date": "",
    "identifier": "10.3390/en19051328",
    "dataset_ids": "D115",
    "canonical_url": "https://doi.org/10.3390/en19051328",
    "publisher_or_fulltext_url": "https://www.mdpi.com/1996-1073/19/5/1328",
    "pdf_url": "https://www.mdpi.com/1996-1073/19/5/1328/pdf",
    "method_zh": "对25条启动电流频谱做Bayesian B-spline生成、半监督GMM及logistic/soft-max对照，100次随机留出并以posterior概率表达不确定性。",
    "limitation_zh": "每类只对应一台实体电机，无法检验跨电机泛化；25条论文样本没有公开文件映射，分类器/Stan代码、seed与逐split指标缺失，Table 1的25/25是100次概率均值阈值而非逐次准确率。",
})

assert all(set(row) == set(paper_fields) for row in new_papers)
paper_rows.extend(new_papers)

write_table(DATASETS, dataset_fields, dataset_rows)
write_table(PAPERS, paper_fields, paper_rows)
write_table(BATCH / "datasets_added.csv", dataset_fields, new_datasets)
write_table(BATCH / "papers_added.csv", paper_fields, new_papers)

print(f"integrated {len(new_datasets)} datasets and {len(new_papers)} papers")
