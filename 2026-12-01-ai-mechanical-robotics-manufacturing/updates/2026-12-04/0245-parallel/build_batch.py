#!/usr/bin/env python3
"""Merge the verified 02:45 Shanghai batch without touching unrelated files."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DATASETS = ROOT / "datasets.csv"
PAPERS = ROOT / "papers" / "papers.csv"


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        fields = list(reader.fieldnames or [])
    return rows, fields


def write_csv(path, fieldnames, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


datasets, dfields = read_csv(DATASETS)
papers, pfields = read_csv(PAPERS)
dataset_ids = {r["dataset_id"] for r in datasets}
paper_ids = {r["paper_id"] for r in papers}

if len(datasets) == 137 and len(papers) == 136 and {"D142", "D143", "D144"} <= dataset_ids:
    print("batch already merged; no changes made")
    raise SystemExit(0)

assert len(datasets) == 134 and len(papers) == 133
assert not ({"D142", "D143", "D144"} & dataset_ids)
assert not ({"P134", "P135", "P136"} & paper_ids)

d141 = next(r for r in datasets if r["dataset_id"] == "D141")
d141.update({
    "version_or_revision": "8e436ea7fa25489f660376dea7c338b41554ae65（移动main，无tag）",
    "version_release_date": "2026-12-04",
    "repository_snapshot_date": "2026-12-04",
    "unit_zh": "episodes；974544367 frames、约9023.56小时；9284 files/1543371247192 API usedStorage bytes",
    "relationship_zh": "2026-06/10旧论文配2026-12-04数据上传完成度修正；论文12源/9606h与公开8源/9023.56h分开",
    "access_zh": "固定提交公开；本次revision只修正上传完成度/存储规模，语义episode与frame总数未变；部分媒体需按上游条款取得，不再分发",
    "included_directory": "updates/2026-12-04/0245-parallel/egosteer_correction/",
    "evidence_type_zh": "arXiv v2+作者项目页+HF 2026-12-03T18:49:01Z固定API/tree复核；语义规模未变",
})

new_datasets = [
    {
        "dataset_id": "D142",
        "domain_zh": "机电一体化",
        "dataset_title": "C-PHAST artifacts",
        "official_url": "https://huggingface.co/datasets/cvc-lab/c-phast-artifacts",
        "doi": "10.48550/arXiv.2612.03677",
        "version_or_revision": "95c7a51a2304bf5f20ae97a99b54dd7022bb4c8f",
        "first_release_date": "2026-12-03",
        "version_release_date": "2026-12-03",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "Boston Dynamics Spot六条实机数值遥测、冻结候选输入、模型检查点与held-out预测；另含ANYmal-D和Go2仿真/控制工件",
        "count": "6",
        "unit_zh": "Spot recordings；全包1461 files/913337842 bytes；82个重叠20秒候选；5 folds×2 seeds×5 models",
        "dataset_license": "Apache-2.0",
        "paper_id": "P134",
        "relationship_zh": "论文2026-12-02首发，数据与复现实验包2026-12-03首次公开，分别标日",
        "access_zh": "官方固定提交完整可访问；本批合法保留完整文件清单、splits.json、一条2232×15 Parquet实机遥测及去标识50行代表表",
        "included_directory": "updates/2026-12-04/0245-parallel/cphast/",
        "scope_note_zh": "动力学为leave-one-recording-out；82个候选时间重叠，4152个菜单比较彼此依赖，不能当独立硬件试验。Spot replay输入含预测区间内记录到的body wrench/arm motion，属于held-out retrospective replay而非command-only闭环规划；同机器人/场地限制跨设备泛化。",
        "ai_model_zh": "C-PHAST组合式port-Hamiltonian世界模型；与RWM、DreamerV3 RSSM等比较，并用于Go2动作选择",
        "tested_protocol_or_result_zh": "Spot功率RMSE 10.96W、20秒功误差64.5J、90.47%选择在实测最优能耗1%内；35461参数对RWM 1378056/DreamerV3 6726180。Go2 20情景平均存活121.80步，nominal为114.65。",
        "evidence_type_zh": "arXiv v1全文+作者项目页+HF固定提交/官方SHA-256清单/冻结划分/检查点与预测；代表Parquet逐行校验",
        "ai_evidence_url": "https://arxiv.org/abs/2612.03677v1",
    },
    {
        "dataset_id": "D143",
        "domain_zh": "智能制造",
        "dataset_title": "FactoryNet v4",
        "official_url": "https://huggingface.co/datasets/Forgis/FactoryNet",
        "doi": "10.48550/arXiv.2605.09081",
        "version_or_revision": "3bea3cfc10545d898604f93170108576fd46d518（论文v5口径；官方当前synthetic仍未完整上传）",
        "first_release_date": "2026-03-03",
        "version_release_date": "2026-10-08",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "UR3/KUKA KR10真实实验、voraus-AD/AURSAD/UMich CNC公开源重整，以及Isaac Sim合成工业任务",
        "count": "56591",
        "unit_zh": "论文v5主规模episodes/约113M timesteps；14847 real已final+41744 synthetic论文范围；另1553 real counterfactual不得并入主数",
        "dataset_license": "逐子集：作者real与synthetic MIT；voraus CC BY-NC-SA 4.0；AURSAD CC BY 4.0；UMich CNC沿用源条款/论文注CC0",
        "paper_id": "P135",
        "relationship_zh": "数据2026-03创建、论文v1 2026-05；2026-10数据实质扩充/论文v5，作为历史漏收回补，不冒充12月新发",
        "access_zh": "部分公开：real subsets已final；固定快照loader为13687820412 bytes、40592518 rows×125 columns，仓库usedStorage 26215447506 bytes。论文Isaac Sim 5.1五臂41744条仍在上传，不能声称完整v5已开放。",
        "included_directory": "updates/2026-12-04/0245-parallel/factorynet/",
        "scope_note_zh": "voraus-AD按官方episode split；全corpus无统一冻结split。真实fault测试是单two-class session内A/B episode halves，program/source/day/speed可预测标签；随机time-row或重叠窗会强泄漏。Synthetic validity gate偏向能产生可测trace的fault，跨机器人还混入制造商、程序与节奏差异。",
        "ai_model_zh": "三层MLP的S-E-F-C角色异常检测；MiniRocket+ridge的phase/fault sim-to-real与real-to-real迁移",
        "tested_protocol_or_result_zh": "voraus 948 healthy训练/1174测试时Setpoint→torque Feedback AUROC 94.8±0.3，MVT-Flow 93.6±5.7；未校准sim→real fault区间均含0.5，例如0.583[0.487,0.685]和0.491[0.388,0.597]。单UR3 payload校准0.61升至0.91–0.98，仅是case study。",
        "evidence_type_zh": "arXiv v5全文+作者HF固定提交/API/数据卡与逐子集许可；独立审计确认当前synthetic覆盖不完整",
        "ai_evidence_url": "https://arxiv.org/abs/2605.09081v5",
    },
    {
        "dataset_id": "D144",
        "domain_zh": "机械",
        "dataset_title": "Fracture-Bench source datasets (AT2 and PF-CZM)",
        "official_url": "https://archive.data.jhu.edu/dataset.xhtml?persistentId=doi%3A10.7281%2FT1XFF19O&version=2.0",
        "doi": "10.7281/T1XFF19O; 10.7281/T1RZFI3I",
        "version_or_revision": "Dataset 1 v2（ML-ready 2025-04-24）；Dataset 2 v1（2025-11-03）",
        "first_release_date": "2025-01-29",
        "version_release_date": "2025-11-03",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "二维准静态相场断裂有限元仿真：AT2超弹性多裂纹与PF-CZM功能梯度板裂纹路径",
        "count": "5000",
        "unit_zh": "simulations；D1 1000×44 steps×128×128，900/100；D2 4000×31 steps×128×256，3600/400",
        "dataset_license": "数据CC BY 4.0；Dataset 2脚本Software Description为MIT",
        "paper_id": "P136",
        "relationship_zh": "2025两个旧机构数据集配2026-11-02新基准论文，数据与论文日期分开；D1原始ZIP页面称100 realizations而ML-ready为1000，保留不一致",
        "access_zh": "JHU原始/ML-ready大包可访问；D1约41.6GB原始+19.3/2.1GB train/test，D2约6.4GB原始+39.7GB train/test。本批仅合法保存8988-byte MIT/CC BY脚本ZIP与校验和。",
        "included_directory": "updates/2026-12-04/0245-parallel/fracture_bench/",
        "scope_note_zh": "固定随机900/100划分只测稠密输入空间插值，D2四种夹杂配置均跨train/test。论文没有validation，并以test MSE决定停止和最低test checkpoint，故数值是测试集参与选择后的参考上界，非无偏泛化估计；22→44步仍是同轨迹时间插值。",
        "ai_model_zh": "FNO、DeepONet、Latent DeepONet、UNet、conditional DDPM相场场预测代理",
        "tested_protocol_or_result_zh": "D1 FNO/LatentDON/UNet test MSE为2e-6/7e-6/1e-5；D2 cDDPM/UNet/FNO为0.45e-4/2.93e-4/3.85e-4，推理约706s/5.9ms/0.16s；均受test选模偏差。",
        "evidence_type_zh": "arXiv v1全文+JHU机构数据页/DOI/固定文件MD5与许可；实际提取Dataset 2脚本ZIP并核验SHA-256",
        "ai_evidence_url": "https://arxiv.org/abs/2611.03473v1",
    },
]

new_papers = [
    {
        "paper_id": "P134", "domain_zh": "机电一体化",
        "title": "C-PHAST: Compositional Port-Hamiltonian World Models for Structured Dynamics Transfer",
        "authors_bibtex": "Bhardwaj, Shubham and Bajaj, Chandrajit", "venue": "arXiv",
        "publication_type": "preprint", "primary_date": "2026-12-02",
        "date_type_zh": "arXiv v1首次提交11:49:47 UTC", "revision_date": "",
        "identifier": "2612.03677", "dataset_ids": "D142",
        "canonical_url": "https://arxiv.org/abs/2612.03677v1",
        "publisher_or_fulltext_url": "https://arxiv.org/html/2612.03677v1",
        "pdf_url": "https://arxiv.org/pdf/2612.03677v1",
        "method_zh": "组合式port-Hamiltonian世界模型把机械互连与电气读出分开学习，并在Spot能耗反事实、ANYmal-D到Go2迁移和Go2推扰恢复动作选择中比较。",
        "limitation_zh": "Spot的82个20秒候选相互重叠，4152个比较不独立；retrospective replay使用记录到的body wrench和arm motion，不是command-only闭环规划。leave-one-recording-out仍局限同机器人/同场地。",
    },
    {
        "paper_id": "P135", "domain_zh": "智能制造",
        "title": "FactoryNet: A Large-Scale Dataset toward Industrial Time-Series Foundation Models",
        "authors_bibtex": "Petersen, Jonas and Jawahar, Pratik and Maggioni, Riccardo and Huou, Alexandre and Othman, Karim and Mazzoleni, Camilla and Cozzi, Matteo and Gajewski, Marek and Paloschi, Davide and Lombardi, Gian-Alessandro and Ignuta-Ciuncanu, Matei C. and Porath, Lior and Martelli, Federico and Petersen, Philipp Christian",
        "venue": "arXiv; ICML 2026 AI4Physics/FMSD workshops", "publication_type": "preprint",
        "primary_date": "2026-05-09", "date_type_zh": "arXiv v1首次提交17:45:36 UTC；数据更早于2026-03创建",
        "revision_date": "2026-10-08", "identifier": "2605.09081", "dataset_ids": "D143",
        "canonical_url": "https://arxiv.org/abs/2605.09081v5",
        "publisher_or_fulltext_url": "https://arxiv.org/html/2605.09081v5",
        "pdf_url": "https://arxiv.org/pdf/2605.09081v5",
        "method_zh": "把工业时序映射为Setpoint-Effort-Feedback-Context角色，使用MLP做单机异常检测，并以MiniRocket+ridge审计跨仿真臂、真实机器人和sim-to-real阶段/故障迁移。",
        "limitation_zh": "当前官方快照的五臂synthetic v5仍未完整上传；真实fault仅单session内A/B episode halves，program/day/source/speed可预测标签；未校准sim-to-real故障区间全部包含机会水平，单UR3校准不能泛化。",
    },
    {
        "paper_id": "P136", "domain_zh": "机械",
        "title": "Fracture-Bench: A Controlled Benchmark Suite for Machine Learning Surrogates in Phase-Field Fracture Mechanics",
        "authors_bibtex": "Krishnan U., Meenu and Hakimzadeh, Maryam and Saha, Indrashish and Rashid, Meer Mehran and Graham-Brady, Lori and Goswami, Somdatta",
        "venue": "arXiv", "publication_type": "preprint", "primary_date": "2026-11-02",
        "date_type_zh": "arXiv v1首次提交17:13:22 UTC；Engineering Fracture Mechanics仅为目标期刊",
        "revision_date": "", "identifier": "2611.03473", "dataset_ids": "D144",
        "canonical_url": "https://arxiv.org/abs/2611.03473v1",
        "publisher_or_fulltext_url": "https://arxiv.org/html/2611.03473v1",
        "pdf_url": "https://arxiv.org/pdf/2611.03473v1",
        "method_zh": "在两个相场断裂机构数据集上统一比较FNO、DeepONet、Latent DeepONet、UNet和conditional DDPM的场误差、训练时间、推理时间与参数量。",
        "limitation_zh": "没有独立validation；D1以test MSE阈值控制停止并取24小时内最小test误差，D2保留最低test error checkpoint。随机配置内划分只测插值，报告结果不能视作无偏SOTA。",
    },
]

datasets.extend(new_datasets)
papers.extend(new_papers)
write_csv(DATASETS, dfields, datasets)
write_csv(PAPERS, pfields, papers)
write_csv(HERE / "datasets_added.csv", dfields, new_datasets)
write_csv(HERE / "papers_added.csv", pfields, new_papers)

correction_fields = ["id", "change", "evidence", "risk"]
write_csv(HERE / "corrections.csv", correction_fields, [{
    "id": "D141",
    "change": "固定revision从ebdc4c更新为8e436e；文件数7436→9284、API usedStorage 964613873207→1543371247192 bytes；语义episode/frame不变",
    "evidence": "HF official API fixed revision, lastModified 2026-12-03T18:49:01Z",
    "risk": "这是上传完成度/版本修正，不得误写成新增300万episodes",
}])

review_fields = ["candidate", "decision", "reason"]
reviews = [
    {"candidate": "C-PHAST", "decision": "纳入D142/P134", "reason": "12月3日首次公开Apache-2.0实机遥测、冻结划分、检查点与预测；Spot/Go2有实际AI评估"},
    {"candidate": "FactoryNet", "decision": "纳入D143/P135（历史漏收、部分公开）", "reason": "真实工业数据和负迁移结果质量高；当前synthetic v5仍未完整上传，明确降级覆盖"},
    {"candidate": "Fracture-Bench", "decision": "纳入D144/P136（历史漏收、test选模警告）", "reason": "两个JHU数据集、五类模型与固定规模可核；没有validation且test参与checkpoint选择"},
    {"candidate": "EgoSteer", "decision": "修正D141", "reason": "官方main继续上传，语义规模不变，仅固定revision/文件数/存储规模"},
    {"candidate": "SUDA-400K", "decision": "继续暂缓", "reason": "上海02:45后虽新增约20.8GB，但manual gated、无许可证、数据卡返回401且无论文split闭环"},
    {"candidate": "Praxis-1 eval", "decision": "继续暂缓数据条目", "reason": "README/元数据公开但原始rollouts实际401 gated；基础预训练语料未公开"},
    {"candidate": "SomaWAM/WARP/NEPD", "decision": "暂缓", "reason": "实际实验充分但当前缺带版本、明确许可且可访问的原始训练/实验包"},
    {"candidate": "MPW-AD", "decision": "暂缓", "reason": "原始数据可申请但配套论文未公开，暂无可核对模型结果"},
]
write_csv(HERE / "candidate_review.csv", review_fields, reviews)

readme = ROOT / "README.md"
text = readme.read_text(encoding="utf-8")
text = text.replace("核心清单含 134 个数据集，文献表含 133 条研究记录。", "核心清单含 137 个数据集，文献表含 136 条研究记录。", 1)
text = text.replace(
    "最新增量：[12 月 4 日 01:33 四方向并行增量、三项数据、六篇研究与RoboFailAtlas实质纠错](updates/2026-12-04/0133-parallel/)。",
    "最新增量：[12 月 4 日 02:45 四方向并行增量、三项数据、三篇研究与EgoSteer版本修正](updates/2026-12-04/0245-parallel/)。\n\n上一轮：[12 月 4 日 01:33 四方向并行增量、三项数据、六篇研究与RoboFailAtlas实质纠错](updates/2026-12-04/0133-parallel/)。",
    1,
)
text = text.replace("| AI × 机械 | 26 |", "| AI × 机械 | 27 |", 1)
text = text.replace("| AI × 机电一体化 | 29 |", "| AI × 机电一体化 | 30 |", 1)
text = text.replace("| AI × 智能制造 | 33 |", "| AI × 智能制造 | 34 |", 1)
text += "\n\nD142–D144 于 2026-12-04 02:45 批次并行复核。D142固定C-PHAST的6条Spot实机记录、leave-one-recording-out划分、5×2×5检查点与预测，同时把82个重叠候选/4152个相关比较和retrospective replay边界单列；D143把FactoryNet的14,847条final real、论文41,744条synthetic与1,553条附加counterfactual分开，并明确官方当前synthetic快照尚未完整达到v5；D144把两个2025 JHU旧数据集与2026新基准论文分开，且把用test MSE停止/选checkpoint标为严重偏差。D141只更新移动main的固定revision、9,284文件和1.543TB API存储，语义episode/frame总数未变。完整证据、代表原件和校验和见02:45批次。\n"
readme.write_text(text, encoding="utf-8")

notes = ROOT / "papers" / "reading_notes_zh.md"
notes_text = notes.read_text(encoding="utf-8")
notes_text += """

## P134 · C-PHAST：leave-one-recording-out更可信，但重叠菜单不是独立硬件试验

组合式port-Hamiltonian世界模型在6条Spot记录上得到10.96 W功率RMSE和64.5 J的20秒功误差；90.47%的菜单选择位于实测最优能耗1%内，模型只有35,461参数。公开包给出82-candidate输入、5 folds×2 seeds×5 models检查点和held-out预测。不过82个20秒候选时间重叠，4,152个比较彼此依赖；replay还使用记录到的body wrench和arm motion，不能解释成command-only闭环规划。Go2的20情景动作选择平均存活121.80步，对nominal 114.65。

论文2026-12-02首发、数据12-03公开 · [arXiv v1](https://arxiv.org/abs/2612.03677v1) · [固定数据](https://huggingface.co/datasets/cvc-lab/c-phast-artifacts/tree/95c7a51a2304bf5f20ae97a99b54dd7022bb4c8f) · [证据包](../updates/2026-12-04/0245-parallel/cphast/)

## P135 · FactoryNet：真实工业负结果有价值，但当前synthetic公开覆盖仍不完整

论文v5主规模为56,591 episodes/约113M timesteps，其中14,847条real已经final、41,744条Isaac Sim五臂synthetic是论文范围；另有1,553条real counterfactual，不能并入主数。官方当前快照仍在补传v5 synthetic，因此条目标成“部分公开”。voraus官方948/1,174 episode split上，Setpoint→torque Feedback MLP为94.8±0.3 AUROC；未校准sim→real fault的全部置信区间包含0.5。单UR3 payload校准把0.61提高到0.91–0.98只是case study，真实fault又受session/program/day/speed混杂。

数据2026-03创建、论文v5 2026-10 · [arXiv v5](https://arxiv.org/abs/2605.09081v5) · [固定数据](https://huggingface.co/datasets/Forgis/FactoryNet/tree/3bea3cfc10545d898604f93170108576fd46d518) · [证据包](../updates/2026-12-04/0245-parallel/factorynet/)

## P136 · Fracture-Bench：五种代理模型可比较，但测试集参与停止和选模

两个2025 JHU数据集共5,000个相场断裂模拟。D1中FNO/LatentDON/UNet test MSE为2e-6/7e-6/1e-5；D2中cDDPM/UNet/FNO为0.45e-4/2.93e-4/3.85e-4，但推理约706 s/5.9 ms/0.16 s。论文没有validation：D1以test阈值控制停止并取24小时内最低test MSE，D2也保留最低test-error checkpoint。因此数值只能视作测试集参与选择后的参考上界；随机配置内划分和22→44步同轨迹插值也不证明OOD泛化。

旧数据2025、论文2026-11-02 · [arXiv v1](https://arxiv.org/abs/2611.03473v1) · [D1](https://doi.org/10.7281/T1XFF19O) · [D2](https://doi.org/10.7281/T1RZFI3I) · [证据包](../updates/2026-12-04/0245-parallel/fracture_bench/)
"""
notes.write_text(notes_text, encoding="utf-8")

bib = ROOT / "papers" / "references.bib"
bib_text = bib.read_text(encoding="utf-8")
bib_text += """

@misc{P134,
  title = {{C-PHAST: Compositional Port-Hamiltonian World Models for Structured Dynamics Transfer}},
  author = {Bhardwaj, Shubham and Bajaj, Chandrajit},
  year = {2026}, eprint = {2612.03677}, archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2612.03677v1}
}

@misc{P135,
  title = {{FactoryNet: A Large-Scale Dataset toward Industrial Time-Series Foundation Models}},
  author = {Petersen, Jonas and Jawahar, Pratik and Maggioni, Riccardo and Huou, Alexandre and Othman, Karim and Mazzoleni, Camilla and Cozzi, Matteo and Gajewski, Marek and Paloschi, Davide and Lombardi, Gian-Alessandro and Ignuta-Ciuncanu, Matei C. and Porath, Lior and Martelli, Federico and Petersen, Philipp Christian},
  year = {2026}, eprint = {2605.09081}, archivePrefix = {arXiv},
  doi = {10.48550/arXiv.2605.09081}, url = {https://arxiv.org/abs/2605.09081v5}
}

@misc{P136,
  title = {{Fracture-Bench: A Controlled Benchmark Suite for Machine Learning Surrogates in Phase-Field Fracture Mechanics}},
  author = {Krishnan U., Meenu and Hakimzadeh, Maryam and Saha, Indrashish and Rashid, Meer Mehran and Graham-Brady, Lori and Goswami, Somdatta},
  year = {2026}, eprint = {2611.03473}, archivePrefix = {arXiv},
  doi = {10.48550/arXiv.2611.03473}, url = {https://arxiv.org/abs/2611.03473v1}
}
"""
bib.write_text(bib_text, encoding="utf-8")

print("built D142-D144, P134-P136, corrected D141, updated README/notes/BibTeX")
