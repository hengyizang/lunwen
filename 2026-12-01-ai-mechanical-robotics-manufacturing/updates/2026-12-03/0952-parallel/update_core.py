#!/usr/bin/env python3
"""Append the 2026-12-03 09:52 verified parallel research increment."""

from __future__ import annotations

import csv
from pathlib import Path


BATCH = Path(__file__).resolve().parent
ROOT = BATCH.parents[2]


DATASETS = [
    {
        "dataset_id": "D71",
        "domain_zh": "机械",
        "dataset_title": "Data and MATLAB Code for Geometry-Grouped Machine Learning and Prospective CFD Validation of Heat Exchanger Manifold Designs",
        "official_url": "https://data.mendeley.com/datasets/ckxxmj37v3/1",
        "doi": "10.17632/ckxxmj37v3.1",
        "version_or_revision": "v1",
        "first_release_date": "2026-11-18",
        "version_release_date": "2026-11-18",
        "repository_snapshot_date": "2026-12-03",
        "data_origin_zh": "热交换器歧管CFD仿真",
        "count": "42",
        "unit_zh": "模型使用的CFD工况；36个开发工况加6个确认工况",
        "dataset_license": "CC BY 4.0",
        "paper_id": "",
        "relationship_zh": "数据包直接保存模型开发、冻结预测与新CFD确认结果",
        "access_zh": "官方10文件共73636 bytes；本批完整重分发并逐文件固定SHA-256",
        "included_directory": "updates/2026-12-03/0952-parallel/heat_exchanger_cfd/",
        "scope_note_zh": "36个开发工况只来自12个几何体各3档流量，必须按几何分组。六例只改变到未见的19.5/20.5 mm集流管直径，不代表未见拓扑。盲测时间先后只有作者文件声明，没有独立可信时间戳。",
        "ai_model_zh": "Additive RSM、GPR及作者候选代理模型",
        "tested_protocol_or_result_zh": "开发集留一几何复算Additive RSM R² 0.99848。六例冻结预测中压降MAE 4.372 Pa、R² 0.99961；最大流量偏差GPR MAE 0.355百分点、R² -0.57855、MAPE 45.09%。",
        "evidence_type_zh": "Mendeley全量数据与代码、逐文件哈希、本轮NumPy LOGO及六例冻结预测审计",
        "ai_evidence_url": "https://data.mendeley.com/datasets/ckxxmj37v3/1",
    },
    {
        "dataset_id": "D72",
        "domain_zh": "机器人",
        "dataset_title": "RecoverBench: A Systematic Benchmark for Error Recovery in Robotic Manipulation",
        "official_url": "https://huggingface.co/datasets/ErrorRecovery/ErrorRecoveryBenchmark",
        "doi": "",
        "version_or_revision": "v1.2.0 / f2f9cfe9ad2135f40c0b47a70269cc806541b58d",
        "first_release_date": "2026-07-26",
        "version_release_date": "2026-11-04",
        "repository_snapshot_date": "2026-12-03",
        "data_origin_zh": "MuJoCo/robosuite仿真错误状态与恢复轨迹",
        "count": "10598",
        "unit_zh": "恢复轨迹；另有1360个固定评估场景",
        "dataset_license": "RecoverBench错误场景与恢复轨迹MIT；MimicGen来源数据CC BY 4.0；引入代码保留上游许可",
        "paper_id": "P68",
        "relationship_zh": "论文直接训练及评估",
        "access_zh": "Hugging Face固定v1.2.0公开下载；全包约9.2GB，本批完整核验两个场景包并重分发12条代表场景",
        "included_directory": "updates/2026-12-03/0952-parallel/recoverbench/",
        "scope_note_zh": "六项仿真任务、12类错误技能、两个难度。10598条由973条人工、668条MimicGen生成与8957条增强轨迹组成。训练与评估错误后状态零重合，但106条基础干净轨迹跨两边共用；训练池有12组两两重复状态。",
        "ai_model_zh": "BC-RNN、π0.5，均含Nominal FT与Recovery变体；OpenVLA-7B局部复核",
        "tested_protocol_or_result_zh": "1360场景各运行一次、最多500环境步、首次成功判据；π0.5 Recovery六任务非加权平均RSR 48.6%，pick_place 31.7%，stack 76.7%。",
        "evidence_type_zh": "NeurIPS论文与官方协议；本轮完整26MB评估与99MB训练场景包逐文件审计",
        "ai_evidence_url": "https://neurips.cc/virtual/2026/poster/139223",
    },
    {
        "dataset_id": "D73",
        "domain_zh": "机电一体化",
        "dataset_title": "Dataset for integer-cycle aligned windowing and int8 fault diagnosis of a PMSM current-sampling channel",
        "official_url": "https://data.mendeley.com/datasets/5m88w2447t/1",
        "doi": "10.17632/5m88w2447t.1",
        "version_or_revision": "v1",
        "first_release_date": "2026-11-04",
        "version_release_date": "2026-11-04",
        "repository_snapshot_date": "2026-12-03",
        "data_origin_zh": "单台空载PMSM控制器在线整数特征窗口；软件注入电流采样故障",
        "count": "13500",
        "unit_zh": "两周期对齐十维特征窗口；另有10800个固定256点窗",
        "dataset_license": "CC BY 4.0",
        "paper_id": "",
        "relationship_zh": "发布页直接给出MLP留一工况实验",
        "access_zh": "官方100341-byte ZIP完整公开并随本批重分发；原始电流波形从未保存",
        "included_directory": "updates/2026-12-03/0952-parallel/pmsm_current/",
        "scope_note_zh": "54个连续采集条件；13500行只有4994个唯一十维向量，但精确重复都限于同一条件，LOCO折间零逐值重合。没有训练脚本、模型、int8权重、固件、延迟或flash记录，标题中的int8部署不可核验。",
        "ai_model_zh": "两层MLP 32/16隐藏单元；本轮独立scikit-learn复算",
        "tested_protocol_or_result_zh": "两周期窗LOCO Macro-F1 0.999111，复现发布页0.9991；留一速度0.999037，留一电流命令降至0.409142。固定256点窗LOCO 0.980252、留一电流0.335910。",
        "evidence_type_zh": "Mendeley ZIP/API与完整特征表实测；逐条件重复审计及本轮分组MLP实验",
        "ai_evidence_url": "https://data.mendeley.com/datasets/5m88w2447t/1",
    },
    {
        "dataset_id": "D74",
        "domain_zh": "智能制造",
        "dataset_title": "KM-IAD",
        "official_url": "https://zenodo.org/records/14998203",
        "doi": "10.5281/zenodo.14998203",
        "version_or_revision": "v1",
        "first_release_date": "2026-09-18",
        "version_release_date": "2026-09-18",
        "repository_snapshot_date": "2026-12-03",
        "data_origin_zh": "真实喷涂金属件工业图像",
        "count": "2384",
        "unit_zh": "产品图像；另有493张像素掩码",
        "dataset_license": "CC BY-NC-SA 4.0",
        "paper_id": "P69",
        "relationship_zh": "论文直接发布与使用",
        "access_zh": "官方2.79GB ZIP；本批取得完整中央目录并重分发全部493张原始掩码",
        "included_directory": "updates/2026-12-03/0952-parallel/km_iad/",
        "scope_note_zh": "13产品类；压缩包实测1603正常训练、288正常测试、493异常测试。官方数据页写2385/1604，与压缩包及论文摘要各差1。493掩码中19对跨两个产品类逐字节相同，对应产品图不同。",
        "ai_model_zh": "作者基于合成异常的自监督视觉异常检测及SOTA对照",
        "tested_protocol_or_result_zh": "正常图训练、正常与真实异常图测试；论文摘要报告图像级AUROC 94.1%。本批未重训；2384产品图按ZIP CRC32与字节数无完全重复。",
        "evidence_type_zh": "Zenodo中央目录与全部掩码实测、官方许可、IEEE论文摘要",
        "ai_evidence_url": "https://doi.org/10.1109/ACCESS.2026.3736478",
    },
    {
        "dataset_id": "D75",
        "domain_zh": "机器人",
        "dataset_title": "Robo-SWE: An Executable Issue-Resolution Dataset Mined from Robot Software Repositories",
        "official_url": "https://huggingface.co/datasets/vharatian/Robo-SWE",
        "doi": "",
        "version_or_revision": "bbc22b944fa353cdd5016d044b23b63d2af6329b",
        "first_release_date": "2026-11-11",
        "version_release_date": "2026-11-11",
        "repository_snapshot_date": "2026-12-03",
        "data_origin_zh": "28个机器人软件仓库的真实合并PR、问题与开发者测试",
        "count": "236",
        "unit_zh": "可执行问题修复任务；固定版另含4248次完整周期智能体评估",
        "dataset_license": "作者元数据/文档CC BY 4.0、工具Apache-2.0；问题、补丁、测试和上游代码保留各仓库条款",
        "paper_id": "P70",
        "relationship_zh": "论文直接构建并评测",
        "access_zh": "Hugging Face完整包2743793389 bytes；本批下载全量任务索引与评估表，重分发安全派生索引",
        "included_directory": "updates/2026-12-03/0952-parallel/robo_swe/",
        "scope_note_zh": "103个ROS、63个模拟/物理、32个算法、38个机器人学习任务；五个仓库占133/236。48项带unfair/minor_issues/questionable自动标记，尚未人工双人核验。测试通过不等于真实机器人行为正确。",
        "ai_model_zh": "Claude Opus/Sonnet 5.5、GPT-6.1 Sol、GPT-6 Astra、GLM-5.3、Kimi K3.1 Pro及各自编码工具",
        "tested_protocol_or_result_zh": "236项统一执行；当前固定版每任务18次、共4248次完整周期评估。七种设置平均解决率43.9%–56.5%；论文主要五设置的3540次实验另行表述。",
        "evidence_type_zh": "arXiv论文、固定版全任务JSONL、完整周期评估表、组件许可及本轮独立审计",
        "ai_evidence_url": "https://arxiv.org/abs/2611.16116v1",
    },
]


PAPERS = [
    {
        "paper_id": "P68",
        "domain_zh": "机器人",
        "title": "RecoverBench: A Systematic Benchmark for Error Recovery in Robotic Manipulation",
        "authors_bibtex": "Tang, Zijia and Zhao, Ganlong and Chen, Xingping and Chen, Junye and Mo, Zihao and Wang, Zedi and Li, Guanbin",
        "venue": "NeurIPS 2026 Evaluations and Datasets Track",
        "publication_type": "conference",
        "primary_date": "2026",
        "date_type_zh": "会议接收年份；官方页面未给本轮可核验的精确上线日",
        "revision_date": "",
        "identifier": "",
        "dataset_ids": "D72",
        "canonical_url": "https://neurips.cc/virtual/2026/poster/139223",
        "publisher_or_fulltext_url": "https://neurips.cc/virtual/2026/poster/139223",
        "pdf_url": "",
        "method_zh": "构造可恢复错误状态，评测BC-RNN与π0.5的常规微调及恢复监督变体。",
        "limitation_zh": "仅仿真；每场景单次随机rollout；评估场景集中于109条基础轨迹，场景级样本不独立。",
    },
    {
        "paper_id": "P69",
        "domain_zh": "智能制造",
        "title": "Advancing Quality Control in Painted Metal Parts: A Novel Dataset and a Defect Detection Method Based on Synthetic Anomalies",
        "authors_bibtex": "Jezek, Stepan and Jonak, Martin and Skotak, Milos and Kolarik, Martin and Burget, Radim and Havlicek, Lukas",
        "venue": "IEEE Access",
        "publication_type": "journal",
        "primary_date": "2026-09-24",
        "date_type_zh": "Crossref记录创建日；IEEE精确上线日未单列",
        "revision_date": "",
        "identifier": "10.1109/ACCESS.2026.3736478",
        "dataset_ids": "D74",
        "canonical_url": "https://doi.org/10.1109/ACCESS.2026.3736478",
        "publisher_or_fulltext_url": "https://ieeexplore.ieee.org/document/11703557/",
        "pdf_url": "",
        "method_zh": "提出基于合成异常的自监督视觉异常检测，并在KM-IAD上与现有方法比较；摘要报告图像级AUROC 94.1%。",
        "limitation_zh": "公开摘要未给逐产品置信区间、随机种子或逐类指标；只有正常训练图，94.1%不是产品或缺陷类型分类准确率。",
    },
    {
        "paper_id": "P70",
        "domain_zh": "机器人",
        "title": "Robo-SWE: An Executable Issue-Resolution Dataset Mined from Robot Software Repositories",
        "authors_bibtex": "Haratian, Vahid and Ansari, Vahid and Malmir, Mohammadhossein and Knoll, Alois",
        "venue": "arXiv",
        "publication_type": "preprint",
        "primary_date": "2026-11-11",
        "date_type_zh": "arXiv v1提交",
        "revision_date": "",
        "identifier": "arXiv:2611.16116v1",
        "dataset_ids": "D75",
        "canonical_url": "https://arxiv.org/abs/2611.16116v1",
        "publisher_or_fulltext_url": "https://arxiv.org/abs/2611.16116v1",
        "pdf_url": "https://arxiv.org/pdf/2611.16116v1",
        "method_zh": "从真实机器人软件PR构建容器化修复任务，以隐藏开发者测试评测七种模型—智能体设置。",
        "limitation_zh": "48项带非干净自动公平性标记，尚无人类核验；五个仓库占56%；单元测试判定未验证真实机器人行为。",
    },
]


def append_rows(path: Path, additions: list[dict], id_field: str, expected_last: str) -> None:
    with path.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fields = reader.fieldnames
        current = list(reader)
    assert fields is not None and current[-1][id_field] == expected_last
    assert all(list(row) == fields for row in additions)
    assert not ({row[id_field] for row in current} & {row[id_field] for row in additions})
    with path.open("w", newline="", encoding="utf-8") as stream:
        # The two established core CSVs use CRLF; preserve their byte-level style.
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\r\n")
        writer.writeheader()
        writer.writerows(current + additions)


append_rows(ROOT / "datasets.csv", DATASETS, "dataset_id", "D70")
append_rows(ROOT / "papers" / "papers.csv", PAPERS, "paper_id", "P67")

for name, rows in [("datasets_added.csv", DATASETS), ("papers_added.csv", PAPERS)]:
    with (BATCH / name).open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

readme = (ROOT / "README.md").read_text(encoding="utf-8")
readme = readme.replace("63 个数据集，文献表含 67 条", "68 个数据集，文献表含 70 条", 1)
readme = readme.replace(
    "最新增量：[12 月 3 日 09 时机械超材料、双臂机器人与两项迁移实验](updates/2026-12-03/0900-parallel/)。",
    "最新增量：[12 月 3 日 09:52 四方向并行增量](updates/2026-12-03/0952-parallel/)。\n\n上一轮：[12 月 3 日 09 时机械超材料、双臂机器人与两项迁移实验](updates/2026-12-03/0900-parallel/)。",
    1,
)
readme = readme.replace(
    "| AI × 机械 | 14 | ",
    "| AI × 机械 | 15 | [热交换器歧管 CFD](updates/2026-12-03/0952-parallel/heat_exchanger_cfd/) 以12个几何×3流量留一几何开发、6个未见集流管直径确认；压降R² 0.99961，但最大流量偏差GPR前瞻R²为-0.57855；",
    1,
)
readme = readme.replace(
    "| AI × 机器人 | 19 | ",
    "| AI × 机器人 | 21 | [RecoverBench](updates/2026-12-03/0952-parallel/recoverbench/) 实测训练/评估状态零重合但106条基础轨迹跨两边共用；[Robo-SWE](updates/2026-12-03/0952-parallel/robo_swe/) 以236项真实机器人软件修复任务评测七种编码智能体，并标出48项尚未人工复核的公平性问题；",
    1,
)
readme = readme.replace(
    "| AI × 机电一体化 | 12 | ",
    "| AI × 机电一体化 | 13 | [PMSM电流采样故障窗口](updates/2026-12-03/0952-parallel/pmsm_current/) 的LOCO MLP Macro-F1为0.9991，但留一电流命令降至0.4091，且发布包没有原始波形或可验证int8部署物；",
    1,
)
readme = readme.replace(
    "| AI × 智能制造 | 18 | ",
    "| AI × 智能制造 | 19 | [KM-IAD](updates/2026-12-03/0952-parallel/km_iad/) 实包为2384张喷涂金属件图像、493张掩码，修正官方页面多计1张，并发现19对跨产品类相同缺陷掩码；",
    1,
)
readme += (
    "\n\nD71–D75 于 2026-12-03 并行复核。D71 的冻结时间顺序只有作者存档声明；D72 场景哈希零重合不消除基础轨迹相关性；"
    "D73 只公开控制器特征窗口而无原始波形或int8部署产物；D74 的完整2.79GB包MD5仅引用Zenodo，本轮实际核验中央目录和全部493张掩码；"
    "D75 的任务可执行性不等于公平性或真实机器人行为正确性。完整证据、失败结果和校验和见本轮目录。\n"
)
(ROOT / "README.md").write_text(readme, encoding="utf-8")

notes_path = ROOT / "papers" / "reading_notes_zh.md"
notes = notes_path.read_text(encoding="utf-8")
for row in DATASETS:
    notes += f"\n\n### {row['dataset_id']} · {row['dataset_title']}\n\n{row['tested_protocol_or_result_zh']} {row['scope_note_zh']} [本轮证据](../{row['included_directory']})\n"
notes_path.write_text(notes, encoding="utf-8")

bib_path = ROOT / "papers" / "references.bib"
bib = bib_path.read_text(encoding="utf-8")
for row in PAPERS:
    entry = "inproceedings" if row["publication_type"] == "conference" else "article" if row["publication_type"] == "journal" else "misc"
    bib += (
        f"\n@{entry}{{{row['paper_id']},\n"
        f"  title = {{{{{row['title']}}}}},\n"
        f"  author = {{{row['authors_bibtex']}}},\n"
        f"  year = {{2026}},\n"
        f"  url = {{{row['canonical_url']}}}\n"
        "}\n"
    )
bib_path.write_text(bib, encoding="utf-8")

print("added", len(DATASETS), "datasets and", len(PAPERS), "papers")
