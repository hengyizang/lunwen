#!/usr/bin/env python3
"""Integrate the 20:06 Shanghai parallel research batch deterministically."""

from __future__ import annotations

import csv
from pathlib import Path


BATCH = Path(__file__).resolve().parent
PROJECT = BATCH.parents[2]
DATASETS = PROJECT / "datasets.csv"
PAPERS = PROJECT / "papers" / "papers.csv"
REL = "updates/2026-12-03/2006-parallel"
SNAPSHOT = "2026-12-03"


def read_table(path: Path):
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

target_datasets = [f"D{i}" for i in range(116, 121)]
target_papers = [f"P{i}" for i in range(103, 108)]
if any(i in dataset_by_id for i in target_datasets):
    raise SystemExit("target dataset ID already exists")
if any(i in paper_by_id for i in target_papers):
    raise SystemExit("target paper ID already exists")

# Independent official-source audit of the previous 19:34 batch.
assert dataset_by_id["D111"]["version_or_revision"] == "fixed record 20807885（无显式version）"
assert dataset_by_id["D111"]["first_release_date"] == "2026-06-23"
assert dataset_by_id["D111"]["version_release_date"] == "2026-11-24"
dataset_by_id["D111"]["version_or_revision"] = "v1；fixed record 20807885"
dataset_by_id["D111"]["first_release_date"] = "2026-11-16"
dataset_by_id["D111"]["version_release_date"] = "2026-11-16"
assert paper_by_id["P100"]["revision_date"] == ""
paper_by_id["P100"]["revision_date"] = "2026-08-13"
assert paper_by_id["P101"]["title"] == "SPARC: RoboCup Standard Platform for Autonomous Rescue Competition with Initial Datasets Software and Simulation Environments"
paper_by_id["P101"]["title"] = "SPARC: RoboCup Standard Platform for Autonomous Rescue Competition with Initial Datasets, Software, and Simulation Environments"


def blank_dataset(**values: str) -> dict[str, str]:
    row = {field: "" for field in dataset_fields}
    row.update(values)
    return row


def blank_paper(**values: str) -> dict[str, str]:
    row = {field: "" for field in paper_fields}
    row.update(values)
    return row


new_datasets = [
    blank_dataset(
        dataset_id="D116", domain_zh="智能制造",
        dataset_title="Multimodal Worker Activity Recognition Datasets for Manufacturing: RTLS and IMU",
        official_url="https://zenodo.org/records/23266446", doi="10.5281/zenodo.23266446",
        version_or_revision="fixed record 23266446（无显式version）", first_release_date="2026-10-09",
        version_release_date="2026-10-09", repository_snapshot_date=SNAPSHOT,
        data_origin_zh="真实可重构制造布局RTLS与泵装配可穿戴传感实验", count="2030016",
        unit_zh="公开CSV样本行：Gross 814065；Fine 1215951（完整装配655212+隔离操作560739）；完整装配边界实际49条",
        dataset_license="CC BY 4.0", paper_id="P103",
        relationship_zh="2026-10-09数据配2026-10-21论文；record updated 10-20仅作元数据修改另记",
        access_zh="82946920-byte官方ZIP不重复镜像；完整下载核验MD5/SHA-256/CRC并交付按类代表子集与完整清单",
        included_directory=f"{REL}/war_imu_rtls/",
        scope_note_zh="Gross精确Split sheet为空；Fine按day留出但同操作者跨集合，隔离操作随机重复70/15/15无manifest/seed；论文称50次而range只有49；公开Fine列无显式第二IMU/RFID；phil_recording5标签列误名Var9",
        ai_model_zh="Industrial DBscan/LSTM/RF；Transformer/ResNet/SqueezeNet",
        tested_protocol_or_result_zh="Gross aggregate micro-F1 87/86/82%；Fine macro-F1 82.0/84.3/85.2%；Gross Travel F1仅52/48/29%；单seed且Transformer与CNN输入表示不同",
        evidence_type_zh="MDPI出版全文+Zenodo固定API/完整原件+独立逐文件和表格审计",
        ai_evidence_url="https://doi.org/10.3390/s26206665",
    ),
    blank_dataset(
        dataset_id="D117", domain_zh="机器人",
        dataset_title="Measurement and analysis archive for training-free VLA inference-budget reduction v1.2.0",
        official_url="https://zenodo.org/records/23610014", doi="10.5281/zenodo.23610014",
        version_or_revision="v1.2.0（官方文件名/包内.zenodo.json；API version为空）；fixed record 23610014",
        first_release_date="2026-10-24", version_release_date="2026-10-24", repository_snapshot_date=SNAPSHOT,
        data_origin_zh="SmolVLA与π0.5在LIBERO/Meta-World仿真闭环操作的逐episode结果、状态审计、延迟与能耗测量",
        count="59646", unit_zh="存储episode outcome；873个eval_info（838 LIBERO+35 Meta-World）",
        dataset_license="生成评估数据/报告CC BY 4.0；代码Apache-2.0；外部模型/资产沿用上游条款",
        paper_id="P104", relationship_zh="2026-10-24 v1.2.0数据配2026-11-04论文；展示页722 grids为旧文字，实包873",
        access_zh="官方tar.gz 5794598 bytes不重复镜像；保留固定元数据、完整manifest及B1+B2全部40 cell/4000 outcome代表原件",
        included_directory=f"{REL}/vla_inference_budget/",
        scope_note_zh="仅仿真无实体机器人；B1状态10–19与探索选择最高状态18部分重叠；修订分析复用部分episode/state；联合S4/K10在B2-only与B2+B3的-5pp非劣界均未通过",
        ai_model_zh="SmolVLA；π0.5；training-free denoising-step、masked-prefix与execution-horizon配置",
        tested_protocol_or_result_zh="三个共同主要比较各800配对episode；重算成功率61.25→66.75%、61.25→64.125%、89.25→89.375%；预测延迟降约56–58%，但不是实体端到端任务时延",
        evidence_type_zh="MDPI全文+Zenodo v1.2.0完整档案/manifest+逐episode独立重算与状态重合审计",
        ai_evidence_url="https://doi.org/10.3390/robotics15110227",
    ),
    blank_dataset(
        dataset_id="D118", domain_zh="机电一体化", dataset_title="DUDU-BLDC 1.5",
        official_url="https://zenodo.org/records/21776488", doi="10.5281/zenodo.21776488",
        version_or_revision="v1.0.0；fixed record 21776488", first_release_date="2026-08-03",
        version_release_date="2026-08-03", repository_snapshot_date=SNAPSHOT,
        data_origin_zh="2026-03-09真实台架五台Fein EC48 BLDC电机、每台两条件、每条件五次记录",
        count="50", unit_zh="原始记录；5台物理电机；20kHz×9通道；处理后400窗/26工程特征",
        dataset_license="CC BY 4.0", paper_id="P106",
        relationship_zh="2026新DUDU-BLDC 1.5确认数据配2026-09-07论文；旧DUDU-BLDC v1探索结果另行区分",
        access_zh="121477675-byte官方ZIP完整下载核验MD5/SHA-256及内部141/141校验；交付官方处理表/代码和10个电机×条件原始片段",
        included_directory=f"{REL}/dudu_bldc_15/",
        scope_note_zh="400窗嵌套在50记录，必须按recording_id分组；电气状态与电机群完全混杂，三项电气对比只能探索；motor-held-out仅5台且4/5为chance",
        ai_model_zh="ReliefF/mRMR/LASSO/Bayesian ARD logistic特征排序与分类",
        tested_protocol_or_result_zh="嵌套五折recording-grouped×3重复；同电机两任务BAcc 0.760/0.758，motor-held-out降到0.500/0.554",
        evidence_type_zh="MDPI全文+Zenodo完整原件/内部哈希+记录级与电机级独立审计",
        ai_evidence_url="https://doi.org/10.3390/machines14091019",
    ),
    blank_dataset(
        dataset_id="D119", domain_zh="机器人",
        dataset_title="From Registration to Manipulation: Offline and Robotic Experiment Results",
        official_url="https://zenodo.org/records/22874375", doi="10.5281/zenodo.22874375",
        version_or_revision="fixed record 22874375；无显式version字符串", first_release_date="2026-09-22",
        version_release_date="2026-09-22", repository_snapshot_date=SNAPSHOT,
        data_origin_zh="GraspClutter6D离线注册结果与UR10e真实抓取放置试验", count="3794700",
        unit_zh="方法×object-instance结果行（5×758940）；共同输入上限1000场景；另有96次实体trial",
        dataset_license="Zenodo归档CC BY 4.0；外部GraspClutter6D/软件/未发布权重沿用上游条款",
        paper_id="", relationship_zh="数据记录关联ASME Letters in Translational Robotics 2026但官方README仍写paper DOI not published yet；只建数据条目",
        access_zh="1832626159-byte官方ZIP不镜像；Range解析4601成员并完整提取96 trial、参数/计时与500行离线代表子集",
        included_directory=f"{REL}/registration_to_manipulation/",
        scope_note_zh="无隐藏split；五方法共享758940输入且行不独立；网络训练数据/权重未发布，训练重合不可审；实体仅单UR10e/相机/站点、8对象、每cell 3次",
        ai_model_zh="PPF、FPFH+TEASER++、3DSmoothNet+TEASER++、GMCNet、OMNet及共同ICP",
        tested_protocol_or_result_zh="官方Completed实为grasp_success：PPF 25/48、GMCNet 10/48；逐trial placement_success仅18/48和8/48，差额均为placement_retreat_failed",
        evidence_type_zh="Zenodo/DataCite固定元数据、官方ZIP中央目录/CRC、96 trial逐文件重算与五方法代表行",
        ai_evidence_url="https://zenodo.org/records/22874375",
    ),
    blank_dataset(
        dataset_id="D120", domain_zh="智能制造",
        dataset_title="Multi-Sensor and MTConnect (MSM) dataset of metal cutting anomaly in milling",
        official_url="https://doi.org/10.34740/kaggle/ds/8392825", doi="10.34740/kaggle/ds/8392825",
        version_or_revision="Kaggle v2；设备名拼写修正，原始传感未变", first_release_date="v1精确时间未由当前API公开",
        version_release_date="2026-03-13", repository_snapshot_date=SNAPSHOT,
        data_origin_zh="实验室与工业CNC铣削的多传感器/MTConnect真实数据；P107实际使用两台实验机",
        count="2512", unit_zh="P107使用的切削路径：imi_vmx30ui 927/19实验，imi_vm20i 1585/37实验；完整MSM含3台CNC、8h12m23s总时长/4h44m38s切削",
        dataset_license="CC BY 4.0", paper_id="P107",
        relationship_zh="2026-03当前v2数据与2026-04-24数据论文，配2026-10-24 HBAF新实验；HBAF没有新采集原始数据",
        access_zh="v2 ZIP 14203163495 bytes、API totalBytes 40412136430，不镜像全包；交付56个label.csv、路径级清洗表、两机完整MTConnect代表原件及元数据/校验和",
        included_directory=f"{REL}/hbaf_msm/",
        scope_note_zh="按实验隔离避免路径级泄漏；外机结构曾被查看且不是严格source-only；当前作者输出仅复现开发阶段，不声称现行Internal/External，最终冻结评估不能从已提交产物直接端到端重跑；代码无软件许可",
        ai_model_zh="HBAF（calibrated TabM+GaussianNB）及17种独立/融合/树/时序对照",
        tested_protocol_or_result_zh="开发563路径/11实验、5×3外层；历史验证192/3、冻结内部172/5、跨机1585/37；HBAF MCC/PR-AUC 0.6383/0.8552→内部0.4587/0.5820→跨机0.1040/0.2809，XGBoost跨机0.4068/0.8138",
        evidence_type_zh="MDPI出版全文/补充材料+Scientific Data全文+Kaggle v2元数据与原始标签/MTConnect抽取审计",
        ai_evidence_url="https://doi.org/10.3390/a19110915",
    ),
]

new_papers = [
    blank_paper(
        paper_id="P103", domain_zh="智能制造",
        title="A Multimodal IMU-RTLS Manufacturing Motion Dataset for Worker Activity Recognition",
        authors_bibtex="Sbaragli, Andrea and Nardello, Matteo", venue="Sensors", publication_type="journal",
        primary_date="2026-10-21", date_type_zh="出版方上线日期", identifier="10.3390/s26206665",
        dataset_ids="D116", canonical_url="https://doi.org/10.3390/s26206665",
        publisher_or_fulltext_url="https://www.mdpi.com/1424-8220/26/20/6665",
        pdf_url="https://www.mdpi.com/1424-8220/26/20/6665/pdf",
        method_zh="Gross真实RTLS比较Industrial DBscan/LSTM/RF；Fine泵装配比较Transformer/ResNet/SqueezeNet；报告总体和逐类F1及成组划分原则。",
        limitation_zh="Gross精确Split sheet为空；Fine边界只有49而非50次完整装配，公开文件无显式第二IMU/RFID；隔离操作无manifest/seed；单seed且输入表示不同。",
    ),
    blank_paper(
        paper_id="P104", domain_zh="机器人",
        title="Training-Free Inference-Budget Reduction in Flow-Matching Vision–Language–Action Models for Robot Manipulation: An Evaluation Against a Prespecified Task-Success Margin",
        authors_bibtex="Lee, Jungwoo and Lee, Jong-Deuk and Choi, Young-Ho and Chung, Goobong",
        venue="Robotics", publication_type="journal", primary_date="2026-11-04", date_type_zh="出版方上线日期",
        identifier="10.3390/robotics15110227", dataset_ids="D117",
        canonical_url="https://doi.org/10.3390/robotics15110227",
        publisher_or_fulltext_url="https://www.mdpi.com/2218-6581/15/11/227",
        pdf_url="https://www.mdpi.com/2218-6581/15/11/227/pdf",
        method_zh="SmolVLA与π0.5三个training-free推理配置各做800配对LIBERO闭环episode，以预设-5pp非劣界评估成功率并测量延迟/能耗。",
        limitation_zh="仅仿真；首确认block部分与探索状态范围重叠，修订结果复用episode/state；联合配置在部分独立block未通过界限；延迟不是实体全循环任务耗时。",
    ),
    blank_paper(
        paper_id="P105", domain_zh="机械",
        title="Architectural Behavior in Cross-Rig and Few-Shot Bearing Fault Diagnosis: A Controlled Multidataset Study with MLBA-Net as a Lightweight Reference Model",
        authors_bibtex="Zhao, Chenhui and Leong, Wai Yie", venue="Machines", publication_type="journal",
        primary_date="2026-12-01", date_type_zh="Version of Record/出版方上传日", revision_date="2026-12-01",
        identifier="10.3390/machines14121429", dataset_ids="",
        canonical_url="https://doi.org/10.3390/machines14121429",
        publisher_or_fulltext_url="https://www.mdpi.com/2075-1702/14/12/1429",
        pdf_url="https://www.mdpi.com/2075-1702/14/12/1429/pdf",
        method_zh="九架构在旧CWRU/PU/SEU数据上做六向跨台架迁移，k=0/1/5/10/20目标窗、10配对种子；补充包可复核216个端点模型对。",
        limitation_zh="主单位是同录制1024点窗而非独立机器；PU物理轴承留出仅单一三轴承split/3种子且训练量3840 vs 4800不等；原始信号许可不统一，补充包不是完整重训档案。",
    ),
    blank_paper(
        paper_id="P106", domain_zh="机电一体化",
        title="Stable and Compact Diagnostic Signatures for Demagnetization-Related Faults in BLDC/PMSM Drives: Evidence from Two Measurement Campaigns",
        authors_bibtex="Piątek, Agnieszka and Baranowski, Jerzy", venue="Machines", publication_type="journal",
        primary_date="2026-09-07", date_type_zh="Version of Record", identifier="10.3390/machines14091019",
        dataset_ids="D118", canonical_url="https://doi.org/10.3390/machines14091019",
        publisher_or_fulltext_url="https://www.mdpi.com/2075-1702/14/9/1019",
        pdf_url="https://www.mdpi.com/2075-1702/14/9/1019/pdf",
        method_zh="在新DUDU-BLDC 1.5上以四类特征排序器做五个二分类任务，嵌套五折recording-grouped×3，并单独报告motor-held-out。",
        limitation_zh="每记录8窗不是独立实验；电气故障状态与电机身份完全混杂；跨电机仅5台且多数为chance，不能把记录级0.76解释为未见电机泛化。",
    ),
    blank_paper(
        paper_id="P107", domain_zh="智能制造",
        title="Bayesian Monitoring of Milling Processes: Experiment-Disjoint Evaluation and Cross-Machine Diagnostics",
        authors_bibtex="Shayakhmetova, Assem and Tasbolatuly, Nurbolat and Taganova, Guldana and Dossanov, Nurbay and Shurenov, Marat and Bissarinova, Aigul and Issimov, Nurdaulet and Karakhanova, Gulnur",
        venue="Algorithms", publication_type="journal", primary_date="2026-10-24", date_type_zh="出版方上线日期",
        identifier="10.3390/a19110915", dataset_ids="D120",
        canonical_url="https://doi.org/10.3390/a19110915",
        publisher_or_fulltext_url="https://www.mdpi.com/1999-4893/19/11/915",
        pdf_url="https://www.mdpi.com/1999-4893/19/11/915/pdf",
        method_zh="对MSM切削路径做实验级隔离的HBAF/17对照评估：开发5×3嵌套外层，冻结内部与跨机器诊断同时报告判别、校准和负结果。",
        limitation_zh="跨机器域结构及历史结果曾被查看，不是严格独立source-only确认；跨机HBAF显著退化且不优于树模型；作者当前产物只复现开发阶段，软件无明确许可。",
    ),
]

assert all(set(row) == set(dataset_fields) for row in new_datasets)
assert all(set(row) == set(paper_fields) for row in new_papers)
dataset_rows.extend(new_datasets)
paper_rows.extend(new_papers)
write_table(DATASETS, dataset_fields, dataset_rows)
write_table(PAPERS, paper_fields, paper_rows)
write_table(BATCH / "datasets_added.csv", dataset_fields, new_datasets)
write_table(BATCH / "papers_added.csv", paper_fields, new_papers)

correction_fields, corrections = read_table(BATCH / "core_corrections" / "corrections.csv")
write_table(BATCH / "corrections.csv", correction_fields, corrections)
print({"datasets": len(dataset_rows), "papers": len(paper_rows), "added_datasets": target_datasets, "added_papers": target_papers})
