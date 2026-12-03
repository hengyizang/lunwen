#!/usr/bin/env python3
"""Integrate the 23:42 Shanghai batch into the core indexes."""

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
REL = "updates/2026-12-03/2342-parallel"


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
if {"D132", "D133", "D134", "D135"} & {row["dataset_id"] for row in dataset_rows}:
    raise SystemExit("target dataset ID already exists")
if {"P118", "P119", "P120", "P121", "P122"} & {row["paper_id"] for row in paper_rows}:
    raise SystemExit("target paper ID already exists")


def dataset(**values: str) -> dict[str, str]:
    row = {field: "" for field in dataset_fields}
    row.update(values)
    return row


def paper(**values: str) -> dict[str, str]:
    row = {field: "" for field in paper_fields}
    row.update(values)
    return row


# D29/P23 already existed, but the full official archive audit found a material
# data-dictionary defect.  Preserve the old state so the correction is auditable.
d29 = next(row for row in dataset_rows if row["dataset_id"] == "D29")
p23 = next(row for row in paper_rows if row["paper_id"] == "P23")
d29_before = dict(d29)
p23_before = dict(p23)
d29.update(
    repository_snapshot_date="2026-12-03",
    access_zh=(
        "完整v2 ZIP公开：1100367352 bytes，MD5 761e2a5d3b1430d22d58f8a37cd8b0aa；"
        "本批实际下载校验，并保留4.3MB/68文件代表子集"
    ),
    included_directory=(
        "updates/2026-12-01/ai-evidence/langfabric；"
        f"{REL}/langfabric_correction/"
    ),
    scope_note_zh=(
        "16纹理；5794正常+590缺陷。论文D1–D12映射若直接解码会错545/590，D2还承载两个语义；"
        "必须读取TXT语义。连续生产数据无roll/session ID，且纹理与缺陷类别混杂。"
    ),
    ai_model_zh="UniNet、ProLearn跨纹理；AA-CLIP跨数据集",
    tested_protocol_or_result_zh=(
        "T1–T8↔T9–T16：UniNet F1 0.5622/0.5203，ProLearn 0.8853/0.9122；"
        "LangFabric训练后AITEX/VisA AUROC 94.50/87.51。"
    ),
    evidence_type_zh="Scientific Data全文+Figshare v2+完整ZIP/MD5+590条TXT实测审计+代表子集",
)
p23.update(
    method_zh=(
        "UniNet与ProLearn在T1–T8和T9–T16之间双向跨纹理留出；AA-CLIP在LangFabric训练后，"
        "于AITEX与VisA外部测试。完整v2归档另经TXT逐条审计。"
    ),
    limitation_zh=(
        "论文给出的D1–D12文件名映射与TXT语义系统性冲突，按其解码会错545/590；应以TXT为准。"
        "无织物卷/拍摄session标识，难以排除连续采集近邻；纹理—缺陷支持不对称且类别极不平衡。"
    ),
)


new_datasets = [
    dataset(
        dataset_id="D132", domain_zh="机电一体化",
        dataset_title="Experimental database for detecting and diagnosing rotor broken bar in a three-phase induction motor",
        official_url="https://doi.org/10.21227/fmnm-bn95", doi="10.21227/fmnm-bn95",
        version_or_revision="IEEE DataPort记录；数据页未给独立版本号",
        first_release_date="2020-09-16", version_release_date="2020-09-24", repository_snapshot_date="2026-12-03",
        data_origin_zh="单台三相感应电机在5种转子状态、8个负载和10次重复下的电气与振动实测；2020旧数据",
        count="399", unit_zh="有效recording；设计应为400；每文件约1001000个电气采样点、50kHz、约20.02s",
        dataset_license="CC BY（IEEE DataPort条款；常标3.0 US，但原数据元数据页未单列版本）",
        paper_id="P119",
        relationship_zh="2020旧数据配2026-11-29新泄漏安全TSFM/LLM论文；12-01日列表不是数据新发布日期",
        access_zh="官方DataPort入口需免费IEEE账号登录；本批未以镜像替代原件，也未复制原始信号",
        included_directory=f"{REL}/broken_rotor_bar/",
        scope_note_zh="先按完整recording划分再切窗，避免相邻窗口跨集合；仍只有一台电机。MOMENT预训练是否含该公开数据不可排除；页面18s与文件点数约20.02s冲突分列保留",
        ai_model_zh="0.2M 1D-CNN、冻结/LoRA MOMENT、Qwen3-0.6B描述符、MOMENT→Qwen question-conditioned soft-token bridge",
        tested_protocol_or_result_zh="跨负载插值200个测试recording：CNN/MOMENT-LoRA bridge均0.82 recording accuracy，冻结bridge 0.62；高负载→低负载99 recording时所有方法0.22–0.40；recording-level McNemar和5000次bootstrap",
        evidence_type_zh="arXiv全文+IEEE DataPort DOI+MathWorks机构示例；代码仅available on request，方法级部分复现",
        ai_evidence_url="https://arxiv.org/abs/2611.39203v1",
    ),
    dataset(
        dataset_id="D133", domain_zh="机器人", dataset_title="APRO — Agentic Physical Reasoning Olympiad",
        official_url="https://huggingface.co/datasets/Kyunnilee/APRO",
        version_or_revision="HF revision 61aec21c9abb289e7da04ad11a7d67c245b57462；4 commits",
        first_release_date="2026-11-30", version_release_date="2026-11-30", repository_snapshot_date="2026-12-03",
        data_origin_zh="MuJoCo、Isaac Sim与OmniGibson生成的物理推断、既往试验预测和闭环交互场景",
        count="480", unit_zh="evaluation items；11任务/12数据config；完整发布约800MB",
        dataset_license="MIT", paper_id="P120",
        relationship_zh="数据11-30公开并补许可/论文输出；arXiv v1于12-02提交，日期分列",
        access_zh="固定修订公开；本批合法保留完整R1-1任务50 item/17287374 bytes及1个解包代表样本，SHA-256 9e467a748ea79f3943c74e81ca3f4df9513aa5cce943474840f3db1e3e6f2184",
        included_directory=f"{REL}/apro/",
        scope_note_zh="所有config只有公开train split，实质为evaluation-only且答案/scene公开；同一item的evidence steps不是独立样本，未来模型可能受公开评测污染；三模拟器和工具任务每任务10 item不能代表实机可靠性",
        ai_model_zh="Gemini 4 Argon、GPT-6 Sol、Gemini 3.8 Flash、Claude Opus 5.5、Qwen3.5-27B、Qwen3.5-9B",
        tested_protocol_or_result_zh="R1/R2六模型、R3闭环动作/API代码；R1全模型平均49.2%→oracle evidence 63.1%；十轮内Argon跷跷板96%、Sol推箱100%；工具操作按两个embodiment与接口评估",
        evidence_type_zh="arXiv v1全文+作者项目页+HF数据卡/提交历史/固定parquet+本批逐item清单与代表样本",
        ai_evidence_url="https://arxiv.org/abs/2612.03204v1",
    ),
    dataset(
        dataset_id="D134", domain_zh="机器人", dataset_title="Neso-18K",
        official_url="https://huggingface.co/datasets/molinx-ai/Neso-18K",
        version_or_revision="68c367810eb45a50b61722440dd9f293f9b1e8f2",
        first_release_date="2026-12-01", version_release_date="2026-12-03", repository_snapshot_date="2026-12-03",
        data_origin_zh="Neso-27B在10个LIBERO-Spatial场景产生并筛选的成功多轮机器人轨迹；蒸馏训练语料",
        count="18249", unit_zh="成功轨迹；191个Parquet/45227918095 bytes；716291图像引用、662288不同图像",
        dataset_license="MIT（发布者数据卡声明；不扩大为LIBERO资产的逐项许可结论）", paper_id="P121",
        relationship_zh="数据与论文均12-01首次公开；12-03 revision只改报告链接/标题，不是内容增量",
        access_zh="固定revision公开；完整树45.228GB不镜像。本批无损保留首分片首条轨迹4312456 bytes及96行轻量索引",
        included_directory=f"{REL}/neso18k/",
        scope_note_zh=(
            "仅train且全为成功轨迹；随机按轨迹切分会让同scene/task/initial-state近邻跨集合。"
            "无显式scene/state字段，需聚类分组；训练域ID、OOD、跨模拟器与真机结果必须分开。"
        ),
        ai_model_zh="Neso-27B（Qwen3.8-27B+Neso-RL）；Neso-4B（成功轨迹蒸馏+继续RL）",
        tested_protocol_or_result_zh=(
            "LIBERO-Spatial 70.6/71.6%；Enhance 75 episodes的Level 1/2/3为64/64/36%；"
            "RoboDojo general pick-up 60%；OpenArm真机12/40。"
        ),
        evidence_type_zh="arXiv v1全文+作者项目页+HF固定数据/权重revision+LFS SHA-256+Parquet逐字段round-trip",
        ai_evidence_url="https://arxiv.org/abs/2612.02557v1",
    ),
    dataset(
        dataset_id="D135", domain_zh="机器人",
        dataset_title="Phone-and-ToF robot-workspace reconstruction capture and reproduction package",
        official_url="https://zenodo.org/records/24755681", doi="10.5281/zenodo.24755681",
        version_or_revision="v1.0", first_release_date="2026-12-02", version_release_date="2026-12-02",
        repository_snapshot_date="2026-12-03",
        data_origin_zh="同一机器人工作空间、同一手机+OAK-D SR PoE链的三次独立采集；RGB/ARCore位姿/注册ToF深度/幅值/玻璃掩码",
        count="3304", unit_zh="frames；1957 train、1347 eval（其中1342有有效ToF）；官方11文件共9342222281 bytes",
        dataset_license="数据/元数据/数值输出CC BY 4.0；作者代码MIT；复用深度损失文件Apache-2.0",
        paper_id="P122",
        relationship_zh="Zenodo v1.0配套2026-12-02 manuscript；尚无独立论文DOI或正式卷期",
        access_zh="9.342GB官方原始记录公开；本批保留官方README/许可/API、训练与评估代码及表格/协议代表性子集，未镜像三份大型采集ZIP",
        included_directory=f"{REL}/phone_tof/",
        scope_note_zh=(
            "同场景同设备session holdout，不是跨场景/硬件泛化；3304帧联合位姿realignment含held-out loop/ICP边，"
            "属于transductive geometry evaluation。无checkpoints，数值复算不等于模型重跑。"
        ),
        ai_model_zh="Splatfacto-depth / 3D Gaussian Splatting；colour-only、ungated、random-mask、amplitude-gated监督臂",
        tested_protocol_or_result_zh=(
            "三种子43–45；primary support/all-valid ToF MAE(mm)：colour 131.7±6.0/367.6±4.7，"
            "ungated 118.1±4.0/260.2±2.9，random 118.2±3.3/262.8±1.2，gate0.15 126.6±2.0/389.0±3.9；"
            "本批verify_tables通过2732 checks。"
        ),
        evidence_type_zh="Zenodo官方记录/API/固定包+许可+session split/realignment协议+数值复现表+代码静态编译",
        ai_evidence_url="https://zenodo.org/records/24755681",
    ),
]

new_papers = [
    paper(
        paper_id="P118", domain_zh="机械",
        title="Cross-View Time-Frequency Evidence for Interpretation-Guided Bearing Life Prediction",
        authors_bibtex="Niu, Yuli and Zhi, Shaodan and Xiao, Yancai and Tan, Jianxin and Shen, Haikuo and Wang, Tianyang and Chu, Fulei",
        venue="Machines", publication_type="journal", primary_date="2026-12-01",
        date_type_zh="Version of Record/出版方上线日", identifier="10.3390/machines14121423",
        canonical_url="https://doi.org/10.3390/machines14121423",
        publisher_or_fulltext_url="https://www.mdpi.com/2075-1702/14/12/1423",
        pdf_url="https://www.mdpi.com/2075-1702/14/12/1423/pdf",
        method_zh="冻结Qwen2-VL读取STFT/CWT/GASF并给训练期趋势监督；三路CNN跨视图残差+数值特征+TCN做RUL；XJTU-SY/PHM按轴承留出、CWRU按记录文件评估并给逐轴承结果。",
        limitation_zh="三套旧原始档案无明确标准再分发许可；PHM full-run extension与官方truncated test必须分开；无代码、权重、固定split/prediction manifest和完整prompt，Qwen revision未钉死且存在预训练污染风险。",
    ),
    paper(
        paper_id="P119", domain_zh="机电一体化",
        title="Do Time-Series Foundation Models Generalize Across Load? A Leakage-Safe Current-Signature Benchmark for Broken-Rotor-Bar Diagnosis",
        authors_bibtex="Silva, Pedro Henrique Oliveira", venue="arXiv", publication_type="preprint",
        primary_date="2026-11-29", date_type_zh="arXiv v1提交时间（12-01日列表）",
        identifier="2611.39203", dataset_ids="D132",
        canonical_url="https://arxiv.org/abs/2611.39203v1",
        publisher_or_fulltext_url="https://arxiv.org/abs/2611.39203v1", pdf_url="https://arxiv.org/pdf/2611.39203v1",
        method_zh="在三相电流上比较1D-CNN、冻结/LoRA MOMENT、Qwen3-0.6B描述符与MOMENT到Qwen bridge；完整recording先划分再切窗，并用跨负载插值/外推、校准和选择性指标评估。",
        limitation_zh="旧数据仅一台电机；高负载到低负载仅0.22–0.40。代码仅可索取，foundation预训练污染不可排除；leave-one-load-out、经典MCSA和若干消融仍明确标为进行中。",
    ),
    paper(
        paper_id="P120", domain_zh="机器人", title="Measuring Agentic Physical Reasoning",
        authors_bibtex="Heekyung Lee and Zirui Wang and Fiona Ryan and David M. Chan and Trevor Darrell and Yutong Bai",
        venue="arXiv", publication_type="preprint", primary_date="2026-12-02", date_type_zh="arXiv v1首次提交",
        identifier="2612.03204", dataset_ids="D133", canonical_url="https://arxiv.org/abs/2612.03204v1",
        publisher_or_fulltext_url="https://arxiv.org/html/2612.03204v1", pdf_url="https://arxiv.org/pdf/2612.03204v1",
        method_zh="APRO用三个模拟器的480个item评测六个VLM从物理属性推断、给定既往试验的预测到闭环主动交互，并通过oracle evidence诊断信息缺失与推理/控制失败。",
        limitation_zh="公开集无隐藏split且答案/scene全公开，未来评测有污染风险；同一item多步证据是配对条件而非独立样本。工具操作每任务10项、纯仿真，商业API版本会漂移。",
    ),
    paper(
        paper_id="P121", domain_zh="机器人",
        title="Neso: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning",
        authors_bibtex="Li, Kehan and Xiang, Kun and Cheng, Zesen and Qiao, Pengchong and Zhu, Minghao and Hou, Bohan and Li, Xin and Zeng, Minghua and Huang, Siteng and Zhao, Yaxi and Wang, Xu and Li, Siheng and Liu, Chengju and Yang, Jianfei and Zhao, Deli and Chen, Mingxiu",
        venue="arXiv", publication_type="technical report", primary_date="2026-12-01",
        date_type_zh="arXiv v1首次提交（PDF页眉12-03不是首发日）", identifier="2612.02557", dataset_ids="D134",
        canonical_url="https://arxiv.org/abs/2612.02557v1",
        publisher_or_fulltext_url="https://arxiv.org/html/2612.02557v1", pdf_url="https://arxiv.org/pdf/2612.02557v1",
        method_zh=(
            "Neso-27B以Neso-RL在LIBERO-Spatial训练，再把约18K成功多轮轨迹蒸馏给Neso-4B并继续RL；"
            "分别在训练域、视觉/空间扰动、LIBERO-Enhance、Isaac Sim双臂和OpenArm真机评测。"
        ),
        limitation_zh=(
            "Neso-18K只有成功轨迹且仅train，缺显式scene/initial-state分组字段；Origin是ID而非未见任务泛化。"
            "真机每任务10次而部分基线仅5次，无置信区间；作者近似初态去重阈值和清单未公开。"
        ),
    ),
    paper(
        paper_id="P122", domain_zh="机器人",
        title="Low-cost phone-and-ToF reconstruction of a robot workspace: how depth supervision and evaluation choices affect geometric fidelity",
        authors_bibtex="Jaroš, Miroslav and Pitner, Tomáš and Hejčík, Viktor",
        venue="Machine Vision and Applications manuscript / Zenodo reproduction package",
        publication_type="manuscript", primary_date="2026-12-02",
        date_type_zh="Zenodo v1.0配套稿与数值包公开日；无正式论文DOI/卷期",
        identifier="Zenodo 24755681（复现包；非论文DOI）", dataset_ids="D135",
        canonical_url="https://zenodo.org/records/24755681",
        publisher_or_fulltext_url="https://zenodo.org/records/24755681",
        method_zh=(
            "在固定session holdout上训练Splatfacto-depth/3D Gaussian Splatting，比较colour-only、ungated depth、"
            "同覆盖率random mask与多个amplitude gate；三种子并用MuSHRoom作外部验证。"
        ),
        limitation_zh=(
            "同工作空间同硬件，联合位姿优化包含held-out loop/ICP边，属于transductive几何评估；"
            "未发布checkpoints，本批2732项校验仅复算数值包而非完整训练/原始数据评估。论文仍为manuscript。"
        ),
    ),
]

dataset_rows.extend(new_datasets)
paper_rows.extend(new_papers)
write_table(DATASETS, dataset_fields, dataset_rows)
write_table(PAPERS, paper_fields, paper_rows)
write_table(BATCH / "datasets_added.csv", dataset_fields, new_datasets)
write_table(BATCH / "papers_added.csv", paper_fields, new_papers)

correction_fields = ["record_type", "record_id", "field", "old_value", "new_value", "reason"]
corrections = []
for record_type, record_id, before, after in [
    ("dataset", "D29", d29_before, d29),
    ("paper", "P23", p23_before, p23),
]:
    for field in before:
        if before[field] != after[field]:
            corrections.append({
                "record_type": record_type,
                "record_id": record_id,
                "field": field,
                "old_value": before[field],
                "new_value": after[field],
                "reason": "完整Figshare v2归档和590条TXT标签审计发现论文文件名编码映射错误",
            })
write_table(BATCH / "corrections.csv", correction_fields, corrections)

with NOTES.open("a", encoding="utf-8") as handle:
    handle.write("""

## P118 · 跨视图轴承寿命：实体轴承留出优于随机窗，但仍缺字节级复现

冻结Qwen2-VL读取STFT/CWT/GASF，三路CNN残差与数值特征经TCN回归RUL。XJTU-SY按15个轴承轮换留出，RMSE 0.082±0.004；PHM官方6 learning/11 test角色不变，full-run RMSE 0.091±0.004；CWRU按161个记录文件评测，准确率94.4%、macro-F1 0.953。三套旧数据没有明确标准再分发许可，本批只归档CC BY论文的26条逐轴承结果。代码、权重、固定split/prediction manifest和完整prompt未公开。

2026-12-01 · [论文](https://doi.org/10.3390/machines14121423) · [证据包](../updates/2026-12-03/2342-parallel/bearing_life_prediction/)

## P119 · 跨负载断条诊断：先分recording再切窗，低负载仍失败

399个有效recording来自2020旧IEEE DataPort数据。跨负载插值时CNN与MOMENT-LoRA bridge均为0.82 recording accuracy，冻结bridge为0.62；高负载训练到0.5/1.0 N·m测试时所有方法只有0.22–0.40。统计以recording为单位做McNemar和bootstrap，避免重叠窗伪重复；但只有一台电机、代码仅可索取，MOMENT预训练污染无法排除。

2026-11-29 · [arXiv v1](https://arxiv.org/abs/2611.39203v1) · [旧数据DOI](https://doi.org/10.21227/fmnm-bn95) · [证据包](../updates/2026-12-03/2342-parallel/broken_rotor_bar/)

## P120 · APRO：公开480项物理推理评测，但没有隐藏测试集

六个VLM在三个模拟器的11项任务上评测。R1全模型平均从图像49.2%升至oracle evidence 63.1%；R3中Argon十轮内跷跷板96%，Sol推箱100%，却普遍难以主动生成信息性动作。所有config只有公开train split，答案与scene也公开；同一item的多步证据必须按配对条件处理。工具操作每任务10项且纯仿真，未来模型还可能受公开答案污染。

2026-12-02 · [arXiv v1](https://arxiv.org/abs/2612.03204v1) · [数据固定修订](https://huggingface.co/datasets/Kyunnilee/APRO/tree/61aec21c9abb289e7da04ad11a7d67c245b57462) · [证据包](../updates/2026-12-03/2342-parallel/apro/)

## P121 · Neso：18K成功轨迹能蒸馏机器人能力，但不是独立测试集

Neso-27B在LIBERO-Spatial为70.6%，由18,249条成功轨迹蒸馏并继续RL的Neso-4B为71.6%；LIBERO-Enhance固定75 episodes的三级成功率为64/64/36%，RoboDojo general pick-up为60%，OpenArm真机为12/40。数据只有train且只收成功轨迹，随机逐轨迹拆分会泄漏同scene/task/initial-state近邻；训练域、OOD、跨模拟器和真机结果必须分开。真机基线分母不等且无置信区间。

2026-12-01 · [arXiv v1](https://arxiv.org/abs/2612.02557v1) · [固定数据修订](https://huggingface.co/datasets/molinx-ai/Neso-18K/tree/68c367810eb45a50b61722440dd9f293f9b1e8f2) · [证据包](../updates/2026-12-03/2342-parallel/neso18k/)

## D29/P23 · LangFabric实质纠错：不要按D1–D12文件名映射训练

完整Figshare v2归档的590个缺陷TXT逐条审计显示，若按论文给出的D1–D12映射解码，545/590会与文本语义冲突，且D2承载两个语义。核心索引已改为要求以TXT标签为准，并补上跨纹理UniNet/ProLearn结果、完整包MD5、连续生产无roll/session ID及纹理—缺陷混杂风险。

2026-12-03复核 · [论文](https://doi.org/10.1038/s41597-026-08651-9) · [Figshare v2](https://doi.org/10.6084/m9.figshare.31878400.v2) · [纠错包](../updates/2026-12-03/2342-parallel/langfabric_correction/)

## P122 · Phone+ToF工作空间重建：数值包可复算，但几何评估是transductive

固定session留出比较colour-only、ungated、random-mask和幅值门控Splatfacto-depth。primary support/all-valid ToF MAE显示ungated为118.1±4.0/260.2±2.9 mm，而gate 0.15为126.6±2.0/389.0±3.9 mm，不能声称幅值门控普遍改善几何。训练与评估是同一工作空间和同一设备链，3304帧联合位姿精化还含held-out loop/ICP边；无checkpoints，本批2732项校验只证明数值包内部一致。

2026-12-02 · [Zenodo v1.0](https://doi.org/10.5281/zenodo.24755681) · [证据包](../updates/2026-12-03/2342-parallel/phone_tof/)
""")

with BIB.open("a", encoding="utf-8") as handle:
    handle.write("""

@article{P118,
  title = {{Cross-View Time-Frequency Evidence for Interpretation-Guided Bearing Life Prediction}},
  author = {Niu, Yuli and Zhi, Shaodan and Xiao, Yancai and Tan, Jianxin and Shen, Haikuo and Wang, Tianyang and Chu, Fulei},
  journal = {Machines}, year = {2026}, doi = {10.3390/machines14121423},
  url = {https://doi.org/10.3390/machines14121423}
}

@misc{P119,
  title = {{Do Time-Series Foundation Models Generalize Across Load? A Leakage-Safe Current-Signature Benchmark for Broken-Rotor-Bar Diagnosis}},
  author = {Silva, Pedro Henrique Oliveira}, year = {2026}, eprint = {2611.39203}, archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2611.39203v1}
}

@misc{P120,
  title = {{Measuring Agentic Physical Reasoning}},
  author = {Lee, Heekyung and Wang, Zirui and Ryan, Fiona and Chan, David M. and Darrell, Trevor and Bai, Yutong},
  year = {2026}, eprint = {2612.03204}, archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2612.03204v1}
}

@misc{P121,
  title = {{Neso: Unlocking Robot-Use Capability in LLMs Efficiently via Reinforcement Learning}},
  author = {Li, Kehan and Xiang, Kun and Cheng, Zesen and Qiao, Pengchong and Zhu, Minghao and Hou, Bohan and Li, Xin and Zeng, Minghua and Huang, Siteng and Zhao, Yaxi and Wang, Xu and Li, Siheng and Liu, Chengju and Yang, Jianfei and Zhao, Deli and Chen, Mingxiu},
  year = {2026}, eprint = {2612.02557}, archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2612.02557v1}
}

@misc{P122,
  title = {{Low-cost phone-and-ToF reconstruction of a robot workspace: how depth supervision and evaluation choices affect geometric fidelity}},
  author = {Jaroš, Miroslav and Pitner, Tomáš and Hejčík, Viktor},
  year = {2026}, howpublished = {Machine Vision and Applications manuscript and Zenodo reproduction package},
  doi = {10.5281/zenodo.24755681}, url = {https://doi.org/10.5281/zenodo.24755681}
}
""")

text = README.read_text(encoding="utf-8")
text = text.replace("核心清单含 124 个数据集，文献表含 117 条研究记录。", "核心清单含 128 个数据集，文献表含 122 条研究记录。", 1)
text = text.replace("最新增量：[12 月 3 日 22:32 四方向并行增量、六项数据工件与七篇研究](updates/2026-12-03/2232-parallel/)。", "最新增量：[12 月 3 日 23:42 四方向并行增量、四项数据、五篇研究与一项实质纠错](updates/2026-12-03/2342-parallel/)。\n\n上一轮：[12 月 3 日 22:32 四方向并行增量、六项数据工件与七篇研究](updates/2026-12-03/2232-parallel/)。", 1)
text = text.replace("| AI × 机器人 | 38 |", "| AI × 机器人 | 41 |", 1)
text = text.replace("| AI × 机电一体化 | 28 |", "| AI × 机电一体化 | 29 |", 1)
text += "\n\nD132–D135 于 2026-12-03 23:42 并行复核。D132把2020 IEEE DataPort旧电机数据与2026新TSFM/LLM论文分开，按recording分组后跨负载插值可达0.82，但高到低负载仅0.22–0.40；D133固定APRO并标明公开答案、无隐藏split、纯仿真与R3仅模型子集；D134固定Neso-18K的45.228GB树、权重修订和无损代表轨迹，并将成功轨迹选择偏差与同scene/state近邻泄漏单列；D135保留Phone+ToF的固定session、许可、代码与2732项数值校验，同时明确联合位姿精化造成的transductive边界。P118另以三套旧轴承档案完成实体轴承/记录文件级评估。D29/P23经完整归档复核后纠正D1–D12映射会错545/590的实质问题。完整证据见23:42批次。\n"
README.write_text(text, encoding="utf-8")
