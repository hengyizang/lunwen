#!/usr/bin/env python3
"""Integrate the 21:59 Shanghai research batch deterministically."""

from __future__ import annotations

import csv
from pathlib import Path


BATCH = Path(__file__).resolve().parent
PROJECT = BATCH.parents[2]
DATASETS = PROJECT / "datasets.csv"
PAPERS = PROJECT / "papers" / "papers.csv"
NOTES = PROJECT / "papers" / "reading_notes_zh.md"
BIB = PROJECT / "papers" / "references.bib"
README = PROJECT / "README.md"
REL = "updates/2026-12-03/2159-parallel"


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

target_datasets = [f"D{i}" for i in range(121, 126)]
target_papers = [f"P{i}" for i in range(108, 111)]
if any(item in dataset_by_id for item in target_datasets):
    raise SystemExit("target dataset ID already exists")
if any(item in paper_by_id for item in target_papers):
    raise SystemExit("target paper ID already exists")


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
        dataset_id="D121", domain_zh="智能制造",
        dataset_title="Synthetic-Real Dataset for Single-Image 3D Manufacturing Inspection (representative release)",
        official_url="https://www.kaggle.com/datasets/hosseinkabir/synthetic-real-dataset",
        version_or_revision="Kaggle v1；dataset ID 11161739", first_release_date="2026-07-13",
        version_release_date="2026-07-13", repository_snapshot_date="2026-12-03",
        data_origin_zh="10个CAD模型与10个实体零件的作者代表包；论文完整训练/评测另用3700 CAD与50实体件",
        count="12595", unit_zh="ZIP成员；10 STL、11920 PNG、660 JPG、5 MP4；压缩5694852720 bytes",
        dataset_license="Kaggle标示Unknown；不在本仓库转发内容", paper_id="P33",
        relationship_zh="2026-07代表包配2026-11-20论文；论文数据URL用户名hosseinkar拼错，实际为hosseinkabir",
        access_zh="官方5.69GB ZIP保留入口；HTTP Range审计ZIP64中央目录、ETag/MD5与CRC32C，不复制无许可内容",
        included_directory=f"{REL}/single_image_3d_inspection_kaggle/",
        scope_note_zh="页面称2990 physical images无法与中央目录协调：原始输入2155，若含去背景副本为4310；代表包不能复现>15TB完整训练。合成划分按CAD身份，但真实图像架构选择未声明独立验证/测试",
        ai_model_zh="DINOv3 ViT-H特征提取器+Transformer回归头；比较ViT-B/16、EfficientNetV2-M、MobileNetV3-S与输入消融",
        tested_protocol_or_result_zh="3700 CAD×132视角；2960/740 CAD成组train/val并另留65 CAD测试；R²合成0.982、真实0.944；50实体件9940候选图，尺寸误差71/164 µm",
        evidence_type_zh="Nature出版全文+AIP PDF+Kaggle作者页/API+ZIP64中央目录独立审计",
        ai_evidence_url="https://doi.org/10.1038/s44334-026-00123-7",
    ),
    blank_dataset(
        dataset_id="D122", domain_zh="机器人", dataset_title="Swarm-Steward SAR artifacts v3.0",
        official_url="https://zenodo.org/records/23391026", doi="10.5281/zenodo.23391026",
        version_or_revision="v3.0；v2为实质更新，v3文件与v2相同仅更新落地页展示",
        first_release_date="2026-06-25", version_release_date="2026-10-15", repository_snapshot_date="2026-12-03",
        data_origin_zh="四源航空人员检测定义、YOLO26模型评测与12个真实户外UAV搜救案例摘要",
        count="3985", unit_zh="图像定义：3188 train、797 validation；9980 person boxes；另12现场案例/46条逐机摘要",
        dataset_license="发布表格/标签/脚本CC BY 4.0；权重AGPL-3.0；上游图片沿各源条款且未重分发",
        relationship_zh="配套SSRR 2026论文仍accepted/in press且无正式DOI；不误绑早期ICUAS基础论文",
        access_zh="完整记录1163433997 bytes；本批保留B/C/D小包与从1.16GB检测器ZIP经Range+CRC提取的18个评测/复现文件，不含权重/图片",
        included_directory=f"{REL}/swarm_steward_sar/",
        scope_note_zh="validation同时用于checkpoint选择和报告；NOMAD 100名actor中88名跨train/val；全源与单源训练量不等。现场候选在已知参考坐标后回溯选择，且UAV数量与高度/速度/地形混杂",
        ai_model_zh="五个四源YOLO26 n/s/m/l/x与20个单源专家",
        tested_protocol_or_result_zh="25模型×5目标=125评测；四源YOLO26l pooled mAP50–95=0.502236，单源专家0.070700–0.234501；现场操作员确认/UGV导航未量化",
        evidence_type_zh="Zenodo v3固定记录+马拉加大学机构页+官方小包/远程ZIP成员CRC+独立split/actor/指标审计",
        ai_evidence_url="https://zenodo.org/records/23391026",
    ),
    blank_dataset(
        dataset_id="D123", domain_zh="机械", dataset_title="Tool-augmented LLM bearing-diagnosis reproducibility artifact v1.3",
        official_url="https://zenodo.org/records/24069799", doi="10.5281/zenodo.24069799",
        version_or_revision="v1.3（文件/内部README；Zenodo API version为空）", first_release_date="2026-11-09",
        version_release_date="2026-11-09", repository_snapshot_date="2026-12-03",
        data_origin_zh="Paderborn与XJTU-SY旧轴承信号上的2026新规则校验LLM/经典诊断结果工件",
        count="360", unit_zh="测试case；33个测试轴承；主E1为220 case/18 bearings",
        dataset_license="结果/表/图CC BY 4.0；代码MIT；Paderborn原始信号CC BY-NC 4.0；XJTU-SY未见标准许可",
        paper_id="P108", relationship_zh="旧Paderborn/XJTU原始数据配2026-11-09工件和2026-11-23论文；v1.1/v1.2/v1.3实验阶段分开",
        access_zh="官方ZIP4544377 bytes、244 entries/205 files、CRC通过；本批合法保留结果表/冻结清单/元数据/许可，不转发许可不明原始信号",
        included_directory=f"{REL}/tool_augmented_llm_bearing/",
        scope_note_zh="whole-bearing划分；unseen-speed复用相同6个测试轴承，只是工况迁移。E1准确率常被误读为全360；79/100报告含至少一条被工具输出反驳的陈述",
        ai_model_zh="峰值匹配、CNN、rules-only、单ReAct Agent、规则后处理单Agent、五Agent MAS；Qwen3-8B/14B与Granite 3.3 8B",
        tested_protocol_or_result_zh="E1 MAS 148/220=0.6727；全360为205/360=0.5694，XJTU 0.3875；rules-only E1 0.664、单Agent+规则0.655；271陈述中151 contradicted",
        evidence_type_zh="MDPI全文+Zenodo v1.3原件/冻结哈希+官方all_cases逐行独立复算",
        ai_evidence_url="https://doi.org/10.3390/info17121197",
    ),
    blank_dataset(
        dataset_id="D124", domain_zh="机电一体化",
        dataset_title="Comprehensive Dataset for Fault Detection and Diagnosis in Inverter-Driven PMSM Systems",
        official_url="https://zenodo.org/records/14482932", doi="10.5281/zenodo.14482932",
        version_or_revision="API metadata version 2.0；描述/文件名标3.0（冲突原样保留）",
        first_release_date="2024-10-22", version_release_date="2024-10-22", repository_snapshot_date="2026-12-03",
        data_origin_zh="单台PMSM+两电平三相VSI真实台架的8通道10Hz传感及派生特征",
        count="10892", unit_zh="处理表行、26列、9类；每类恰一条连续记录",
        dataset_license="CC BY 4.0", paper_id="P109",
        relationship_zh="2024旧数据配2026-11-23新泄漏审计论文；记录2024-12创建、2025-01元数据更新另记",
        access_zh="完整官方ZIP1058798 bytes随本批合法镜像；MD5 828b25aa7fc9247614634d501956a16b，25成员CRC通过",
        included_directory=f"{REL}/pmsm_inverter_leakage_free/",
        scope_note_zh="blocked+guard移除重叠窗直接泄漏，但每类只有一个session，标签与采集顺序/热历史完全混杂；温度单独99.24%，+1°C偏置使CatBoost降到47.41%；非未见session/device泛化",
        ai_model_zh="18种分析分类器、19种深度架构、五Transformer与异构集成；LIME/SHAP",
        tested_protocol_or_result_zh="嵌套blocked 5-fold+guard+时间内验证；CatBoost 98.99±2.01%/MCC0.9862，五Transformer 98.78±2.13%；随机重叠窗均值94.95→99.49%",
        evidence_type_zh="MDPI全文+Zenodo固定API/完整ZIP+原始/处理表逐文件审计",
        ai_evidence_url="https://doi.org/10.3390/electronics15235458",
    ),
    blank_dataset(
        dataset_id="D125", domain_zh="机电一体化",
        dataset_title="Joint angles from a mobile markerless application, an IMU and optical motion capture: aligned recordings",
        official_url="https://zenodo.org/records/24374607", doi="10.5281/zenodo.24374607",
        version_or_revision="v1", first_release_date="2026-11-19", version_release_date="2026-11-19",
        repository_snapshot_date="2026-12-03",
        data_origin_zh="30名健康青年，MediaPipe移动无标记、Xsens DOT IMU与OptiTrack OMC三系统对齐关节信号",
        count="180", unit_zh="recordings：30人×3关节×双侧；537237个120Hz信号行、754 repetitions",
        dataset_license="CC BY 4.0", paper_id="P110",
        relationship_zh="2026-11-19数据v1配2026-12-03 Sensors在线论文；未把卷期号当未来发布日期",
        access_zh="官方ZIP9371416 bytes、CRC通过；本批保留完整元数据/代码/复跑表与S01六条代表原始信号，不重复镜像全包",
        included_directory=f"{REL}/joint_angle_fusion/",
        scope_note_zh="主分析仅162/180，suspect筛选与逐记录时间对齐使用持出OMC参考；MLP含未来±0.5s；半幅应力是健康信号合成，不是患者；单设备/单中心",
        ai_model_zh="MediaPipe+HistGradientBoostingRegressor/MLPRegressor；线性/相位/Kalman融合",
        tested_protocol_or_result_zh="30-fold participant LOSO；MMC RMSE 10.9/18.3/9.4°→fusion+phase 7.89/6.88/8.16°；官方与本地summary逐值一致；GB膝ROM逐值+35.84%在论文CI内",
        evidence_type_zh="Sensors出版全文+Zenodo v1原件/代码+完整本地复跑与逐值比较",
        ai_evidence_url="https://doi.org/10.3390/s26237633",
    ),
]

new_papers = [
    blank_paper(
        paper_id="P108", domain_zh="机械",
        title="Bearing Fault Diagnosis with Tool-Augmented LLM Agents: A Rule-Verified Multi-Agent System for Collaborative Manufacturing",
        authors_bibtex="Md Mohsin Uddin Fahim and Md Abubakar Siddique and Sonia M. Pol and Amit J. Lopes",
        venue="Information", publication_type="journal", primary_date="2026-11-23", date_type_zh="出版方上线日期",
        identifier="10.3390/info17121197", dataset_ids="D123", canonical_url="https://doi.org/10.3390/info17121197",
        publisher_or_fulltext_url="https://www.mdpi.com/2078-2489/17/12/1197",
        pdf_url="https://www.mdpi.com/2078-2489/17/12/1197/pdf",
        method_zh="比较经典峰值/CNN、三种开源LLM、单Agent、规则后处理、五Agent与rules-only；训练/开发/测试按完整轴承分离，并发布360 case逐行结果。",
        limitation_zh="摘要0.673仅适用于E1的220 case，全360重算0.5694；unseen-speed复用相同轴承；规则单独已0.664，且151/271受检陈述被自身工具输出反驳。",
    ),
    blank_paper(
        paper_id="P109", domain_zh="机电一体化",
        title="Leakage-Free Evaluation of Machine Learning and Deep Learning Models for Fault Diagnosis of Inverter-Driven PMSM Drives",
        authors_bibtex="Gurhan Ertasgin and Tolga Yuksel", venue="Electronics", publication_type="journal",
        primary_date="2026-11-23", date_type_zh="出版方上线日期", identifier="10.3390/electronics15235458",
        dataset_ids="D124", canonical_url="https://doi.org/10.3390/electronics15235458",
        publisher_or_fulltext_url="https://www.mdpi.com/2079-9292/15/23/5458",
        pdf_url="https://www.mdpi.com/2079-9292/15/23/5458/pdf",
        method_zh="在九类PMSM/VSI记录上比较18种分析模型、19种深度架构和两集成；外层连续块五折、guard band、时间内验证与训练折内特征选择。",
        limitation_zh="每类恰一条记录使标签与session/热历史混杂；温度本身几乎决定类别，1°C偏置使CatBoost崩落；论文代码未随数据包发布，15个深度模型仅单seed。",
    ),
    blank_paper(
        paper_id="P110", domain_zh="机电一体化",
        title="Fusion of a Mobile Markerless Motion Capture Application and an Inertial Sensor for Joint Angle Measurement: Three-System Comparison Against Optical Motion Capture",
        authors_bibtex="Deepa Sri Ravichandran and S Pravin Kumar and Saranya Sivasubramanian and Kavitha Anandan",
        venue="Sensors", publication_type="journal", primary_date="2026-12-03", date_type_zh="出版方在线日期",
        identifier="10.3390/s26237633", dataset_ids="D125", canonical_url="https://doi.org/10.3390/s26237633",
        publisher_or_fulltext_url="https://www.mdpi.com/1424-8220/26/23/7633",
        pdf_url="https://www.mdpi.com/1424-8220/26/23/7633/pdf",
        method_zh="以30人参与者LOSO比较线性/相位/Kalman融合、HistGradientBoosting与MLP，对三关节波形误差及半幅ROM压力测试作公开代码复跑。",
        limitation_zh="分析前的质量筛选和逐记录对齐均使用持出OMC参考；MLP含未来样本；压力测试是人工缩放健康信号；单设备、健康青年、单中心限制外推。",
    ),
]

# Correct the pre-existing paper after locating the author-owned representative data.
p33 = paper_by_id["P33"]
assert p33["dataset_ids"] == ""
assert p33["limitation_zh"] == "小件数码相机测量误差 71 µm，大件手机为 164 µm。未核到作者开放的全量训练图像文件。"
p33["dataset_ids"] = "D121"
p33["limitation_zh"] = (
    "作者Kaggle代表包仅含10个CAD和10个实体件，不能复现>15TB的完整3700-CAD/50-part实验；平台许可Unknown且页面2990张与ZIP结构不一致。"
    "真实图像架构选择未声明独立real validation/test，R²可能有模型选择乐观偏差。"
)

# Update D119 from v1 to the latest v3 without erasing the frozen v1 evidence.
d119 = dataset_by_id["D119"]
assert d119["doi"] == "10.5281/zenodo.22874375"
assert d119["version_release_date"] == "2026-09-22"
d119.update({
    "official_url": "https://zenodo.org/records/24756507",
    "doi": "10.5281/zenodo.24756507",
    "version_or_revision": "v3（Zenodo UI；API version字段为空）；fixed record 24756507；v1=22874375，v2=22897088",
    "version_release_date": "2026-12-02",
    "unit_zh": "离线方法×object-instance结果行3794700；实体trial 144（PPF/GMCNet/GT各48）",
    "access_zh": "v3官方ZIP 2122215278 bytes、6930成员、MD5 bbe83eb83ac0eb972d13816d8b35829a；旧v1代表数据见20:06批次，本批Range+CRC复核全部48个新增GT trial",
    "included_directory": f"{REL}/registration_to_manipulation_v3_audit/",
    "scope_note_zh": "无隐藏split；五方法共享758940输入且行不独立；网络训练数据/权重未发布。实体仅单UR10e/相机/站点、8对象；新增GT是控制条件不是第六注册法",
    "tested_protocol_or_result_zh": "PPF/GMCNet placement仍为18/48、8/48；v3称GT Completed/grasp 48/48，但逐trial placement仅38/48（4D 18/24、6D 20/24），7次带物体运动失败+3次退回失败",
    "evidence_type_zh": "Zenodo v1-v3 API链、v3 ZIP中央目录及48个GT trial Range/CRC逐文件重算",
    "ai_evidence_url": "https://zenodo.org/records/24756507",
})

dataset_rows.extend(new_datasets)
paper_rows.extend(new_papers)
write_table(DATASETS, dataset_fields, dataset_rows)
write_table(PAPERS, paper_fields, paper_rows)
write_table(BATCH / "datasets_added.csv", dataset_fields, new_datasets)
write_table(BATCH / "papers_added.csv", paper_fields, new_papers)

corrections = [
    {"record_id": "P33", "field": "dataset_ids", "old_value": "", "new_value": "D121", "evidence_url": "https://www.kaggle.com/datasets/hosseinkabir/synthetic-real-dataset", "reason": "论文URL用户名拼错；作者实际v1代表包可公开访问"},
    {"record_id": "P33", "field": "limitation_zh", "old_value": "未核到作者开放的全量训练图像文件", "new_value": "代表包已定位但非全量，许可Unknown且页面规模冲突", "evidence_url": "https://doi.org/10.1038/s44334-026-00123-7", "reason": "区分可访问代表包与>15TB请求式完整数据"},
    {"record_id": "D119", "field": "version_or_revision", "old_value": "v1 fixed record 22874375", "new_value": "v3 fixed record 24756507", "evidence_url": "https://zenodo.org/api/records/22874375/versions", "reason": "2026-12-02发布新版本，增加48个GT控制trial"},
    {"record_id": "D119", "field": "doi", "old_value": "10.5281/zenodo.22874375", "new_value": "10.5281/zenodo.24756507", "evidence_url": "https://zenodo.org/records/24756507", "reason": "主清单指向当前固定版本并保留版本链"},
    {"record_id": "D119", "field": "version_release_date", "old_value": "2026-09-22", "new_value": "2026-12-02", "evidence_url": "https://zenodo.org/records/24756507", "reason": "首发日不变；当前v3日期单列"},
    {"record_id": "D119", "field": "unit_zh", "old_value": "另有96次实体trial", "new_value": "实体trial 144（PPF/GMCNet/GT各48）", "evidence_url": "https://zenodo.org/records/24756507", "reason": "v3新增48个GT控制试验"},
    {"record_id": "D119", "field": "tested_protocol_or_result_zh", "old_value": "PPF/GMCNet placement 18/48、8/48", "new_value": "另增GT：Completed/grasp 48/48但placement 38/48", "evidence_url": "https://zenodo.org/records/24756507", "reason": "48个GT trial_results.json经Range+CRC逐文件重算"},
]
with (BATCH / "corrections.csv").open("w", newline="", encoding="utf-8") as handle:
    fields = ["record_id", "field", "old_value", "new_value", "evidence_url", "reason"]
    writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\r\n")
    writer.writeheader()
    writer.writerows(corrections)

notes_append = """

### P108 · Bearing Fault Diagnosis with Tool-Augmented LLM Agents

在Paderborn与XJTU-SY旧轴承数据上比较峰值匹配、CNN、三种开源LLM、单/多Agent和固定规则。完整轴承划分避免窗口跨集合，但unseen-speed仍复用相同六个轴承。官方逐行结果显示论文摘要中的0.673只属于220-case E1；全360 case的MAS为0.5694，XJTU为0.3875。rules-only已有0.664，且271条受检陈述中151条被工具输出反驳。

2026-11-23 · Information · 数据 D123 · [原文](https://doi.org/10.3390/info17121197) · [审计包](../updates/2026-12-03/2159-parallel/tool_augmented_llm_bearing/)

### P109 · Leakage-Free Evaluation of ML/DL Models for Inverter-Driven PMSM Fault Diagnosis

以连续块五折、guard band和时间内验证评估18种分析模型、19种深度模型及两种集成，正确避免重叠窗口的直接随机泄漏。CatBoost为98.99%，但九类各自只有一条记录；标签、采集顺序和热历史仍完全混杂。温度单独达99.24%，而1°C偏置令CatBoost降到47.41%，所以结论只适用于九条已见记录内部。

2026-11-23 · Electronics · 数据 D124 · [原文](https://doi.org/10.3390/electronics15235458) · [审计包](../updates/2026-12-03/2159-parallel/pmsm_inverter_leakage_free/)

### P110 · Mobile Markerless + IMU Joint-Angle Fusion

30名参与者LOSO下，融合把膝/肩/肘RMSE复现为7.89°/6.88°/8.16°；公开代码与作者结果表逐值一致。仍须注意：主分析先用持出OMC参考筛选162/180条记录，逐记录对齐也使用OMC，MLP含未来±0.5秒，而半幅ROM是健康信号的人为压缩。

2026-12-03 · Sensors · 数据 D125 · [原文](https://doi.org/10.3390/s26237633) · [审计包](../updates/2026-12-03/2159-parallel/joint_angle_fusion/)
"""
with NOTES.open("a", encoding="utf-8") as handle:
    handle.write(notes_append)

bib_append = """

@article{P108,
  title = {{Bearing Fault Diagnosis with Tool-Augmented LLM Agents: A Rule-Verified Multi-Agent System for Collaborative Manufacturing}},
  author = {Fahim, Md Mohsin Uddin and Siddique, Md Abubakar and Pol, Sonia M. and Lopes, Amit J.},
  journal = {Information},
  year = {2026},
  doi = {10.3390/info17121197},
  url = {https://doi.org/10.3390/info17121197}
}

@article{P109,
  title = {{Leakage-Free Evaluation of Machine Learning and Deep Learning Models for Fault Diagnosis of Inverter-Driven PMSM Drives}},
  author = {Ertasgin, Gurhan and Yuksel, Tolga},
  journal = {Electronics},
  year = {2026},
  doi = {10.3390/electronics15235458},
  url = {https://doi.org/10.3390/electronics15235458}
}

@article{P110,
  title = {{Fusion of a Mobile Markerless Motion Capture Application and an Inertial Sensor for Joint Angle Measurement: Three-System Comparison Against Optical Motion Capture}},
  author = {Ravichandran, Deepa Sri and Kumar, S Pravin and Sivasubramanian, Saranya and Anandan, Kavitha},
  journal = {Sensors},
  year = {2026},
  doi = {10.3390/s26237633},
  url = {https://doi.org/10.3390/s26237633}
}
"""
with BIB.open("a", encoding="utf-8") as handle:
    handle.write(bib_append)

readme = README.read_text(encoding="utf-8")
readme = readme.replace("**核心清单含 113 个数据集，文献表含 107 条研究记录。**", "**核心清单含 118 个数据集，文献表含 110 条研究记录。**", 1)
old_latest = "最新增量：[12 月 3 日 20:06 四方向并行增量、五项新增、五篇新研究与五项核心纠错](updates/2026-12-03/2006-parallel/)。\n\n上一轮："
new_latest = "最新增量：[12 月 3 日 21:59 四方向并行增量、五项新增、三篇新研究与D119版本纠错](updates/2026-12-03/2159-parallel/)。\n\n上一轮：[12 月 3 日 20:06 四方向并行增量、五项新增、五篇新研究与五项核心纠错](updates/2026-12-03/2006-parallel/)。\n\n上一批："
if old_latest not in readme:
    raise SystemExit("README latest marker changed")
readme = readme.replace(old_latest, new_latest, 1)
readme = readme.replace("| AI × 机械 | 23 |", "| AI × 机械 | 24 |", 1)
readme = readme.replace("| AI × 机器人 | 36 |", "| AI × 机器人 | 37 |", 1)
readme = readme.replace("| AI × 机电一体化 | 24 |", "| AI × 机电一体化 | 26 |", 1)
readme = readme.replace("| AI × 智能制造 | 30 |", "| AI × 智能制造 | 31 |", 1)
readme = readme.replace(
    "| AI × 机器人 | 37 | [注册到操作实体试验](updates/2026-12-03/2006-parallel/registration_to_manipulation/) 逐条复核96个UR10e trial；官方Completed其实是抓取成功，真正放置成功仅PPF 18/48、GMCNet 8/48。 |",
    "| AI × 机器人 | 37 | [注册到操作 v3 复核](updates/2026-12-03/2159-parallel/registration_to_manipulation_v3_audit/) 当前共144个UR10e trial；新增GT的官方Completed/grasp为48/48，真正placement仅38/48。 |",
    1,
)
readme += (
    "\n\nD121–D125 于 2026-12-03 21:59 并行复核。D121纠正P33的作者数据入口拼写并区分5.69GB代表包与>15TB请求式完整数据；"
    "D122的NOMAD有88/100 actor跨train/val，且当前validation同时用于选模与报告；D123把摘要0.673限定为220-case E1，全360独立复算仅0.5694；"
    "D124虽用blocked guard避免重叠窗泄漏，但九类各一session且温度捷径明显；D125的参与者LOSO代码逐值复现，但持出记录筛选/对齐仍使用OMC参考。"
    "D119同步从v1更新至12月2日v3；新增GT的官方Completed/grasp为48/48，真正placement仅38/48。完整原始/代表数据、版本链、失败结果和校验和见21:59批次。\n"
)
README.write_text(readme, encoding="utf-8")

print("integrated", len(new_datasets), "datasets and", len(new_papers), "papers")
