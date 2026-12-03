#!/usr/bin/env python3
"""Integrate the 22:32 Shanghai research batch deterministically."""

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
REL = "updates/2026-12-03/2232-parallel"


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
dataset_ids = {row["dataset_id"] for row in dataset_rows}
paper_ids = {row["paper_id"] for row in paper_rows}
if dataset_ids & {"D126", "D127", "D128", "D129", "D130", "D131"}:
    raise SystemExit("target dataset ID already exists")
if paper_ids & {"P111", "P112", "P113", "P114", "P115", "P116", "P117"}:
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
        dataset_id="D126", domain_zh="机械",
        dataset_title="Uncertainty-Calibrated XAI-LLM Fault Diagnosis Reproducibility Bundle v1.0",
        official_url="https://zenodo.org/records/24284078", doi="10.5281/zenodo.24284078",
        version_or_revision="v1.0；fixed record 24284078；concept DOI 10.5281/zenodo.24284077",
        first_release_date="2026-11-16", version_release_date="2026-11-16", repository_snapshot_date="2026-12-03",
        data_origin_zh="公开TEP仿真过程与CWRU轴承信号上的分类、校准、IG归因和LLM解释复现实验工件",
        count="1296", unit_zh="唯一model-condition LLM记录：1232回答、64系统abstention；ZIP 2124745 bytes/113项",
        dataset_license="Zenodo包MIT；TEP原始数据为自定义公共领域奉献并要求署名；CWRU机构页未见明确再分发许可",
        paper_id="P111", relationship_zh="2026-11-16固定工件支持2026-11-26 Sensors论文；TEP/CWRU原始输入须分别从官方入口取得",
        access_zh="官方ZIP完整核验MD5 6f5d50884309e7e556f26a498e1b0590、SHA-256、113项CRC；本批保留完整2.12MB包",
        included_directory=f"{REL}/xai_llm_fault_diagnosis/",
        scope_note_zh="TEP按simulation run成组；CWRU主测试为同一0hp录制的时间段，修订CV先分原始段再建窗；归档旧window-fold约4.8%验证窗与训练共享原始样本。IG/LLM证据遵循不等于物理根因正确",
        ai_model_zh="XGBoost、1D-CNN、KAN、LSTM、Logistic Regression；温度缩放、选择性预测、Integrated Gradients；GPT-5 Mini、Qwen3.5-9B、DeepSeek-V4.1-Flash-1017、GLM-5.3-Flash",
        tested_protocol_or_result_zh="TEP XGBoost macro-F1 0.9160±0.0008；CWRU 1D-CNN同录制0.9976±0.0032、独立3hp降至0.5151±0.0263；clean EA@1 TEP 0.3854→0.9792、CWRU 0.3000→1.0000",
        evidence_type_zh="Sensors出版全文+Zenodo v1.0完整包+逐记录结果/划分/窗口重叠独立重算",
        ai_evidence_url="https://doi.org/10.3390/s26237478",
    ),
    blank_dataset(
        dataset_id="D127", domain_zh="机械",
        dataset_title="PreDist Dataset - Operational data of district heating substations labelled with faults and maintenance information",
        official_url="https://zenodo.org/records/19496480", doi="10.5281/zenodo.19496480",
        version_or_revision="v2；fixed record 19496480；concept DOI 10.5281/zenodo.17522254；v1 fixed record 17522255",
        first_release_date="2025-11-04", version_release_date="2026-04-10", repository_snapshot_date="2026-12-03",
        data_origin_zh="一家公用事业、两家制造商的93个真实区域供热换热站十分钟运行数据及故障/维护事件",
        count="11930730", unit_zh="运行CSV行；93站/239 substation-years；73 fault reports、328 disturbances、65 normal events",
        dataset_license="CC BY 4.0", paper_id="P115",
        relationship_zh="2025旧v1数据、2026-04 v2配置类型更新配2026-04-28 Energy在线论文；卷355的7月日期不是首次公开日",
        access_zh="官方v2 ZIP 266814500 bytes；MD5 298b6425df12ee0d93c05bd67efa3b75、SHA-256及全部CRC通过；本批合法保留全部小型元数据和2016行双制造商代表子集",
        included_directory=f"{REL}/predist/",
        scope_note_zh="事件训练段与7天测试窗隔两周，但criticality阈值/超参数与汇总报告复用同一事件语料，无独立event test；人为50:50 fault/normal使precision/reliability偏乐观；时间点不是独立试验单位",
        ai_model_zh="默认autoencoder、小时/星期conditional autoencoder、day-of-year autoencoder；ARCANA根因分析",
        tested_protocol_or_result_zh="每事件最长2年训练、内部80/20、7日测试；评估29/26个M1/M2故障与35/30个normal；conditional AE accuracy 0.98±0.01、F0.5 0.83、precision 0.92、recall 0.60、平均提前4.0天",
        evidence_type_zh="Energy出版全文+Fraunhofer全文+Zenodo v1/v2固定元数据+v2完整ZIP/11930730行独立审计",
        ai_evidence_url="https://doi.org/10.1016/j.energy.2026.141178",
    ),
    blank_dataset(
        dataset_id="D128", domain_zh="机电一体化",
        dataset_title="Preserving Channel Identity in Multivariate Fault Diagnosis reproducibility artifact",
        official_url="https://data.mendeley.com/datasets/jgh87tpkmn/1", doi="10.17632/jgh87tpkmn.1",
        version_or_revision="v1 fixed DOI", first_release_date="2026-10-29", version_release_date="2026-10-29",
        repository_snapshot_date="2026-12-03",
        data_origin_zh="六轮独立驱动底盘39类/21通道仿真故障工件，并以旧UCI Hydraulic Systems实测循环作外部验证",
        count="15444", unit_zh="主仿真1秒窗口；18个run、234轨迹、702 class-run组合；官方5文件合计4345200319 bytes；外部2205个60秒cycle",
        dataset_license="Mendeley v1 CC BY 4.0；随包UCI Hydraulic Systems原始数据同为CC BY 4.0",
        relationship_zh="支持同名未正式发表稿件；截至本批未发现论文DOI，故只建数据/可复现实验工件条目",
        access_zh="官方大包保留入口；本批保留完整485139-byte measured_support、关键结果/划分和4类×1个测试cycle的24000行代表子集，全部校验通过",
        included_directory=f"{REL}/channel_identity_fault_diag/",
        scope_note_zh="18+6个run仍来自同一仿真器/底盘模型族；实车support只有健康背景且故障扰动为软件合成。UCI 36 nuisance groups是工况组合而非采集session，不能证明跨实车泛化",
        ai_model_zh="CA-Net、channel-concat CNN、wide CNN、无注意力池化与attention-concat表示消融；五模型外部液压验证",
        tested_protocol_or_result_zh="主任务run-disjoint 5148/5148/5148；concat accuracy 0.95519±0.00313，attention-concat 0.96212±0.00249；UCI 21/7/8 group-disjoint，joint-CNN 0.99522±0.00368",
        evidence_type_zh="Mendeley固定v1元数据/官方哈希+冻结预测/checkpoint/split manifest+代表原始cycle与独立重算",
        ai_evidence_url="https://doi.org/10.17632/jgh87tpkmn.1",
    ),
    blank_dataset(
        dataset_id="D129", domain_zh="机电一体化",
        dataset_title="Fault Cause Analysis for Wind Turbine-CN-v1.0",
        official_url="https://data.mendeley.com/datasets/m2rjpctxt3/1", doi="10.17632/m2rjpctxt3.1",
        version_or_revision="v1 fixed DOI", first_release_date="2026-11-24", version_release_date="2026-11-24",
        repository_snapshot_date="2026-12-03",
        data_origin_zh="2014-12-29至2018-04-30的中文风机运维故障事件；2026年首次公开，关联IEEE知识增强多阶段推理论文",
        count="5849", unit_zh="事件记录×9字段；818个日期、261个产品类；原始XLSX 887899 bytes",
        dataset_license="CC BY 4.0；本批因数字模式隐私筛查只交付去文本结构子集，不公开复制完整XLSX",
        relationship_zh="2014–2018旧记录、2026-02论文DOI登记与2026-11-24数据首发分开；公开全文不足以核对论文原split/数值，另以独立文本基线补足可执行AI证据",
        access_zh="官方XLSX入口可访问；官方/隔离审计SHA-256 eddcda7da23addbd5f49aed0a3a857a82bf4ba80b8d169118250415fe625cd69一致；本批保留200行去敏结构子集",
        included_directory=f"{REL}/wind_turbine_fault_cause/",
        scope_note_zh="无风机/场站/session标识；48条整行重复、483条现象重复。随机测试有143条现象在训练逐字出现；时间留出重大故障F1降至0.409。批次号不是设备ID",
        ai_model_zh="关联论文：LLM知识抽取、语义/拓扑子图检索、五类链式因果推理与agent响应；独立烟测：字符2–5gram TF-IDF+类平衡logistic regression",
        tested_protocol_or_result_zh="5839有效记录：随机80/20重大故障F1 0.5322；现象成组0.4732；批次成组0.5322；2017-11-04起时间留出0.4092/ROC-AUC0.7430。烟测不是论文KG/LLM任务复现",
        evidence_type_zh="Mendeley固定v1/DataCite+IEEE/重庆大学索引+官方XLSX隔离哈希/结构审计+四划分独立文本基线",
        ai_evidence_url="https://doi.org/10.1109/TII.2026.3658534",
    ),
    blank_dataset(
        dataset_id="D130", domain_zh="智能制造",
        dataset_title="Annotated Image Dataset for Shielded Metal Arc Welding (SMAW) Surface Defect Detection",
        official_url="https://data.mendeley.com/datasets/f7j76vz53p/1", doi="10.17632/f7j76vz53p.1",
        version_or_revision="v1 fixed DOI", first_release_date="2026-08-19", version_release_date="2026-08-19",
        repository_snapshot_date="2026-12-03",
        data_origin_zh="71张3456×3456手机拍摄SS45 SMAW焊缝原图，经5×5无重叠切片并丢弃无标注tile，三类表面缺陷由认证检验员复核",
        count="71", unit_zh="原始拍摄ID；448个处理tile；官方折归档17990 JPEG+11 COCO JSON、18001文件/1157926436 bytes",
        dataset_license="CC BY 4.0", paper_id="P116",
        relationship_zh="实验论文2026-08-03 online，数据v1于08-19公开，Data in Brief数据论文11-11 online；三日期分开",
        access_zh="官方完整目录/每文件SHA-256审计；本批保留11个COCO标注与18001文件元数据压缩包、同源test/train代表图各1，不镜像1.16GB全图",
        included_directory=f"{REL}/smaw/",
        scope_note_zh="test的47个原始拍摄ID中46个也在train/val；虽test与非test字节SHA零重复，仍是同源照片切片/增强的critical leakage。无标注tile已被丢弃，不能估计洁净焊缝误报",
        ai_model_zh="DETR object detector with ResNet-50 backbone；三类spatter、slag inclusion、undercut；REST API与Android部署",
        tested_protocol_or_result_zh="增强训练集五折、官方90-image test；mAP@0.5>0.76、mAP@[0.5:0.95]≈0.56、专家图像级验证71%；应按原始拍摄ID重做group split",
        evidence_type_zh="Welding International全文+Data in Brief全文+Mendeley v1完整目录/COCO/官方哈希+全文件名source-ID泄漏审计",
        ai_evidence_url="https://doi.org/10.1080/09507116.2026.2708882",
    ),
    blank_dataset(
        dataset_id="D131", domain_zh="机器人",
        dataset_title="PhysiOmniDuplex-Bench",
        official_url="https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench",
        version_or_revision="HF revision fd7b058c771c852b0493cd1af450b426ae48d774；创建2026-11-26、更新2026-12-01",
        first_release_date="2026-11-26", version_release_date="2026-12-01", repository_snapshot_date="2026-12-03",
        data_origin_zh="服务机器人交互的受控视听回放：198真实环境、659采集场地、650模型生成会话；并非全部机器人实录",
        count="1507", unit_zh="interaction sessions；四大类/14任务族；固定修订7837文件，原始机器人媒体130会话/3.21小时/约38.06GB",
        dataset_license="CC BY-NC-SA 4.0", paper_id="P117",
        relationship_zh="数据创建早于2026-11-30 arXiv v1，12-01更新固定到fd7b058…；无期刊DOI，不使用未来期号",
        access_zh="官方固定修订公开；本批保留完整7837文件清单、官方元数据和18个任务叶目录代表JSON+README+CSV共123915 bytes，不镜像38.06GB媒体",
        included_directory=f"{REL}/physiomniduplex_bench/",
        scope_note_zh="evaluation-only无train/val/test；公开来源/模型生成污染不可排除。各服务有效分母不齐，商业API与默认turn detection会漂移；语境约束0–3重评分judge尚待核验；不是轨迹/导航/运动控制闭环",
        ai_model_zh="Qwen3.8 Omni Flash Realtime、Doubao Seed Realtime 1.3.0.0、Gemini 3.8 Live、GPT-Realtime-2.1、MOSS Live 1.0",
        tested_protocol_or_result_zh="目标定位各100会话：3%/81%/32%/20%/59%；说话人感知130录制原始/降噪回放，MOSS mapped accuracy 81.1%；Qwen timely audio 72.3%，Gemini已回复样本median首音频1.03s",
        evidence_type_zh="arXiv v1全文+HF固定修订API/数据卡+7837文件清单+18任务叶目录合法代表样本",
        ai_evidence_url="https://arxiv.org/abs/2611.40424v1",
    ),
]

new_papers = [
    blank_paper(
        paper_id="P111", domain_zh="机械",
        title="Uncertainty-Calibrated Fault Diagnosis with XAI-Grounded LLM Explanations",
        authors_bibtex="Ilkay Yelmen and Metin Zontul and Halit Bakir and Seda Karateke", venue="Sensors",
        publication_type="journal", primary_date="2026-11-26", date_type_zh="Version of Record/出版方上线日",
        identifier="10.3390/s26237478", dataset_ids="D126", canonical_url="https://doi.org/10.3390/s26237478",
        publisher_or_fulltext_url="https://www.mdpi.com/1424-8220/26/23/7478", pdf_url="https://www.mdpi.com/1424-8220/26/23/7478/pdf",
        method_zh="在TEP/CWRU上比较五类分类器、温度缩放/选择性预测与IG，再用四种LLM生成受归因约束的解释；固定包公开逐记录输出与审计材料。",
        limitation_zh="CWRU主结果是同一录制内时间切分，独立3hp macro-F1仅0.515；CWRU再分发许可未明，托管LLM会漂移；高evidence adherence不等于物理根因正确。",
    ),
    blank_paper(
        paper_id="P112", domain_zh="机械",
        title="Leakage-Resistant Multi-Sensor VibMamba Network for Interpretable Gearbox Fault Diagnosis Under Variable Load Conditions",
        authors_bibtex="Sherif Said and Emrah Aslan and Yıldırım Özüpak", venue="Eng", publication_type="journal",
        primary_date="2026-12-01", date_type_zh="Version of Record/出版方上线日", identifier="10.3390/eng7120679",
        dataset_ids="D55", canonical_url="https://doi.org/10.3390/eng7120679",
        publisher_or_fulltext_url="https://www.mdpi.com/2673-4117/7/12/679", pdf_url="https://www.mdpi.com/2673-4117/7/12/679/pdf",
        method_zh="MS-VibMambaNet以多尺度卷积tokenizer、传感器注意力和双向选择性状态空间处理四传感器齿轮箱振动；按记录/负载评估并报告校准、噪声和dropout。",
        limitation_zh="仅20个同台架记录；主F1 0.982相对强基线只高0.003，LOLO仍非跨机器。未公开source assignment ledger、预测、权重、主分段/校准成员和完整timing protocol，精确复现不完整。",
    ),
    blank_paper(
        paper_id="P113", domain_zh="机械",
        title="Dynamic Self-Training for Rotating Machinery Fault Diagnosis with Limited Labels: Pseudo-Label Quality and Generalization to Held-Out Records",
        authors_bibtex="Shangyuan Chen and Sha Di and Teng Si and Kui Gao and Jun Hu", venue="Processes",
        publication_type="journal", primary_date="2026-12-03", date_type_zh="出版方上线日期",
        identifier="10.3390/pr14233921", canonical_url="https://doi.org/10.3390/pr14233921",
        publisher_or_fulltext_url="https://www.mdpi.com/2227-9717/14/23/3921", pdf_url="https://www.mdpi.com/2227-9717/14/23/3921/pdf",
        method_zh="QADST以共享1D-CNN、多类头与one-vs-rest头筛选伪标签；与五个对照共享编码器/预算，并以十个paired seeds在整记录留出上评估。",
        limitation_zh="KAt原始数据公开且CC BY-NC 4.0，但齿轮准备信号仅作者索取。轴承同specimen、齿轮同rig；5%标注时QADST并非最佳，517个齿轮接纳中512个集中健康/C3。window-random只作高估反例。",
    ),
    blank_paper(
        paper_id="P114", domain_zh="机械",
        title="Rotor Fault Diagnosis Using ResNet1D–Transformer Feature Fusion",
        authors_bibtex="Shoudong Sun and Yuyan Zhang and Jianing Liu and Jiaqi Shi and Yue Zhang", venue="Machines",
        publication_type="journal", primary_date="2026-12-03", date_type_zh="出版方上线日期",
        identifier="10.3390/machines14121445", canonical_url="https://doi.org/10.3390/machines14121445",
        publisher_or_fulltext_url="https://www.mdpi.com/2075-1702/14/12/1445", pdf_url="https://www.mdpi.com/2075-1702/14/12/1445/pdf",
        method_zh="ResNet1D局部分支、K/V压缩Transformer全局分支与FiLM门控融合，在MaFaulDa/CWRU上做记录级常规、噪声、跨速、十类和未见严重度评估。",
        limitation_zh="常规99.34%仅比Only-CNN高0.12pp，记录级CV差异不显著；跨速89.12%、未见严重度77.78%、CWRU 83.44%。MaFaulDa/CWRU官方页未见标准再分发许可，且无代码、权重或精确划分清单。",
    ),
    blank_paper(
        paper_id="P115", domain_zh="机械",
        title="Enabling predictive maintenance in district heating substations: A labelled dataset and fault detection evaluation framework based on service data",
        authors_bibtex="Cyriana M. A. Roelofs and Edison Guevara Bastidas and Thomas Hugo and Stefan Faulstich and Anna Cadenbach", venue="Energy",
        publication_type="journal", primary_date="2026-04-28", date_type_zh="出版方online日期（卷期为2026-07-15）",
        identifier="10.1016/j.energy.2026.141178", dataset_ids="D127", canonical_url="https://doi.org/10.1016/j.energy.2026.141178",
        publisher_or_fulltext_url="https://doi.org/10.1016/j.energy.2026.141178",
        pdf_url="https://publica-rest.fraunhofer.de/server/api/core/bitstreams/92c59b17-5800-4c3a-8030-b2bf2d7e8054/content",
        method_zh="对93个真实换热站逐事件训练三种autoencoder，并用ARCANA解释异常；最长两年训练、两周gap、七天测试，比较早期告警与误报。",
        limitation_zh="事件语料同时用于阈值五折选择与总结果，无独立事件test；稀有故障有的仅一次。人为50:50 fault/normal使precision/reliability偏乐观，normal事件也可能含未上报故障。",
    ),
    blank_paper(
        paper_id="P116", domain_zh="智能制造",
        title="Deep learning-based detection transformer (DETR) for defect identification in shielded metal arc welding plate joints",
        authors_bibtex="Mohamad Imron Mustajib and Arif Muntasa and Rima Tri Wahyuningrum and Abdullah Basuki Rahmat and Mubessirul Ummah and Deshinta Arrova Dewi and Yuli Panca Asmara and Achmad Bauravindah and Agus Sasmito",
        venue="Welding International", publication_type="journal", primary_date="2026-08-03", date_type_zh="出版方online日期",
        identifier="10.1080/09507116.2026.2708882", dataset_ids="D130", canonical_url="https://doi.org/10.1080/09507116.2026.2708882",
        publisher_or_fulltext_url="https://www.tandfonline.com/doi/full/10.1080/09507116.2026.2708882",
        pdf_url="https://www.tandfonline.com/doi/pdf/10.1080/09507116.2026.2708882",
        method_zh="以ResNet-50 DETR检测SMAW焊缝的飞溅、夹渣与咬边，做增强训练集五折和官方测试，并实现REST API与Android移动检测。",
        limitation_zh="90张test tile对应47个原始拍摄ID，其中46个也出现在train/validation；这是同源照片切片/增强的critical leakage。无标注tile被丢弃，不能评估洁净区域误报；代码和权重未发布。",
    ),
    blank_paper(
        paper_id="P117", domain_zh="机器人",
        title="PhysiOmniDuplex-Bench: A Benchmark for Embodied Interactive Agents in Real-World Physical Environments",
        authors_bibtex="Kang Feng and Yi Wang and Jian Wang and Lin Shen and Dong Liu and Weijie Wang and Mingcai Yuan and Chang Xu and Shaobo Wang and Huijun Zhang and Shaolei Yang and Xiaoye Qu and Zhijun Tu and Anna Wang and Shengqiang Liu and Rachel",
        venue="arXiv", publication_type="preprint", primary_date="2026-11-30", date_type_zh="arXiv v1首次公开",
        identifier="2611.40424", dataset_ids="D131", canonical_url="https://arxiv.org/abs/2611.40424v1",
        publisher_or_fulltext_url="https://arxiv.org/abs/2611.40424v1", pdf_url="https://arxiv.org/pdf/2611.40424v1",
        method_zh="以受控视听回放比较五个实时多模态服务的目标定位、说话人感知、全双工时序和任务语境约束；公开1,507会话及评分材料。",
        limitation_zh="不是物理机器人轨迹/导航/运动控制闭环；公开evaluation-only样本无封存holdout，来源污染与模型生成偏差不可排除。服务有效分母不齐、商业API漂移，语境约束重评分judge尚待核验。",
    ),
]

dataset_rows.extend(new_datasets)
paper_rows.extend(new_papers)
write_table(DATASETS, dataset_fields, dataset_rows)
write_table(PAPERS, paper_fields, paper_rows)
write_table(BATCH / "datasets_added.csv", dataset_fields, new_datasets)
write_table(BATCH / "papers_added.csv", paper_fields, new_papers)

notes_append = """

## P111 · XAI-grounded LLM：遵循归因不等于找到物理根因

固定包公开了五种分类器、校准/选择性预测、IG归因及1,296条四LLM解释记录。TEP按simulation run分组，XGBoost macro-F1为0.9160；CWRU同录制内1D-CNN为0.9976，但独立3hp仅0.5151。clean EA@1在TEP从0.3854升至0.9792、CWRU从0.3000升至1.0000，说明提示能让LLM跟随所给证据；错误排序对照也表明它会忠实跟随错误归因。

2026-11-26 · [论文](https://doi.org/10.3390/s26237478) · [工件v1.0](https://doi.org/10.5281/zenodo.24284078) · [证据包](../updates/2026-12-03/2232-parallel/xai_llm_fault_diagnosis/)

## P112 · MS-VibMambaNet：记录级设计较严谨，但提升很小

20个OEDI齿轮箱记录按文件/负载隔离，主F1为0.982、LOLO为0.977±0.004，模型0.91M参数且2.8 ms/window；相对CNN–BiLSTM–GRU只高0.003 F1。论文没有公开source assignment ledger、逐样本预测、权重和主分段/校准成员，故可收录方法结果，但不能称已端到端精确复现。

2026-12-01 · [论文](https://doi.org/10.3390/eng7120679) · 数据 D55 · [证据包](../updates/2026-12-03/2232-parallel/xai_llm_fault_diagnosis/)

## P113 · QADST：高伪标签精度没有自动转化成跨工况性能

KAt轴承与齿轮箱都先按完整record留出；六种方法共享编码器和更新预算，十个paired seeds固定测试分区。5%标注时QADST轴承/齿轮准确率为90.33%/37.58%，但FixMatch轴承为93.09%、Mean Teacher齿轮为40.70%。齿轮517个接纳标签中512个集中在健康或最深裂纹；window-random比record-held-out高14.99–20.52pp。KAt公开且CC BY-NC 4.0，准备后的齿轮信号只可索取。

2026-12-03 · [论文](https://doi.org/10.3390/pr14233921) · [证据包](../updates/2026-12-03/2232-parallel/today_rotating_machinery_audit/)

## P114 · ResNet1D–Transformer：99%常规结果不能覆盖域移位

MaFaulDa常规准确率99.34±0.05%，但只比Only-CNN高0.12pp；记录级五折优势不显著（p=0.6231）。同一实验台跨速降至89.12%，未见严重度77.78%，CWRU为83.44±8.65%。先按record/file划分再用50%重叠窗避免直接跨集合泄漏；测试文件全段Z-score在流式部署下仍有未来统计风险。两数据官方页未见标准再分发许可，故只链接。

2026-12-03 · [论文](https://doi.org/10.3390/machines14121445) · [证据包](../updates/2026-12-03/2232-parallel/today_rotating_machinery_audit/)

## P115 · PreDist：真实换热站预警，但没有独立事件测试集

93个换热站提供11,930,730行十分钟数据、73个故障报告和65个normal events。三类AE逐事件训练，训练结束距七天测试窗两周；conditional AE的accuracy/F0.5/precision/recall为0.98/0.83/0.92/0.60，平均提前4.0天。但criticality阈值/超参数与汇总报告复用同一事件语料，人为50:50故障/正常还会高估真实precision/reliability。

2026-04-28 online · [论文](https://doi.org/10.1016/j.energy.2026.141178) · [数据v2](https://doi.org/10.5281/zenodo.19496480) · [证据包](../updates/2026-12-03/2232-parallel/predist/)

## P116 · SMAW DETR：官方test几乎全部与训练共享原始照片

71张原始焊缝照片被切成448个有缺陷tile，再扩增为五折归档。DETR/ResNet-50报告mAP@0.5>0.76、mAP@[0.5:0.95]约0.56和71%专家验证。但文件名可恢复原始拍摄ID：test的47个ID中46个也在train/validation；字节零重复不能消除同源切片/增强泄漏。应按71个原始照片ID重新group split，且需要补回无标注tile才能评估洁净焊缝误报。

2026-08-03 online · [论文](https://doi.org/10.1080/09507116.2026.2708882) · [数据v1](https://doi.org/10.17632/f7j76vz53p.1) · [证据包](../updates/2026-12-03/2232-parallel/smaw/)

## P117 · PhysiOmniDuplex-Bench：真实交互回放，不是机器人运动闭环

1,507个会话比较五个实时多模态服务；目标定位各100会话命中率为3%–81%，说话人感知在130段同源录制的原始/降噪回放上评估，全双工任务报告及时回复与首音频延迟。数据含198真实环境、659采集场地和650模型生成会话，不能全称机器人实录；公开benchmark无封存split，商业API会漂移，语境约束0–3重评分judge仍待核验。

2026-11-30 · [arXiv v1](https://arxiv.org/abs/2611.40424v1) · [固定数据修订](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/fd7b058c771c852b0493cd1af450b426ae48d774) · [证据包](../updates/2026-12-03/2232-parallel/physiomniduplex_bench/)
"""
with NOTES.open("a", encoding="utf-8") as handle:
    handle.write(notes_append)

bib_append = """

@article{P111,
  title = {{Uncertainty-Calibrated Fault Diagnosis with XAI-Grounded LLM Explanations}},
  author = {Yelmen, Ilkay and Zontul, Metin and Bakir, Halit and Karateke, Seda},
  journal = {Sensors},
  year = {2026},
  doi = {10.3390/s26237478},
  url = {https://doi.org/10.3390/s26237478}
}

@article{P112,
  title = {{Leakage-Resistant Multi-Sensor VibMamba Network for Interpretable Gearbox Fault Diagnosis Under Variable Load Conditions}},
  author = {Said, Sherif and Aslan, Emrah and Özüpak, Yıldırım},
  journal = {Eng},
  year = {2026},
  doi = {10.3390/eng7120679},
  url = {https://doi.org/10.3390/eng7120679}
}

@article{P113,
  title = {{Dynamic Self-Training for Rotating Machinery Fault Diagnosis with Limited Labels: Pseudo-Label Quality and Generalization to Held-Out Records}},
  author = {Chen, Shangyuan and Di, Sha and Si, Teng and Gao, Kui and Hu, Jun},
  journal = {Processes},
  year = {2026},
  doi = {10.3390/pr14233921},
  url = {https://doi.org/10.3390/pr14233921}
}

@article{P114,
  title = {{Rotor Fault Diagnosis Using ResNet1D--Transformer Feature Fusion}},
  author = {Sun, Shoudong and Zhang, Yuyan and Liu, Jianing and Shi, Jiaqi and Zhang, Yue},
  journal = {Machines},
  year = {2026},
  doi = {10.3390/machines14121445},
  url = {https://doi.org/10.3390/machines14121445}
}

@article{P115,
  title = {{Enabling Predictive Maintenance in District Heating Substations: A Labelled Dataset and Fault Detection Evaluation Framework Based on Service Data}},
  author = {Roelofs, Cyriana M. A. and Bastidas, Edison Guevara and Hugo, Thomas and Faulstich, Stefan and Cadenbach, Anna},
  journal = {Energy},
  year = {2026},
  doi = {10.1016/j.energy.2026.141178},
  url = {https://doi.org/10.1016/j.energy.2026.141178}
}

@article{P116,
  title = {{Deep Learning-Based Detection Transformer (DETR) for Defect Identification in Shielded Metal Arc Welding Plate Joints}},
  author = {Mustajib, Mohamad Imron and Muntasa, Arif and Wahyuningrum, Rima Tri and Rahmat, Abdullah Basuki and Ummah, Mubessirul and Dewi, Deshinta Arrova and Asmara, Yuli Panca and Bauravindah, Achmad and Sasmito, Agus},
  journal = {Welding International},
  year = {2026},
  doi = {10.1080/09507116.2026.2708882},
  url = {https://doi.org/10.1080/09507116.2026.2708882}
}

@misc{P117,
  title = {{PhysiOmniDuplex-Bench: A Benchmark for Embodied Interactive Agents in Real-World Physical Environments}},
  author = {Feng, Kang and Wang, Yi and Wang, Jian and Shen, Lin and Liu, Dong and Wang, Weijie and Yuan, Mingcai and Xu, Chang and Wang, Shaobo and Zhang, Huijun and Yang, Shaolei and Qu, Xiaoye and Tu, Zhijun and Wang, Anna and Liu, Shengqiang and Rachel},
  year = {2026},
  eprint = {2611.40424},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2611.40424v1}
}
"""
with BIB.open("a", encoding="utf-8") as handle:
    handle.write(bib_append)

readme = README.read_text(encoding="utf-8")
old_header = "**核心清单含 118 个数据集，文献表含 110 条研究记录。**"
new_header = "**核心清单含 124 个数据集，文献表含 117 条研究记录。**"
if readme.count(old_header) != 1:
    raise SystemExit("README count marker changed")
readme = readme.replace(old_header, new_header)
old_latest = (
    "最新增量：[12 月 3 日 21:59 四方向并行增量、五项新增、三篇新研究与D119版本纠错]"
    "(updates/2026-12-03/2159-parallel/)。\n\n"
    "上一轮：[12 月 3 日 20:06 四方向并行增量、五项新增、五篇新研究与五项核心纠错]"
    "(updates/2026-12-03/2006-parallel/)。"
)
new_latest = (
    "最新增量：[12 月 3 日 22:32 四方向并行增量、六项数据工件与七篇研究]"
    "(updates/2026-12-03/2232-parallel/)。\n\n"
    "上一轮：[12 月 3 日 21:59 四方向并行增量、五项新增、三篇新研究与D119版本纠错]"
    "(updates/2026-12-03/2159-parallel/)。\n\n"
    "上一批：[12 月 3 日 20:06 四方向并行增量、五项新增、五篇新研究与五项核心纠错]"
    "(updates/2026-12-03/2006-parallel/)。"
)
if readme.count(old_latest) != 1:
    raise SystemExit("README latest marker changed")
readme = readme.replace(old_latest, new_latest)
readme = readme.replace("| AI × 机械 | 24 |", "| AI × 机械 | 26 |", 1)
readme = readme.replace("| AI × 机器人 | 37 |", "| AI × 机器人 | 38 |", 1)
readme = readme.replace("| AI × 机电一体化 | 26 |", "| AI × 机电一体化 | 28 |", 1)
readme = readme.replace("| AI × 智能制造 | 31 |", "| AI × 智能制造 | 32 |", 1)
readme += (
    "\n\nD126–D131 于 2026-12-03 22:32 并行复核。D126 的LLM证据遵循从0.30–0.39升至0.98–1.00，"
    "但独立3hp轴承macro-F1仅0.515；D127的93站PreDist v2有11930730行和真实故障报告，仍无独立事件test且人为50:50事件比例偏乐观；"
    "D128的18个run严格成组但均来自同一仿真器，UCI外部任务也不是车辆故障；D129因无设备ID、重复文本和时间漂移只保留结构子集，并报告四种拆分基线；"
    "D130的官方test虽无字节重复，却有46/47原始拍摄ID跨train/test；D131明确是多模态服务回放而非真实机器人运动闭环。P113/P114均于12月3日首次上线：前者保留伪标签严重类别偏置与window-random高估，"
    "后者保留常规高分之外的跨速、未见严重度和CWRU退化。完整原件/代表子集、许可边界、负结果和校验和见22:32批次。\n"
)
README.write_text(readme, encoding="utf-8")
