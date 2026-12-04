#!/usr/bin/env python3
"""Write the 14:58 batch tables and append them idempotently to the core indexes."""
from __future__ import annotations

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]

DATASET_FIELDS = [
    "dataset_id", "domain_zh", "dataset_title", "official_url", "doi",
    "version_or_revision", "first_release_date", "version_release_date",
    "repository_snapshot_date", "data_origin_zh", "count", "unit_zh",
    "dataset_license", "paper_id", "relationship_zh", "access_zh",
    "included_directory", "scope_note_zh", "ai_model_zh",
    "tested_protocol_or_result_zh", "evidence_type_zh", "ai_evidence_url",
]
PAPER_FIELDS = [
    "paper_id", "domain_zh", "title", "authors_bibtex", "venue",
    "publication_type", "primary_date", "date_type_zh", "revision_date",
    "identifier", "dataset_ids", "canonical_url", "publisher_or_fulltext_url",
    "pdf_url", "method_zh", "limitation_zh",
]

DATASETS = [
    {
        "dataset_id": "D200", "domain_zh": "机械",
        "dataset_title": "Equal-budget BWB surrogate-search benchmark v3",
        "official_url": "https://doi.org/10.5281/zenodo.24769863",
        "doi": "10.5281/zenodo.24769863",
        "version_or_revision": "Zenodo v3；实质取代2026-09-22 v1与2026-11-17 v2",
        "first_release_date": "2026-09-22", "version_release_date": "2026-12-04",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "14变量无尾BWB概念设计仿真；VLM/质量/任务管线，另有Euler校准和RANS排序检查",
        "count": "10087 / 31483 / 32 / 5",
        "unit_zh": "原始campaign evaluations / 111条headline runs的有序评估行 / Euler designs / RANS arm champions；数据代码ZIP 1990文件",
        "dataset_license": "数据、稿件、图CC BY 4.0；代码MIT（官方README声明）",
        "paper_id": "P192",
        "relationship_zh": "同一v3 Zenodo记录同时发布预印本和数据代码；该DOI是记录DOI而非期刊DOI",
        "access_zh": "data_and_code.zip 97120585 bytes、MD5 e28909faa89ba660d67088ed1da147df；另有2.23GB CFD解文件。保存200行分层子集、8条代表run及完整汇总/校准",
        "included_directory": "updates/2026-12-04/1458-parallel/bwb_equal_budget/",
        "scope_note_zh": "所有策略共享9800设计pool，headline不把它当独立run；run/seed才是策略比较单位。AL与AL-R各一run提前耗尽仍纳入。Euler为20拟合+12留出；RANS仅五个策略冠军且无飞行/实体验证。v3撤回旧版关于surrogate独立增益、clamp效果和交叉求解器验证的过强主张。",
        "ai_model_zh": "5成员MLP ensemble主动学习+随机森林可行性权重；TuRBO-1 Gaussian process；无代理adaptive/static local search；LHS/Uniform",
        "tested_protocol_or_result_zh": "等预算287次：TuRBO 396.8±4.4km(n=20)，AL-R 391.5±6.6(n=20)，差5.3km、bootstrap 95% CI[2.2,8.8]；原AL 385.0±10.4与无代理adapt10 386.1±6.3不可区分。3.5mm Euler 12留出RMSE .0033，五冠军RANS保持排序但只属一致性检查。",
        "evidence_type_zh": "Zenodo v3完整run histories、源码、预印本/补充材料、Euler与RANS设置；本地MD5和代表行复核",
        "ai_evidence_url": "https://doi.org/10.5281/zenodo.24769863",
    },
    {
        "dataset_id": "D201", "domain_zh": "机械",
        "dataset_title": "Fluid-saturated granite elastic dispersion and attenuation measurements",
        "official_url": "https://doi.org/10.5281/zenodo.14182650",
        "doi": "10.5281/zenodo.14182650",
        "version_or_revision": "记录未声明version；Published 2024-11-18，技术元数据2025-06-13修改",
        "first_release_date": "2024-11-18", "version_release_date": "2025-06-13",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "三块Stanstead granite在水/甘油饱和及干燥条件下的频率相关弹性与衰减实测",
        "count": "10 / 172862", "unit_zh": "XLSX files / bytes；RPM-GPT使用18 sheets、34 curves、530 frequency records",
        "dataset_license": "CC BY 4.0", "paper_id": "P193",
        "relationship_zh": "2024旧实验数据配2026 RPM-GPT新论文；数据公开日不写成论文日",
        "access_zh": "完整10个官方XLSX已保存且逐文件MD5与Zenodo一致；另保存5个饱和workbook的314行可靠频带清洗表和可重建脚本",
        "included_directory": "updates/2026-12-04/1458-parallel/rpm_gpt/",
        "scope_note_zh": "约60:20:20频带划分发生在同一curve/specimen内，只证明频率插值/外推而非未见试样泛化；GR025两测点仍属于同一物理试样。",
        "ai_model_zh": "RPM-GPT自回归Transformer程序生成器与紧凑方程生成器",
        "tested_protocol_or_result_zh": "34条实测曲线四组测试中，Gurevich squirt-flow对Young模量均优于训练中位数基线，但extensional loss四组均更差；不利结果保留。",
        "evidence_type_zh": "arXiv全文、Zenodo官方10文件、逐文件MD5、314行清洗重建",
        "ai_evidence_url": "https://arxiv.org/abs/2612.05964v1",
    },
    {
        "dataset_id": "D202", "domain_zh": "机械",
        "dataset_title": "IBDP four-well logs and reference-model bundle (Mendeley Data)",
        "official_url": "https://data.mendeley.com/datasets/b47nz2g3gb/2",
        "doi": "10.17632/b47nz2g3gb.2", "version_or_revision": "Mendeley Data v2",
        "first_release_date": "2023-09-07", "version_release_date": "2024-03-08",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "Illinois Basin–Decatur Project四井logs/reference model；原包为2023/2024地统计反演研究发布",
        "count": "15753", "unit_zh": "RPM-GPT筛选后的depth samples：CCS1 4169、CCS2 3834、VW1 3990、VW2 3760；官方单ZIP约5.86GB",
        "dataset_license": "CC BY 4.0", "paper_id": "P193",
        "relationship_zh": "2023 v1/2024 v2旧数据配2026 RPM-GPT；原数据包本身另有autoencoder/geostatistical inversion用途",
        "access_zh": "官方5.86GB入口保留；未把大包镜像进Git",
        "included_directory": "updates/2026-12-04/1458-parallel/rpm_gpt/",
        "scope_note_zh": "CCS1/CCS2用于拟合与选择，VW1/VW2完全留出；独立测试单位是2口井而非7750个强相关深度点。",
        "ai_model_zh": "RPM-GPT Transformer方程发现、系数拟合与复杂度/验证误差排序",
        "tested_protocol_or_result_zh": "上部P波加入gamma-ray proxy使跨训练井R² .055→.594；VW1/VW2 RMSE 313/278m/s。下部S波test-well corr .943/.930、RMSE 152/171m/s；中部S波R²约-1.17至-1.07。",
        "evidence_type_zh": "arXiv全文、Mendeley v2/DataCite版本与许可元数据",
        "ai_evidence_url": "https://arxiv.org/abs/2612.05964v1",
    },
    {
        "dataset_id": "D203", "domain_zh": "机械",
        "dataset_title": "Illinois Basin–Decatur Project data collection (SINTEF/NIRD)",
        "official_url": "https://archive.sigma2.no/dataset/E762ED7F-26CD-41C0-8401-794FD37AEDEA",
        "doi": "10.11582/2022.00017", "version_or_revision": "IBDP v1；官方页last modified 2025-12-25",
        "first_release_date": "2022-03-09", "version_release_date": "2025-12-25",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "Decatur CCS场地地震、井日志、Petrel tops与CCS1矿物解释等原始/解释数据",
        "count": "67.5", "unit_zh": "GB archive；RPM-GPT现场实验使用四井及训练井formation/mineral information",
        "dataset_license": "IBDP定制许可（基于CC BY 4.0；可使用/改编/共享，原Licensed Material不得出售；需署名与DOI）",
        "paper_id": "P193", "relationship_zh": "2022旧机构归档配2026 RPM-GPT；与Mendeley处理包分别列出",
        "access_zh": "67.5GB官方NIRD入口和许可页保留；未镜像大包",
        "included_directory": "updates/2026-12-04/1458-parallel/rpm_gpt/",
        "scope_note_zh": "现场评估只含两口留出井；同井深度点强相关。固定结构后跨井测试优于同曲线随机行拆分，但仍不支持跨场地泛化。",
        "ai_model_zh": "RPM-GPT显式方程生成、velocity prediction与porosity inversion",
        "tested_protocol_or_result_zh": "zonal stiff-sand在VW1/VW2孔隙度RMSE 1.93/2.17 percentage points；结构与参数均先在训练井固定。",
        "evidence_type_zh": "SINTEF/NIRD机构归档、定制许可原文、arXiv全文",
        "ai_evidence_url": "https://arxiv.org/abs/2612.05964v1",
    },
    {
        "dataset_id": "D204", "domain_zh": "机器人", "dataset_title": "TacFiLM contact-rich manipulation demonstrations",
        "official_url": "https://huggingface.co/datasets/cmori7/TacFiLM-dataset/tree/d2c3c630818e96f5a63d4120814348cf74ec8208",
        "doi": "", "version_or_revision": "fixed commit d2c3c630818e96f5a63d4120814348cf74ec8208；四个TFDS 1.0.0",
        "first_release_date": "2026-12-03", "version_release_date": "2026-12-03", "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "Franka Panda四个接触任务的成功遥操作示范；RGB、双DIGIT触觉、EEF状态、动作和语言",
        "count": "348 / 108 / 9795382842", "unit_zh": "episodes / files / bytes；279 train、69 val",
        "dataset_license": "CC BY 4.0（数据卡声明；固定树无独立LICENSE文件）", "paper_id": "P194",
        "relationship_zh": "ECCV论文2026-09上线，数据固定快照2026-12-03 UTC首次公开；旧论文配新数据分列",
        "access_zh": "9.80GB完整数据留官方HF；保存数据卡、108文件固定树库存与四个dataset_info.json",
        "included_directory": "updates/2026-12-04/1458-parallel/tacfilm/",
        "scope_note_zh": "公开train/val按episode但无seed、采集批次或操作者分组；同硬件/场景/固定指令相关。论文写每任务80示范=320，当前包为62/102/102/82=348，无法证明逐条等同论文训练集。val不是论文真实机器人test，OOD rollout未公开。",
        "ai_model_zh": "OpenVLA-OFT；TactileConcat；Cross-Attn；TacFiLM（FiLM融合视觉与预训练触觉表征）",
        "tested_protocol_or_result_zh": "1020次真实机器人rollout：ID平均成功率TacFiLM 86.67% vs 58.10/64.76/48.00%；OOD 86.67% vs 54.67/73.33/49.33%。",
        "evidence_type_zh": "Springer/ECCV论文、arXiv v2全文、HF固定树和四个TFDS元数据",
        "ai_evidence_url": "https://doi.org/10.1007/978-3-032-37092-1_2",
    },
    {
        "dataset_id": "D205", "domain_zh": "智能制造",
        "dataset_title": "L-PBF in-situ optical-tomography defect detection code and data",
        "official_url": "https://doi.org/10.5281/zenodo.24811619", "doi": "10.5281/zenodo.24811619",
        "version_or_revision": "首版记录；未声明version", "first_release_date": "2026-12-04", "version_release_date": "2026-12-04",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "L-PBF光学层析像素级缺陷数据、训练模型、预测、校准与已执行notebook",
        "count": "690 / 1590", "unit_zh": "development layer images from 6 specimens / final evaluation layers from 12 independent specimens；125µm/pixel",
        "dataset_license": "CC BY 4.0", "paper_id": "",
        "relationship_zh": "Zenodo数据/软件工件自身含实际AI实验；记录要求引用associated publication但当前元数据未给可核文章DOI，故不虚构论文条目",
        "access_zh": "官方ZIP 6193524730 bytes、MD5 49280da93b7b5825b3048bb18ab90432；保存官方README和record元数据，不镜像6.19GB",
        "included_directory": "updates/2026-12-04/1458-parallel/lpbf_noctus/",
        "scope_note_zh": "开发集6试件的80:20按层划分会让相邻层跨train/val，验证可能乐观；最终指标来自另12个物理试件，独立性更强。像素/层不能替代物理试件作为泛化单位。",
        "ai_model_zh": "NoCTUS CNN（BCE/wBCE/BCE+soft-IoU）、SVM、Random Forest",
        "tested_protocol_or_result_zh": "独立12试件上CNN-BCE accuracy 99.47%、balanced accuracy 87.71%、macro-F1 91.38%、mIoU 85.22%、ROC-AUC 99.23%；a90/95=432.9µm，FCR上95%=13.22/10万。",
        "evidence_type_zh": "Zenodo官方记录/README、四个已执行notebook与冻结模型/结果的文件描述；平台MD5",
        "ai_evidence_url": "https://doi.org/10.5281/zenodo.24811619",
    },
]

PAPERS = [
    {
        "paper_id": "P192", "domain_zh": "机械",
        "title": "Equal-Budget Benchmark of Surrogate-Assisted Search Strategies for Conceptual Design of a Tailless Blended-Wing-Body UAV with an Euler-Calibrated Stability Constraint",
        "authors_bibtex": "Atrey, Mudit", "venue": "Zenodo", "publication_type": "preprint",
        "primary_date": "2026-09-22", "date_type_zh": "Zenodo v1 first release",
        "revision_date": "2026-12-04 Zenodo v3 substantive supersession", "identifier": "10.5281/zenodo.24769863",
        "dataset_ids": "D200", "canonical_url": "https://doi.org/10.5281/zenodo.24769863",
        "publisher_or_fulltext_url": "https://zenodo.org/records/24769863",
        "pdf_url": "https://zenodo.org/records/24769863/files/Atrey_EqualBudget_BWB_preprint.pdf",
        "method_zh": "在共享BWB设计pool后，以相同287次评价预算比较八种代理和非代理搜索，并用20+12个Euler设计及五个RANS冠军做稳定性/排序检查。",
        "limitation_zh": "大pool占总评估97%，RANS只选择每臂冠军且不是独立物理验证；没有飞行/实机。v3明确撤回v1关于代理循环、clamp和交叉求解器验证的过强表述。",
    },
    {
        "paper_id": "P193", "domain_zh": "机械",
        "title": "RPM-GPT: Learning explicit rock-physics models from elastic observations",
        "authors_bibtex": "Xiong, Fansheng and Liu, Jiawei", "venue": "arXiv", "publication_type": "preprint",
        "primary_date": "2026-12-03", "date_type_zh": "arXiv v1 first submission", "revision_date": "",
        "identifier": "arXiv:2612.05964v1", "dataset_ids": "D201|D202|D203",
        "canonical_url": "https://arxiv.org/abs/2612.05964v1", "publisher_or_fulltext_url": "https://arxiv.org/abs/2612.05964v1",
        "pdf_url": "https://arxiv.org/pdf/2612.05964v1",
        "method_zh": "两个小型自回归Transformer从弹性观测生成显式程序/紧凑方程，再拟合系数并以验证误差与复杂度排序；做合成恢复、实测频响和四井跨井测试。",
        "limitation_zh": "664/675是训练语料中已有程序的恢复，不是未见family；实验室划分仍在同curve/specimen；现场只有2口独立test井。论文未公开代码或权重，复现等级为partial/medium。",
    },
    {
        "paper_id": "P194", "domain_zh": "机器人", "title": "Tactile Modality Fusion for Vision-Language-Action Models",
        "authors_bibtex": "Morissette, Charlotte and Abyaneh, Amin and Chang, Wei-Di and Houssaini, Anas and Meger, David and Lin, Hsiu-Chin and Tremblay, Jonathan and Dudek, Gregory",
        "venue": "European Conference on Computer Vision (ECCV)", "publication_type": "conference paper",
        "primary_date": "2026-09-11", "date_type_zh": "Springer online first",
        "revision_date": "2026-07-15 arXiv v2", "identifier": "10.1007/978-3-032-37092-1_2",
        "dataset_ids": "D204", "canonical_url": "https://doi.org/10.1007/978-3-032-37092-1_2",
        "publisher_or_fulltext_url": "https://link.springer.com/chapter/10.1007/978-3-032-37092-1_2",
        "pdf_url": "https://arxiv.org/pdf/2603.14604v2",
        "method_zh": "在OpenVLA-OFT共享骨干中以FiLM调制视觉特征融合预训练触觉表征，和vision-only、token concat与cross-attention做ID/OOD真实机器人对照。",
        "limitation_zh": "论文320 demos与12月固定数据快照348 episodes不一致；公开val不是1020次部署测试，OOD rollout/训练代码/checkpoint未发布，且训练划分未按采集批次或操作者隔离。",
    },
]

CANDIDATES = [
    ["FINEST", "机器人", "defer", "7500轨迹与仿真/实机实验完整，但作者项目页Dataset仍为Coming soon；无下载、许可、版本和固定split", "https://arxiv.org/abs/2612.04960v1"],
    ["RoboChrono", "机器人", "defer", "公开答案且无隐藏test；下一动作视觉消融仅降0.7pp，动作顺序先验明显，媒体本体也缺逐文件哈希", "https://arxiv.org/abs/2609.36605v1"],
    ["EgoProof", "机器人", "defer", "约75.7GB已开放但HF元数据无数据许可，三源视频再分发权未说明；公开答案还带污染风险", "https://arxiv.org/abs/2612.04816v1"],
    ["CADAgentBench", "机械", "defer", "200任务/11 agents但项目页Paper/Code/Tasks均Coming soon，无数据版本和许可", "https://arxiv.org/abs/2612.06015v1"],
    ["Wind2Damage", "机械", "defer", "event-held-out设计较好，但H3-L7 joined table和处理代码未公开，代码仅upon request", "https://arxiv.org/abs/2612.06178v1"],
    ["Neural energy pumping-damping", "机电一体化", "defer", "只有代码入口，无官方数据许可、冻结模型和硬件实验数据", "https://arxiv.org/abs/2612.03669v1"],
    ["TDL bearing diagnosis", "机电一体化", "exclude", "20 recordings切成18720重叠窗口并在同recording内做时间拆分；原始数据不可下载", "https://doi.org/10.3390/asi9120262"],
    ["AnoPrune", "智能制造", "defer", "有MMAD实测但代码未开放、MMAD未钉版本且多源许可异质", "https://arxiv.org/abs/2612.05432v1"],
    ["OWA-LAD", "智能制造", "defer", "代码只承诺开放；VID-AD视频帧未说明对象/会话隔离，近重复泄漏风险", "https://arxiv.org/abs/2612.04956v1"],
    ["MAPF warehouse artifact v1.0.0", "智能制造", "defer", "清单哈希通过但重复key成本/plan冲突；未逐条验解，缺.map/.scen和冻结BKS，上游要求等v1.1.0", "https://doi.org/10.5281/zenodo.24815737"],
]


def write_rows(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def append_unique(master: Path, fields: list[str], new_rows: list[dict[str, str]], key: str) -> None:
    with master.open(newline="", encoding="utf-8") as f:
        existing = list(csv.DictReader(f))
    ids = {row[key] for row in existing}
    additions = [row for row in new_rows if row[key] not in ids]
    if not additions:
        return
    with master.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writerows(additions)


def main() -> None:
    write_rows(HERE / "datasets_added.csv", DATASET_FIELDS, DATASETS)
    write_rows(HERE / "papers_added.csv", PAPER_FIELDS, PAPERS)
    with (HERE / "candidate_review.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["candidate", "direction", "decision", "reason", "official_entry"])
        w.writerows(CANDIDATES)
    append_unique(ROOT / "datasets.csv", DATASET_FIELDS, DATASETS, "dataset_id")
    append_unique(ROOT / "papers" / "papers.csv", PAPER_FIELDS, PAPERS, "paper_id")
    print("prepared 6 dataset rows, 3 paper rows, and 10 reviewed candidates")


if __name__ == "__main__":
    main()
