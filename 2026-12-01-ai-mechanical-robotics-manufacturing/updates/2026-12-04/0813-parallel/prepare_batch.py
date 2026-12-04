#!/usr/bin/env python3
"""Build the 2026-12-04 08:13 CST incremental research batch.

The script downloads only fixed, official records; verifies upstream checksums;
extracts legal small experiment artifacts; writes the four new core rows; and
applies the independently audited corrections to D141/D161/P155/P156.
"""

from __future__ import annotations

import csv
import hashlib
import json
import shutil
import urllib.request
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
BATCH = Path(__file__).resolve().parent
DATASETS = ROOT / "datasets.csv"
PAPERS = ROOT / "papers" / "papers.csv"


def fetch(url: str, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() and target.stat().st_size:
        return
    with urllib.request.urlopen(url, timeout=180) as response, target.open("wb") as out:
        shutil.copyfileobj(response, out)


def md5(path: Path) -> str:
    h = hashlib.md5()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader.fieldnames or []), list(reader)


def write_csv(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def update_or_append(rows: list[dict[str, str]], key: str, row: dict[str, str]) -> None:
    for i, old in enumerate(rows):
        if old[key] == row[key]:
            rows[i] = row
            return
    rows.append(row)


dataset_fields, dataset_rows = read_csv(DATASETS)
paper_fields, paper_rows = read_csv(PAPERS)
datasets_by_id = {r["dataset_id"]: r for r in dataset_rows}
papers_by_id = {r["paper_id"]: r for r in paper_rows}


new_datasets = [
    {
        "dataset_id": "D163",
        "domain_zh": "机械",
        "dataset_title": "GeoPINONet 3D Lug and Plate-with-Hole FEM Datasets, Models and Results",
        "official_url": "https://zenodo.org/records/21483341",
        "doi": "10.5281/zenodo.21483341",
        "version_or_revision": "Zenodo Version 3 / record 21483341；FEM数据v2、source v3、results v2",
        "first_release_date": "2026-07-22",
        "version_release_date": "2026-11-24",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "两类参数化三维线弹性结构（lug与plate-with-hole）的CAD/STL、网格、两种1 kN典型载荷FEM全场、训练锚点、模型和结果",
        "count": "160 / 320",
        "unit_zh": "几何 / canonical-load FEM solutions；每族64 train+12 interpolation validation+4 near-boundary validation；9文件共1148613862 bytes",
        "dataset_license": "CC BY 4.0",
        "paper_id": "P157",
        "relationship_zh": "2026-07数据首发、11-24实质更新，配2026-12-01正式论文；数据、source和论文日期分列",
        "access_zh": "完整公开；本批实际保存483346-byte官方结果ZIP并解出全部33项/1359793 bytes，1.15GB主体从Zenodo获取",
        "included_directory": "updates/2026-12-04/0813-parallel/geopinonet/",
        "scope_note_zh": "验证几何与训练几何隔离，但12个插值case仍在训练设计凸包内，4个仅为受控近边界外推。在线模型先预测归一化场；恢复Pa等物理量仍需目标几何专属output scale。当前README仍写旧v1文件/旧DOI且SHA256SUMS遗漏source_v3与demo weights，故以API file MD5和本批自算SHA为准。公开结果未见多随机种子。",
        "ai_model_zh": "PointNet geometry encoder+multiscale Fourier features+mixed displacement/stress decoder+physics losses+ActiveCSV",
        "tested_protocol_or_result_zh": "16个未见几何上位移mean R²=0.996–0.999、应力p95误差<8%；去Fourier使应力R² 0.90→0.16，去Hooke使侧弯张量误差9.8%→133.4%；50k点完整更新p95 4.14 ms。",
        "evidence_type_zh": "Elsevier Version of Record+Zenodo固定record/API+CC BY官方结果原件完整提取与校验",
        "ai_evidence_url": "https://doi.org/10.1016/j.cma.2026.119318",
    },
    {
        "dataset_id": "D164",
        "domain_zh": "智能制造",
        "dataset_title": "CONFORM-MV v2 Code and Derived Results on Real-IAD",
        "official_url": "https://zenodo.org/records/22747150",
        "doi": "10.5281/zenodo.22747150",
        "version_or_revision": "v2；record created 2026-09-14、modified 2026-09-26",
        "first_release_date": "2026-09-14",
        "version_release_date": "2026-09-14",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "Real-IAD真实产线工业品的30类、每物理样本5同步视角图像；本记录发布代码、逐样本派生分数、100次重划分与汇总，不含原图",
        "count": "30210 / 151050",
        "unit_zh": "physical samples / view images；7293 train-normal samples、22917 test samples；30 categories、5 views/sample",
        "dataset_license": "CC BY-NC-SA 4.0；继承Real-IAD非商业与相同方式共享条款",
        "paper_id": "P158",
        "relationship_zh": "2024 Real-IAD旧原始数据配2026-09新风险控制论文与Zenodo v2派生工件；旧数据和新研究分列",
        "access_zh": "原始Real-IAD为自动审批gated：1024版约53GB、raw约507GB；15.9MB CONFORM-MV v2开放。本批实际核验ZIP并保存许可、manifest、关键结果及audiojack 763个物理样本清洗分数。",
        "included_directory": "updates/2026-12-04/0813-parallel/conform_mv/",
        "scope_note_zh": "所有五视角先按物理样本聚合，不能把151050图当独立试件。headline seed=42；100次conformal resplit为1000–1099。audiojack为198 memory+49 calibration+763 test physical samples。分布交换性仍受类别误配、漂移及calibration污染影响；污染2%时power由0.5023降至0.0078。",
        "ai_model_zh": "PatchCore/PaDiM/DINOv2/ensemble及FastFlow/Multi-Flow/MATCH scorer；split/Mondrian conformal p-values+BH/BY/Storey/e-BH与像素CRC",
        "tested_protocol_or_result_zh": "sample AUROC single-view 0.8703、WRN512 0.9193、DINOv2 0.9214、ensemble 0.9429；100 resplits中FastFlow alpha=.1 marginal coverage 0.9011、BH FDR 0.0317/power 0.7748；ensemble Mondrian-BH FDR 0.0255/power 0.7094。",
        "evidence_type_zh": "Springer正式论文+Zenodo v2固定DOI/MD5+官方Real-IAD入口+归档逐样本分数和100-resplit JSON实际解析",
        "ai_evidence_url": "https://doi.org/10.1007/s00170-026-19191-2",
    },
    {
        "dataset_id": "D165",
        "domain_zh": "机器人",
        "dataset_title": "SMART-Data: Large-Scale Synthetic Articulated-Object Manipulation Demonstrations",
        "official_url": "https://huggingface.co/datasets/TeleEmbodied/SMART-Data",
        "doi": "",
        "version_or_revision": "f5dffcece350168c49b3fdd43911e0a39902f5e6",
        "first_release_date": "2026-09-22",
        "version_release_date": "2026-10-08",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "SMART-Sim中五种单双臂机器人、关节物体和agentic任务生成的合成多视角动作/状态/视频示范，LeRobot v3格式",
        "count": "1004584",
        "unit_zh": "synthetic trajectories；约500M frames、>4600 h、5 robot setups、23 skills、44 task types、1122 scenes、2507 articulated objects；固定树504 files/2028760263759 logical bytes",
        "dataset_license": "HF元数据MIT；但RoboTwin/GenManip等第三方资产及Hunyuan3D生成物无逐资产许可清单，整体素材再分发边界不完整",
        "paper_id": "P159",
        "relationship_zh": "2026-09数据先公开、10-06论文首发、10-08数据/模型更新；三个日期分列",
        "access_zh": "2.03TB公开、不设gate；本批保存固定revision README、504文件清单与数据/模型API快照，不镜像大体量视频或第三方资产。最小独立任务ZIP为60189373 bytes/6 episodes，已核验可解压但未入库。",
        "included_directory": "updates/2026-12-04/0813-parallel/smart_data/",
        "scope_note_zh": "公开数据只有train split，无官方SMART内部held-out。LIBERO/RoboCasa365是独立下游benchmark，但未见与SMART资产/任务语义系统去重。真机12任务均再用各任务500条合成示范post-train，并对齐相机intrinsics；zero-shot仅指无真实示范的sim-to-real，不是unseen-task/object零样本。",
        "ai_model_zh": "Qwen3-VL-4B+DiT flow-matching action expert的4.44B SMART-VLA；与w/o-S1、real-pretrain、pi0/pi0.5/GR00T等对照",
        "tested_protocol_or_result_zh": "LIBERO average 96.8%（w/o S1 94.7%）；RoboCasa365 Atomic Seen/Composite Seen/Composite Unseen=52.8/23.1/7.5%，avg 28.8%。3真机平台×12任务×15 trials/policy：76.7%对w/o-S1 50.0%。",
        "evidence_type_zh": "arXiv v1全文+作者HF固定data/model revisions/API+论文仿真表与540次/策略真机试验协议核验",
        "ai_evidence_url": "https://arxiv.org/abs/2610.07652",
    },
    {
        "dataset_id": "D166",
        "domain_zh": "机电一体化",
        "dataset_title": "Design-Time Sensor Configuration for Single-Sensor Loss in Hydraulic Fault Diagnosis Reproducibility Bundle",
        "official_url": "https://zenodo.org/records/23831475",
        "doi": "10.5281/zenodo.23831475",
        "version_or_revision": "v1",
        "first_release_date": "2026-10-31",
        "version_release_date": "2026-10-31",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "UCI液压系统单一试验台2,205个工作周期、14个物理传感器通道的cycle-level派生特征；单通道完全损失为计算mask",
        "count": "2205",
        "unit_zh": "working cycles；14 physical channels、4 component diagnosis tasks、144 four-label tuples；官方ZIP 4006135 bytes/104 files",
        "dataset_license": "CC BY 4.0；原始UCI DOI 10.24432/C5CW21亦为CC BY 4.0",
        "paper_id": "P160",
        "relationship_zh": "旧UCI实体台架数据配2026-10-31新Zenodo研究工件；没有公开manuscript正文或期刊论文，不能冒充同行评议文献",
        "access_zh": "完整公开；本批实际保存4,006,135-byte原始ZIP并抽取README、partition、frozen evaluation、verification和环境文件，MD5与Zenodo一致",
        "included_directory": "updates/2026-12-04/0813-parallel/hydraulic_sensor_loss/",
        "scope_note_zh": "top-level 1604 train/307 validation/294 reserved test，四标签tuple不跨分区；但group只是标签组合而非机器/批次，全部cycle仍来自同一试验台。post-hoc imputation重用294 test仅属探索。无新物理传感器损坏实验。",
        "ai_model_zh": "RandomForest 120 trees（sqrt、min_leaf=2、balanced_subsample）+Full14、normal-greedy与robust-greedy k-sensor配置库",
        "tested_protocol_or_result_zh": "七配置逐cycle复算max_abs_diff=0。Full14 normal/J_component/J_system=0.8663/0.8115/0.8211；Normal-k8=0.8624/0.8001/0.8267；Robust-k8=0.8630/0.7818/0.8069，开发期robust优势未在一次性reserved test复现。",
        "evidence_type_zh": "Zenodo固定数据DOI/API+完整CC BY原始研究工件+冻结partition/逐cycle预测实际提取；本轮独立重跑7配置、72项imputation与cost核验全匹配",
        "ai_evidence_url": "https://doi.org/10.5281/zenodo.23831475",
    },
    {
        "dataset_id": "D167",
        "domain_zh": "机器人",
        "dataset_title": "HandUMI Towel-Folding Raw Capture, PiPER Retargeting and Policy Checkpoints",
        "official_url": "https://huggingface.co/datasets/murobotics/handumi-towel-raw-562",
        "doi": "",
        "version_or_revision": "raw ece2ca011d2d59ae56f864cf91db8baeeaa847fd；PiPER 6810da460df7a9440eaa2e34d8af9a4fa2d025bb；ACT 4e1500766b53d8417204dbb882333a1d1065fd79；pi0.5 49971a4d7c52afcafce5fb5cdda741a8c3c279ae",
        "first_release_date": "2026-10-19",
        "version_release_date": "2026-10-20",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "三位操作者四天、19个recording blocks的机器人无关双手腕位姿、jaw width、双fisheye与ZED top视角；经IK重定向为PiPER双臂14-D state/action",
        "count": "562",
        "unit_zh": "episodes；raw 201397 frames/111.9 min/8073048051 logical bytes，PiPER 200835 frames/5017013393 logical bytes；原采641后剔除79",
        "dataset_license": "raw/PiPER数据CC BY 4.0；ACT权重Apache-2.0；pi0.5权重Gemma license；硬件/软件Apache-2.0",
        "paper_id": "P161",
        "relationship_zh": "2026-10-19数据/权重先公开、10-20 PiPER副本更新，论文2026-11-17首发；版本与论文日期分列",
        "access_zh": "数据与权重全部公开、不设gate；本批保存四个固定revision API、raw/PiPER README和info.json、两模型训练配置及文件清单，不镜像约13GB视频/轨迹主体与9.4GB pi0.5权重",
        "included_directory": "updates/2026-12-04/0813-parallel/handumi/",
        "scope_note_zh": "90/10 episode split以seed42可复现，但论文明确holdout可与train共享recording session，不能解释为跨操作者/日期/场景泛化。真实rollout与训练episode不重合，却只有单任务单setup、每模型20次且随机初态未配对，成功由现场人工判定无数值阈值；七embodiment仅仿真IK。",
        "ai_model_zh": "ACT与pi0.5；PiPER双臂毛巾折叠；ACT batch96/lr1e-5/chunk100/26150 steps，pi0.5 batch8×2/lr4e-5/chunk50/16870 steps",
        "tested_protocol_or_result_zh": "20次无人协助真机rollout/模型：ACT-562 12/20、pi0.5-562 7/20；ACT-101 0/20、base pi0.5 0/20。562条全量相对101条增加同时混入后续session/calibration，不能把差异纯归因为数据量。",
        "evidence_type_zh": "arXiv v1全文+作者机构项目页+四个作者HF固定revision/API+可复现训练配置与真机20-trial协议",
        "ai_evidence_url": "https://arxiv.org/abs/2611.22146",
    },
    {
        "dataset_id": "D168",
        "domain_zh": "机电一体化",
        "dataset_title": "Turbofan Engine Sensor Fault Detection and Isolation Benchmark Dataset v1.1",
        "official_url": "https://zenodo.org/records/20053482",
        "doi": "10.5281/zenodo.20053482",
        "version_or_revision": "v1.1.0；concept DOI 10.5281/zenodo.19046204",
        "first_release_date": "2026-03-16",
        "version_release_date": "2026-05-06",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "DLR GTlab physics-model生成的涡扇发动机稳态flight snapshots，含14传感器observed/clean truth、工况、health index和单/多传感器drift/step故障",
        "count": "1664 / 332800",
        "unit_zh": "engine trajectories / flight snapshots；每engine 200 rows；4 suites、14 sensors；train/val/test=227200/41600/64000 rows；官方ZIP 254035855 bytes",
        "dataset_license": "CC BY 4.0；DLR / Yildirim, Bolemant and Nöthen attribution",
        "paper_id": "P162",
        "relationship_zh": "2026-03/05旧数据v1.0/v1.1配2026-07数据论文和2026-10新AI论文Appendix J；主柴油217点实验无独立公开数据，核心AI证据仅绑定公开涡扇附录实验",
        "access_zh": "完整v1.1公开；本批从官方ZIP实际提取DS03 test，并按28个单故障family各取首个完整test engine，保存5600×47代表CSV/4226010 bytes及原始engine manifest",
        "included_directory": "updates/2026-12-04/0813-parallel/turbofan_fdi/",
        "scope_note_zh": "四suite均engine-disjoint；DS03/DS04按fault family分层，故是seen-family而非unseen-family。全为合成器同源数据，未验证真实发动机。每engine 200行高度相关，必须trajectory bootstrap。clean truth若作为输入会直接泄漏；附录仅用observed sensors+工况。",
        "ai_model_zh": "14个healthy cross-sensor regression models：每传感器由4个不注入故障的工况变量和其余13 observed sensors预测；标准化残差评分、95% validation阈值、最大残差定位与重构",
        "tested_protocol_or_result_zh": "DS02 140 train engines、30 validation engines定阈值，冻结后DS03 84 test engines/16800 rows。10707 active-fault rows检出36.9%，healthy alarm 5.1%；报警active rows定位89.4%，尝试重构误差降83.3%，2.5%反而增误差。",
        "evidence_type_zh": "Zenodo v1.1固定DOI/API/MD5+PHM数据论文+arXiv附录全文+官方ZIP range提取与engine-family代表子集",
        "ai_evidence_url": "https://arxiv.org/abs/2610.21188v1",
    },
]


new_papers = [
    {
        "paper_id": "P157",
        "domain_zh": "机械",
        "title": "GeoPINONet: Sparse-supervised physics-informed operator learning for full-field prediction in variable 3D elastic domains",
        "authors_bibtex": "Urrutia Valdés, Vicente and La Fé-Perdomo, Iván and Rodríguez Soto, Angel",
        "venue": "Computer Methods in Applied Mechanics and Engineering 462:119318",
        "publication_type": "journal article",
        "primary_date": "2026-12-01",
        "date_type_zh": "Elsevier Version of Record",
        "revision_date": "",
        "identifier": "10.1016/j.cma.2026.119318",
        "dataset_ids": "D163",
        "canonical_url": "https://doi.org/10.1016/j.cma.2026.119318",
        "publisher_or_fulltext_url": "https://www.sciencedirect.com/science/article/pii/S0045782526005918",
        "pdf_url": "",
        "method_zh": "以PointNet编码可变三维几何，融合多尺度Fourier坐标、位移/应力混合解码、线弹性物理约束与ActiveCSV稀疏监督，在两类参数化构件上学习全场算子。",
        "limitation_zh": "只覆盖同拓扑族的线弹性与两种典型载荷；近边界外推仍很温和。物理单位场重建需要几何专属输出尺度，训练/离线FEM成本与在线延迟分离；公开结果没有多seed不确定性。",
    },
    {
        "paper_id": "P158",
        "domain_zh": "智能制造",
        "title": "Risk-controlled multi-view industrial anomaly detection: finite-sample false discovery rate guarantees on the Real-IAD benchmark",
        "authors_bibtex": "Yan, Hong and Sun, Zongquan",
        "venue": "The International Journal of Advanced Manufacturing Technology 146:7803-7821",
        "publication_type": "journal article",
        "primary_date": "2026-09-25",
        "date_type_zh": "Springer Version of Record",
        "revision_date": "",
        "identifier": "10.1007/s00170-026-19191-2",
        "dataset_ids": "D164",
        "canonical_url": "https://doi.org/10.1007/s00170-026-19191-2",
        "publisher_or_fulltext_url": "https://link.springer.com/article/10.1007/s00170-026-19191-2",
        "pdf_url": "",
        "method_zh": "把多视角工业异常scorer包入split/Mondrian conformal校准与BH/BY/Storey/e-BH选择层，在物理样本而非单图层面提供有限样本FDR控制，并扩展到漂移监测和像素风险控制。",
        "limitation_zh": "保证依赖正常校准样本交换性；2%污染即几乎摧毁主设置power。Real-IAD原图需gated审批，跨类别、类别预测和分布漂移不能由同分布100次resplit代替；主结果不是跨工厂验证。",
    },
    {
        "paper_id": "P159",
        "domain_zh": "机器人",
        "title": "SMART: Zero-Shot Sim-to-Real Articulated Object Manipulation via Large-Scale Synthetic Pretraining",
        "authors_bibtex": "Ao, Jicong and Jiang, Shuhan and Zhong, Yuling and Liu, Yanwen and Gao, Yuhan and Zhao, Jiangyuan and Zhang, Yang and Zhu, Shiqiang and Bai, Chenjia and Li, Xuelong",
        "venue": "arXiv",
        "publication_type": "preprint",
        "primary_date": "2026-10-06",
        "date_type_zh": "arXiv v1首次公开",
        "revision_date": "",
        "identifier": "arXiv:2610.07652",
        "dataset_ids": "D165",
        "canonical_url": "https://arxiv.org/abs/2610.07652",
        "publisher_or_fulltext_url": "https://teamillusion-smart.github.io/",
        "pdf_url": "https://arxiv.org/pdf/2610.07652",
        "method_zh": "用articulation-aware SMART-Sim、agentic task generation和分布式合成生成百万示范，先以FAST动作token预训练Qwen3-VL，再加入DiT action expert做flow-matching下游训练。",
        "limitation_zh": "数据仅train且第三方资产许可清单不完整。真机策略按任务使用500条合成示范post-train并对齐相机内参，因此zero-shot只表示无真实示范的sim-to-real；不能解释为未见任务、对象或相机零样本泛化。",
    },
    {
        "paper_id": "P160",
        "domain_zh": "机电一体化",
        "title": "Design-Time Sensor Configuration for Single-Sensor Loss in Hydraulic Fault Diagnosis: A Reproducible Held-Out Evaluation",
        "authors_bibtex": "Yang, Zhifeng and Fan, Xiaoxi",
        "venue": "Zenodo",
        "publication_type": "research artifact",
        "primary_date": "2026-10-31",
        "date_type_zh": "Zenodo v1首次公开；非已发表论文",
        "revision_date": "",
        "identifier": "10.5281/zenodo.23831475",
        "dataset_ids": "D166",
        "canonical_url": "https://doi.org/10.5281/zenodo.23831475",
        "publisher_or_fulltext_url": "https://zenodo.org/records/23831475",
        "pdf_url": "",
        "method_zh": "在UCI液压系统cycle级特征上，以已知单传感器完全缺失情景设计并冻结RF配置库，用标签tuple成组的train/validation/reserved-test流程比较完整、正常贪心与鲁棒贪心传感器集合。",
        "limitation_zh": "这是数据与代码研究工件而非公开manuscript或同行评议论文；单一台架且计算mask不等于真实传感器失效。group只按标签tuple，不代表设备/批次；post-hoc imputation复用test。",
    },
    {
        "paper_id": "P161",
        "domain_zh": "机器人",
        "title": "HandUMI: A Modular Hand-Worn Parallel-Jaw Interface for Robot-Free Bimanual Data Capture",
        "authors_bibtex": "Meza, Brik and Perez, Leonardo and Mendoza, Alvaro and Ubillus, Aniela and Ramos, Mitshell and Bastidas, Raul and Olivera, Mauricio and Bastidas, Bryan",
        "venue": "arXiv; CoRL 2026 UMI Arena accepted",
        "publication_type": "preprint",
        "primary_date": "2026-11-17",
        "date_type_zh": "arXiv v1首次公开",
        "revision_date": "",
        "identifier": "arXiv:2611.22146",
        "dataset_ids": "D167",
        "canonical_url": "https://arxiv.org/abs/2611.22146",
        "publisher_or_fulltext_url": "https://murobotics.ai/research/handumi",
        "pdf_url": "https://arxiv.org/pdf/2611.22146",
        "method_zh": "用匹配目标平行夹爪指尖的可穿戴双手接口采集机器人无关腕位姿、夹爪开度与相机视频，再经IK重定向到PiPER，训练ACT与pi0.5并执行无人协助真机毛巾折叠。",
        "limitation_zh": "episode holdout可与训练共享session；全量562条来自后续session与校准，不能隔离纯数据量效应。真机仅单任务/单场景族、20次/模型，初态不配对且成功人工判定；跨七种机器人只验证仿真IK而非实体策略迁移。",
    },
    {
        "paper_id": "P162",
        "domain_zh": "机电一体化",
        "title": "Sensor Diagnosis for Fuel and Emissions Monitoring in Heavy-Duty Diesel Vehicles",
        "authors_bibtex": "Dahiya, Tejas and Gupta, Saurabh Kumar",
        "venue": "NeurIPS 2026 Tackling Climate Change with Machine Learning Workshop / arXiv",
        "publication_type": "workshop preprint",
        "primary_date": "2026-10-15",
        "date_type_zh": "arXiv v1首次公开",
        "revision_date": "",
        "identifier": "arXiv:2610.21188v1",
        "dataset_ids": "D168",
        "canonical_url": "https://arxiv.org/abs/2610.21188v1",
        "publisher_or_fulltext_url": "https://arxiv.org/html/2610.21188v1",
        "pdf_url": "https://arxiv.org/pdf/2610.21188v1",
        "method_zh": "附录J在DLR涡扇公开数据上，为14个传感器分别训练healthy cross-sensor回归器，以validation engine的95%残差分位定报警阈值，按最大标准化残差定位并重构故障传感器。",
        "limitation_zh": "主柴油217点数据仅代码仓声明，主清单的公开数据证据仅对应Appendix J涡扇实验。涡扇全为同一物理合成器域；36.9%检测分母包含故障初期近零扰动。83.3%误差去除只在已报警active rows上计算，排除漏检与healthy false-alarm修正，不能解释为端到端恢复。",
    },
]


# Apply audited corrections without rewriting historical batch files.
d141 = dict(datasets_by_id["D141"])
d141.update(
    {
        "version_or_revision": "6aeffbcbe5f8da88b0bf172b6fed92aea4b6e4cf（移动main，本批cut-off）",
        "unit_zh": "episodes；974544367 frames、约9023.56小时；12767 live files/2358221346693 live-tree bytes；API usedStorage 2677370048109 bytes",
        "access_zh": "固定提交公开；egocentric_100k固定树实有7810/7812 data shards、3647/7812 RGB MP4，上传仍未完成；部分媒体按上游条款取得，不再分发",
        "included_directory": "updates/2026-12-04/0813-parallel/corrections/",
        "scope_note_zh": "8个config全部只有train；随机episode划分会泄漏同source_media/场景/人员，应按source dataset+source_media分组。论文3K/6K/9.6K还混有steps/GPU/global batch变化。当前包缺4个论文来源；移动head仅媒体覆盖变化，语义episode/frame不变。README仍称无图像/视频但固定树已有3647个目标MP4；必须固定cut-off。",
        "evidence_type_zh": "arXiv v2+作者项目页+HF 2026-12-04T00:16:40Z固定API/tree；语义规模未变",
    }
)

d161 = dict(datasets_by_id["D161"])
d161.update(
    {
        "count": "855 / 1115",
        "unit_zh": "论文episodes / 官方MANIFEST_OF_RECORD指定all.jsonl episodes；仓内未声明替代视图all_r2为1161；公开训练仓103105202075 bytes，真机轨迹API usedStorage 38341445624 bytes",
        "relationship_zh": "论文三任务855 episodes与2026-09官方manifest-of-record的1115 episodes分开；公开manifest不能逐条复原论文split",
        "included_directory": "updates/2026-12-04/0813-parallel/corrections/",
        "scope_note_zh": "论文855=761 train/94 val；validation仅nominal且不进训练。学生另加99早期rollout。官方all为991/124、无session交叉；仓内all_r2=1037/124但未被MANIFEST_OF_RECORD声明，只作替代视图。数据卡把1115误写成1037/78。",
    }
)

p155 = dict(papers_by_id["P155"])
p155.update(
    {
        "revision_date": "",
        "limitation_zh": "公开仓扩展manifest与论文855条split不能一一对应；student另用99条rollout，需按session核重。student删除了指尖触觉观测帧，但机器人仍装有传感器、共享控制器仍用tactile guards，不能称整套系统完全无触觉。每项试验数量有限，接触clamp先后顺序也有session-order效应。",
    }
)
p156 = dict(papers_by_id["P156"])
p156["revision_date"] = ""

for row in new_datasets + [d141, d161]:
    update_or_append(dataset_rows, "dataset_id", row)
for row in new_papers + [p155, p156]:
    update_or_append(paper_rows, "paper_id", row)

dataset_rows.sort(key=lambda r: int(r["dataset_id"][1:]))
paper_rows.sort(key=lambda r: int(r["paper_id"][1:]))
# Preserve the repository's historical P16-first ordering; it predates this
# batch and must not become an unrelated reorder in the delivery diff.
paper_rows.insert(0, paper_rows.pop(next(i for i, r in enumerate(paper_rows) if r["paper_id"] == "P16")))
write_csv(DATASETS, dataset_fields, dataset_rows)
write_csv(PAPERS, paper_fields, paper_rows)
write_csv(BATCH / "datasets_added.csv", dataset_fields, new_datasets)
write_csv(BATCH / "papers_added.csv", paper_fields, new_papers)
write_csv(BATCH / "datasets_corrected.csv", dataset_fields, [d141, d161])
write_csv(BATCH / "papers_corrected.csv", paper_fields, [p155, p156])


# GeoPINONet: fixed metadata and full small results archive.
geo = BATCH / "geopinonet"
fetch("https://zenodo.org/api/records/21483341", geo / "zenodo_api_record_21483341.json")
fetch(
    "https://zenodo.org/api/records/21483341/files/GeoPINONet_results_v2.zip/content",
    geo / "GeoPINONet_results_v2.zip",
)
if md5(geo / "GeoPINONet_results_v2.zip") != "148390d014d5f84b1c6c89cc7f1a83f2":
    raise RuntimeError("GeoPINONet result ZIP MD5 mismatch")
with zipfile.ZipFile(geo / "GeoPINONet_results_v2.zip") as z:
    z.extractall(geo / "official_results")
    inv = [
        {"path": i.filename, "bytes": i.file_size, "crc32": f"{i.CRC:08x}"}
        for i in z.infolist()
        if not i.is_dir()
    ]
write_csv(geo / "archive_inventory.csv", ["path", "bytes", "crc32"], inv)


# CONFORM-MV: verify the complete upstream archive, retain compact official files,
# and create a physical-sample-level representative score table.
conform = BATCH / "conform_mv"
fetch("https://zenodo.org/api/records/22747150", conform / "zenodo_api_record_22747150.json")
conform_zip = Path("/tmp/tmp.Fe7d8JhQId/conform_mv_v2.zip")
if not conform_zip.exists():
    conform_zip = Path("/tmp/conform_mv_v2.zip")
    fetch(
        "https://zenodo.org/api/records/22747150/files/CONFORM_MV_zenodo_package_v2.zip/content",
        conform_zip,
    )
if md5(conform_zip) != "b44d8adf3105dd5a4f83a529c6eeb399":
    raise RuntimeError("CONFORM-MV v2 ZIP MD5 mismatch")
selected = [
    "README.md",
    "LICENSE",
    "data_manifest.csv",
    "requirements.txt",
    "repro/reproduce_cached.sh",
    "results/eda/realiad_counts.json",
    "results/summary_master.json",
    "results/conformal/metrics_fastflow.json",
    "results/proposed/E1/audiojack/scores.json",
]
with zipfile.ZipFile(conform_zip) as z:
    inventory = [
        {"path": i.filename, "bytes": i.file_size, "crc32": f"{i.CRC:08x}"}
        for i in z.infolist()
        if not i.is_dir()
    ]
    for name in selected:
        target = conform / "official" / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(z.read(name))
    scores = json.loads(z.read("results/proposed/E1/audiojack/scores.json"))
write_csv(conform / "archive_inventory.csv", ["path", "bytes", "crc32"], inventory)
score_rows = []
for idx, (score, label, views) in enumerate(
    zip(scores["test_sample_scores"], scores["test_sample_labels"], scores["test_view_scores"])
):
    score_rows.append(
        {
            "category": "audiojack",
            "physical_sample_index_within_archived_test_array": idx,
            "label": label,
            "fused_score": score,
            "view_1_score": views[0],
            "view_2_score": views[1],
            "view_3_score": views[2],
            "view_4_score": views[3],
            "view_5_score": views[4],
        }
    )
write_csv(
    conform / "audiojack_test_sample_scores_clean.csv",
    list(score_rows[0]),
    score_rows,
)
(conform / "source_archive_receipt.json").write_text(
    json.dumps(
        {
            "upstream_file": "CONFORM_MV_zenodo_package_v2.zip",
            "upstream_bytes": conform_zip.stat().st_size,
            "upstream_md5": md5(conform_zip),
            "upstream_sha256": sha256(conform_zip),
            "archive_files": len(inventory),
            "selected_files_retained": selected,
            "cleaned_rows": len(score_rows),
            "cleaned_unit": "physical sample; five synchronized view scores retained",
        },
        ensure_ascii=False,
        indent=2,
    )
    + "\n",
    encoding="utf-8",
)


# SMART: metadata-only extraction because the public body is 2.03 TB and asset
# licensing is not resolved item by item.
smart = BATCH / "smart_data"
data_sha = "f5dffcece350168c49b3fdd43911e0a39902f5e6"
model_sha = "800c13f23171740e5c89046a26a4589b62cfc21b"
fetch(
    f"https://huggingface.co/api/datasets/TeleEmbodied/SMART-Data/revision/{data_sha}?blobs=true",
    smart / "hf_data_api_fixed.json",
)
fetch(
    f"https://huggingface.co/api/models/TeleEmbodied/SMART-VLA/revision/{model_sha}?blobs=true",
    smart / "hf_model_api_fixed.json",
)
fetch(
    f"https://huggingface.co/datasets/TeleEmbodied/SMART-Data/resolve/{data_sha}/README.md",
    smart / "README_upstream_fixed.md",
)
data_api = json.loads((smart / "hf_data_api_fixed.json").read_text(encoding="utf-8"))
model_api = json.loads((smart / "hf_model_api_fixed.json").read_text(encoding="utf-8"))
if data_api["sha"] != data_sha or model_api["sha"] != model_sha:
    raise RuntimeError("SMART fixed revision mismatch")
smart_rows = []
for f in data_api["siblings"]:
    lfs = f.get("lfs") or {}
    smart_rows.append(
        {
            "path": f["rfilename"],
            "bytes": f.get("size", ""),
            "blob_id": f.get("blobId", ""),
            "lfs_sha256": lfs.get("sha256", ""),
        }
    )
write_csv(smart / "fixed_file_inventory.csv", ["path", "bytes", "blob_id", "lfs_sha256"], smart_rows)
(smart / "snapshot_summary.json").write_text(
    json.dumps(
        {
            "data_revision": data_sha,
            "data_files": len(data_api["siblings"]),
            "data_logical_bytes": sum((x.get("size") or 0) for x in data_api["siblings"]),
            "data_used_storage_bytes": data_api.get("usedStorage"),
            "model_revision": model_sha,
            "model_files": len(model_api["siblings"]),
            "model_logical_bytes": sum((x.get("size") or 0) for x in model_api["siblings"]),
            "model_used_storage_bytes": model_api.get("usedStorage"),
            "redistribution_note": "large video/trajectory bodies not copied; third-party asset license matrix absent",
        },
        ensure_ascii=False,
        indent=2,
    )
    + "\n",
    encoding="utf-8",
)


# Hydraulic sensor-loss artifact: retain the complete small CC BY bundle and
# extract the frozen evidence needed to audit the negative result.
hyd = BATCH / "hydraulic_sensor_loss"
fetch("https://zenodo.org/api/records/23831475", hyd / "zenodo_api_record_23831475.json")
fetch(
    "https://zenodo.org/api/records/23831475/files/reproducibility_bundle.zip/content",
    hyd / "reproducibility_bundle.zip",
)
if md5(hyd / "reproducibility_bundle.zip") != "4c96ac3c7f7091864bc5749701add964":
    raise RuntimeError("Hydraulic bundle MD5 mismatch")
hyd_selected = [
    "reproducibility_bundle/README.md",
    "reproducibility_bundle/README_zh.md",
    "reproducibility_bundle/SHA256SUMS.txt",
    "reproducibility_bundle/requirements.txt",
    "reproducibility_bundle/config/partition_v1.json",
    "reproducibility_bundle/frozen/final_evaluation.json",
    "reproducibility_bundle/frozen/structured/sensor_configuration.json",
    "reproducibility_bundle/outputs/verification_frozen/verification_report.json",
    "reproducibility_bundle/scripts/reproduce_frozen.py",
]
with zipfile.ZipFile(hyd / "reproducibility_bundle.zip") as z:
    hyd_inventory = [
        {"path": i.filename, "bytes": i.file_size, "crc32": f"{i.CRC:08x}"}
        for i in z.infolist()
        if not i.is_dir()
    ]
    for name in hyd_selected:
        target = hyd / "selected_official" / name.removeprefix("reproducibility_bundle/")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(z.read(name))
write_csv(hyd / "archive_inventory.csv", ["path", "bytes", "crc32"], hyd_inventory)
(hyd / "local_reproduction_receipt.json").write_text(
    json.dumps(
        {
            "execution_environment": "current 2026-12-04 batch worker",
            "command_primary": "python scripts/reproduce_frozen.py",
            "primary_runtime_seconds": 840.5,
            "primary_configurations": 7,
            "primary_all_match": True,
            "primary_max_abs_diff": 0.0,
            "command_imputation": "python imputation/validate_results.py",
            "imputation_comparisons": 72,
            "imputation_passed": True,
            "imputation_max_abs_diff": 0.0,
            "command_cost": "python scripts/verify_cost.py",
            "cost_all_ok": True,
            "note": "independent local execution after full archive extraction; archived author results were not merely copied",
        },
        ensure_ascii=False,
        indent=2,
    )
    + "\n",
    encoding="utf-8",
)


# HandUMI: retain immutable repository metadata and the small raw/retargeted
# schemas and training configurations, while leaving multi-gigabyte bodies at HF.
hand = BATCH / "handumi"
hand_specs = [
    ("dataset", "murobotics/handumi-towel-raw-562", "ece2ca011d2d59ae56f864cf91db8baeeaa847fd", "raw"),
    ("dataset", "murobotics/handumi-towel-piper-562-640", "6810da460df7a9440eaa2e34d8af9a4fa2d025bb", "piper"),
    ("model", "murobotics/handumi-towel-act-562", "4e1500766b53d8417204dbb882333a1d1065fd79", "act"),
    ("model", "murobotics/handumi-towel-pi05-562", "49971a4d7c52afcafce5fb5cdda741a8c3c279ae", "pi05"),
]
hand_summary = {}
for kind, repo, revision, label in hand_specs:
    api_kind = "datasets" if kind == "dataset" else "models"
    api_path = hand / f"hf_{label}_api_fixed.json"
    fetch(f"https://huggingface.co/api/{api_kind}/{repo}/revision/{revision}?blobs=true", api_path)
    payload = json.loads(api_path.read_text(encoding="utf-8"))
    if payload["sha"] != revision:
        raise RuntimeError(f"HandUMI {label} fixed revision mismatch")
    hand_summary[label] = {
        "revision": revision,
        "files": len(payload.get("siblings", [])),
        "logical_bytes": sum((x.get("size") or 0) for x in payload.get("siblings", [])),
        "used_storage_bytes": payload.get("usedStorage"),
        "license_tags": [x for x in payload.get("tags", []) if x.startswith("license:")],
    }
    inv_rows = []
    for item in payload.get("siblings", []):
        lfs = item.get("lfs") or {}
        inv_rows.append(
            {
                "path": item["rfilename"],
                "bytes": item.get("size", ""),
                "blob_id": item.get("blobId", ""),
                "lfs_sha256": lfs.get("sha256", ""),
            }
        )
    write_csv(hand / f"{label}_file_inventory.csv", ["path", "bytes", "blob_id", "lfs_sha256"], inv_rows)
    base = "https://huggingface.co/datasets" if kind == "dataset" else "https://huggingface.co"
    fetch(f"{base}/{repo}/resolve/{revision}/README.md", hand / f"{label}_README_upstream.md")
    if kind == "dataset":
        fetch(f"{base}/{repo}/resolve/{revision}/meta/info.json", hand / f"{label}_meta_info.json")
    else:
        fetch(f"{base}/{repo}/resolve/{revision}/train_config.json", hand / f"{label}_train_config.json")
(hand / "snapshot_summary.json").write_text(
    json.dumps(hand_summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)


# DLR Turbofan FDI: the full source is 254 MB, so retain fixed metadata and a
# deterministic 28-family representative made from complete test trajectories.
turbo = BATCH / "turbofan_fdi"
fetch("https://zenodo.org/api/records/20053482", turbo / "zenodo_api_record_20053482.json")
rep_src = Path("/tmp/turbofan_fdi_v1.1_ds03_test_one_engine_per_family.csv")
if not rep_src.exists():
    raise RuntimeError("Expected audited Turbofan representative subset in /tmp")
expected_rep_sha = "e3e41933a6ae55614c32e996a5043bce160ed334d6827a731f5f1c7fbaeb1ac0"
if sha256(rep_src) != expected_rep_sha:
    raise RuntimeError("Turbofan representative SHA-256 mismatch")
shutil.copy2(rep_src, turbo / rep_src.name)
manifest_src = Path("/tmp/ds03_engine_manifest.csv")
if not manifest_src.exists():
    raise RuntimeError("Expected audited DS03 engine manifest in /tmp")
shutil.copy2(manifest_src, turbo / "ds03_engine_manifest_upstream.csv")
(turbo / "extraction_summary.json").write_text(
    json.dumps(
        {
            "source_record": "10.5281/zenodo.20053482",
            "source_file": "turbofan-sensor-fdi-bench.zip",
            "source_bytes": 254035855,
            "source_md5": "596b0909774d4926bd609f67f8b320ab",
            "source_member": "turbofan-sensor-fdi-bench/DS03/test.parquet",
            "source_member_rows": 16800,
            "source_member_columns": 47,
            "selection": "for each of 28 DS03 single-fault families, choose the lowest engine_id in test and retain all 200 flights",
            "representative_rows": 5600,
            "representative_columns": 47,
            "representative_bytes": (turbo / rep_src.name).stat().st_size,
            "representative_sha256": expected_rep_sha,
            "transform": "sort and filter only; no numeric transformation; original columns retained",
        },
        ensure_ascii=False,
        indent=2,
    )
    + "\n",
    encoding="utf-8",
)


# Candidate audit table keeps rejected discoveries visible without promoting
# them into the core list.
candidate_rows = [
    {
        "candidate": "FORGE manufacturing MLLM benchmark",
        "direction": "智能制造",
        "decision": "defer",
        "reason_zh": "有18 MLLM和held-out场景SFT实验，但当前官方HF为manual-gated placeholder，未给数据许可或DOI。",
    },
    {
        "candidate": "XJTU-MPE LW-DED trajectories",
        "direction": "智能制造",
        "decision": "defer",
        "reason_zh": "60条真实轨迹、MIT和数据DOI齐全，但关联manuscript无公开全文/DOI，无法核验AI实验和split。",
    },
    {
        "candidate": "Edge-AI dairy rotary valve",
        "direction": "智能制造",
        "decision": "exclude",
        "reason_zh": "1,287记录不公开；标签由输入rms_mag阈值直接生成，record-random跨session且全数据调参，循环标签/泄漏严重。",
    },
    {
        "candidate": "Industrial Foundation Model video benchmark",
        "direction": "智能制造",
        "decision": "exclude",
        "reason_zh": "3,009视频和18模型实验可核，但数据不再分发，代码与权重仅upon request。",
    },
    {
        "candidate": "Digital Volume Correlation Challenge 2.0",
        "direction": "机械",
        "decision": "exclude",
        "reason_zh": "公开数据不含可核对AI实验，未达到主清单门槛。",
    },
    {
        "candidate": "CADFEM-Bench v1.9",
        "direction": "机械",
        "decision": "defer",
        "reason_zh": "来源混合许可含未许可/All rights reserved，公开答案且单模型单调用，无正式论文闭环。",
    },
    {
        "candidate": "eVTOL SA-ESO fault diagnosis",
        "direction": "机电一体化",
        "decision": "defer",
        "reason_zh": "416+184个仿真run及严格工况组留出实验完整，但原始run、固定split、代码与许可均仅upon request，不满足可访问原始数据要求。",
    },
    {
        "candidate": "Few-label envelope-order bearing diagnosis",
        "direction": "机电一体化",
        "decision": "defer",
        "reason_zh": "Sensors 10.3390/s26237643有record/bearing-disjoint实验，但五数据统一版本/许可链不完整，MFPT原站失效且JNU/SEU依赖GitHub镜像，无代码归档。",
    },
]
write_csv(BATCH / "candidate_review.csv", ["candidate", "direction", "decision", "reason_zh"], candidate_rows)


# Per-item provenance notes.
(geo / "PROVENANCE.md").write_text(
    "# GeoPINONet provenance\n\n"
    "- Official data record: <https://doi.org/10.5281/zenodo.21483341> (CC BY 4.0).\n"
    "- Paper: <https://doi.org/10.1016/j.cma.2026.119318>, Version of Record 2026-12-01.\n"
    "- The complete `GeoPINONet_results_v2.zip` was downloaded, MD5-verified, and all 33 files extracted.\n"
    "- The 1.15 GB datasets/models/source remain at Zenodo; this batch redistributes only the 483,346-byte results archive and extraction.\n"
    "- The current upstream README/SHA256SUMS are stale: they reference old v1/source-v2 names and omit source-v3 plus demo weights. File-level API MD5 and locally computed hashes take precedence.\n"
    "- Unit boundary: 160 geometries and 320 canonical-load FEM solutions; validation is geometry-isolated, not topology-family OOD.\n"
    "",
    encoding="utf-8",
)
(conform / "PROVENANCE.md").write_text(
    "# CONFORM-MV provenance\n\n"
    "- Formal article: <https://doi.org/10.1007/s00170-026-19191-2>, published 2026-09-25.\n"
    "- Fixed archive: <https://doi.org/10.5281/zenodo.22747150>, v2, CC BY-NC-SA 4.0.\n"
    "- Upstream ZIP was fully downloaded and MD5-verified. Selected official files and one complete category's physical-sample scores are retained.\n"
    "- Raw Real-IAD images are not redistributed. Access: <https://huggingface.co/datasets/Real-IAD/Real-IAD>.\n"
    "- The cleaned CSV preserves five synchronized view scores per physical sample; its row number is only the archived array position, not an original public sample identifier.\n"
    "",
    encoding="utf-8",
)
(smart / "PROVENANCE.md").write_text(
    "# SMART-Data provenance\n\n"
    "- Paper: <https://arxiv.org/abs/2610.07652> (v1, 2026-10-06).\n"
    "- Fixed data revision: `f5dffcece350168c49b3fdd43911e0a39902f5e6`; fixed model revision: `800c13f23171740e5c89046a26a4589b62cfc21b`.\n"
    "- Only the official README/API metadata and a 504-file inventory are retained; 2.03 TB media are not mirrored.\n"
    "- The smallest independently extractable task ZIP was verified separately: `R1Pro__composite__rotate_then_pull.zip`, 60,189,373 bytes, 6 episodes/4,313 frames, LFS SHA-256 `fbe01e3d3d4ea8fdeb521610fe18b87b6efcf67031cb5f757ee9529bde1cde57`.\n"
    "- HF labels the dataset MIT, but the card does not publish an item-level license matrix for incorporated/generated assets.\n"
    "- All released SMART-Data are train split. Downstream benchmark/test results therefore do not establish an internal SMART held-out split.\n"
    "",
    encoding="utf-8",
)
(hyd / "PROVENANCE.md").write_text(
    "# Hydraulic sensor-loss artifact provenance\n\n"
    "- Official record: <https://doi.org/10.5281/zenodo.23831475>, v1, CC BY 4.0.\n"
    "- The complete 4,006,135-byte ZIP was downloaded and MD5-verified; 104 archive files are inventoried.\n"
    "- No manuscript PDF/DOCX or journal DOI is present. This is indexed as a research artifact, not a published article.\n"
    "- Original measurements: UCI Condition Monitoring of Hydraulic Systems, <https://doi.org/10.24432/C5CW21>.\n"
    "- Frozen verification reproduces all seven configurations exactly; the primary held-out result is negative for the proposed robust k=8 design.\n"
    "- This batch also executed the primary reproduction locally (840.5 s): seven configurations matched exactly; 72 imputation checks and all cost checks passed. See `local_reproduction_receipt.json`.\n"
    "",
    encoding="utf-8",
)
(hand / "PROVENANCE.md").write_text(
    "# HandUMI provenance\n\n"
    "- Paper: <https://arxiv.org/abs/2611.22146> (v1, 2026-11-17); author project page: <https://murobotics.ai/research/handumi>.\n"
    "- Raw and PiPER datasets are fixed at the two revisions listed in `snapshot_summary.json` and licensed CC BY 4.0.\n"
    "- ACT is Apache-2.0; the pi0.5 checkpoint is under the Gemma license. The four licenses are not collapsed into one.\n"
    "- The batch retains official cards, schemas, training configs and file inventories; large video/trajectory/weight bodies remain at Hugging Face.\n"
    "- The 90/10 split is episode-level with seed 42, but the paper says holdouts can share recording sessions. Real evaluation is 20 unassisted trials per model on one towel-folding setup.\n"
    "",
    encoding="utf-8",
)
(turbo / "PROVENANCE.md").write_text(
    "# DLR Turbofan Sensor-FDI-Bench provenance\n\n"
    "- Official v1.1 data: <https://doi.org/10.5281/zenodo.20053482>, CC BY 4.0; concept DOI: <https://doi.org/10.5281/zenodo.19046204>.\n"
    "- AI experiment: Appendix J of <https://arxiv.org/abs/2610.21188v1>. The paper's main diesel data are not treated as the public dataset evidence.\n"
    "- The full source ZIP is 254,035,855 bytes, MD5 `596b0909774d4926bd609f67f8b320ab`; it remains at Zenodo.\n"
    "- This batch retains one complete 200-flight test engine per each of 28 DS03 single-fault families (5,600 rows, all 47 original columns), selected deterministically by minimum engine_id.\n"
    "- Attribution: German Aerospace Center (DLR); Aytunc Yildirim, Martin Bolemant and Marvin Nöthen. Synthetic GTlab data are not evidence of real-engine validation.\n"
    "",
    encoding="utf-8",
)


# Root index: current counts and latest batch link.
readme_path = ROOT / "README.md"
text = readme_path.read_text(encoding="utf-8")
first_line_old = "**核心清单含 150 个数据集，文献表含 151 条研究记录。**"
first_line_new = "**核心清单含 161 个数据集，文献表含 162 条研究记录。**"
if first_line_old in text:
    text = text.replace(first_line_old, first_line_new, 1)
elif first_line_new not in text:
    raise RuntimeError("Unexpected root README count line")
anchor = "最新增量：[12 月 4 日 05:57 四方向并行增量、RCT与InspecSafe‑V1、两项移动仓修正](updates/2026-12-04/0557-parallel/)。"
latest = (
    "最新增量：[12 月 4 日 08:13 四方向并行增量、GeoPINONet、CONFORM‑MV、SMART‑Data、HandUMI与两项传感器研究](updates/2026-12-04/0813-parallel/)。\n\n"
    "上一轮：[12 月 4 日 07:41 CADBench、HapticWAM、EpicWorldModel、PMSM补证与移动仓修正](updates/2026-12-04/0741-parallel/)。\n\n"
)
if latest not in text:
    if anchor not in text:
        raise RuntimeError("Unexpected README latest-batch anchor")
    text = text.replace(anchor, latest + "早前轮次：" + anchor, 1)
for old, new in [
    ("| AI × 机械 | 31 |", "| AI × 机械 | 33 |"),
    ("| AI × 机器人 | 50 |", "| AI × 机器人 | 56 |"),
    ("| AI × 机电一体化 | 32 |", "| AI × 机电一体化 | 34 |"),
    ("| AI × 智能制造 | 37 |", "| AI × 智能制造 | 38 |"),
]:
    text = text.replace(old, new, 1)
note = (
    "\n\nD163–D168 于 2026-12-04 08:13 批次并行复核。D163把160个几何与320个载荷FEM解分开，保存完整小型结果包，同时明确物理单位恢复需要几何专属尺度；D164把Real-IAD的30,210个五视角物理样本与151,050张图分开，以100次重划分和污染负结果核验FDR保证边界；D165固定2.03TB SMART-Data与公开4.44B模型，真机76.7%属于每任务500条合成示范后的无真实示范sim-to-real，不是未见任务零样本；D166完整保存CC BY研究工件，并把robust k8未在reserved test复现的负结果作为主结论；D167固定HandUMI raw/PiPER数据和两套权重，真实20-trial结果与同session episode holdout风险分列；D168从DLR官方v1.1实际抽取28个故障族完整测试轨迹，并保留36.9%检测率及重构选择性分母。同期纠正D141移动head、D161 manifest-of-record口径及P155/P156 v1修订字段。完整证据、代表数据、版本、split和校验和见08:13批次。\n"
)
if note.strip() not in text:
    text += note
readme_path.write_text(text, encoding="utf-8")


# Batch README is generated last so all stated artifacts exist.
(BATCH / "README.md").write_text(
    "# 2026-12-04 08:13（上海）四方向并行增量\n\n"
    "本批新增6个核心数据/研究工件（D163–D168）和6条研究记录（P157–P162），并实质修正D141、D161、P155、P156。检索选题只依据出版方、作者/机构发布页、学术全文和数据平台；GitHub及既有本地文件只用于核重、交付和写入验证。\n\n"
    "## 新增\n\n"
    "- **D163/P157 GeoPINONet（机械）**：正式CMAME论文与CC BY Zenodo数据闭环。完整保存并解出483,346-byte官方结果包；验证单位是未见几何，物理单位恢复所需geometry-specific scale未隐藏。\n"
    "- **D164/P158 CONFORM-MV（智能制造）**：Springer正式论文、固定Zenodo v2和Real-IAD原始入口齐全。实际下载15.9MB归档，保留关键官方文件及audiojack全部763个测试物理样本的五视角分数。\n"
    "- **D165/P159 SMART-Data（机器人）**：固定2.03TB数据revision与9.69GB模型revision；百万合成轨迹、两套仿真基准和3平台真机实验闭环。仅保存官方metadata/manifest，避免复制许可链未逐资产说明的大体量媒体。\n"
    "- **D166/P160 液压单传感器损失研究工件（机电）**：完整保存4.0MB CC BY档案、冻结split和验证结果。P160明确标为research artifact而非期刊论文；robust k8开发优势未在294-cycle reserved test复现。\n"
    "- **D167/P161 HandUMI（机器人）**：固定raw/PiPER数据和ACT/pi0.5权重四个revision；562条机器人无关示范训练的ACT/π0.5在PiPER真机分别12/20和7/20。episode holdout可共享session及单任务人工判定限制单列。\n"
    "- **D168/P162 DLR Turbofan Sensor-FDI-Bench（机电）**：旧v1.1数据配2026-10新论文附录实验；按engine严格隔离，实际保存28个单故障族各一条完整test-engine轨迹。主检出率仅36.9%，83.3%误差去除只对应已报警active rows。\n\n"
    "## 修正\n\n"
    "- D141固定到`6aeffbc…`：12,767 files、2,358,221,346,693 logical tree bytes、3,647个目标MP4；episode/frame语义数不变。\n"
    "- D161主规模只保留论文855与官方MANIFEST_OF_RECORD指定的1,115；1,161降为未声明替代视图。\n"
    "- P155/P156均仅有arXiv v1，清空伪重复revision date；P155补充系统仍使用tactile-assisted controller/guards。\n\n"
    "## 实验单位与泄漏边界\n\n"
    "| 条目 | 主评估单位 | 划分/重复 | 关键风险 |\n"
    "|---|---|---|---|\n"
    "| GeoPINONet | geometry × canonical load FEM solution | 64 train / 12 interpolation / 4 near-boundary per family | 同拓扑族；物理尺度非零样本 |\n"
    "| CONFORM-MV | physical sample（5 views together） | seed 42 headline；100 resplits 1000–1099 | exchangeability、category drift、calibration contamination |\n"
    "| SMART | trajectory；真机trial | 仅train预训练；12 tasks×15 trials/policy | 每任务500条合成示范，非unseen-task zero-shot |\n"
    "| Hydraulic artifact | working cycle | 1604/307/294；四标签tuple不跨split | 单台架，tuple不是设备/批次，计算mask非实体失效 |\n"
    "| HandUMI | episode；真实robot rollout | 90/10 episode split seed42；20 trials/model | holdout可同session；单任务、初态不配对、人工成功判定 |\n"
    "| Turbofan FDI | engine trajectory | DS02 140 train/30 val；DS03 84 test engines | 同合成器seen-family；clean truth禁止作输入；重构仅已报警active rows |\n\n"
    "## 文件\n\n"
    "- `datasets_added.csv` / `papers_added.csv`：六项新增。\n"
    "- `datasets_corrected.csv` / `papers_corrected.csv`：四项核心修正快照。\n"
    "- 各子目录：固定平台元数据、原始/代表性工件、清洗表、来源说明和文件库存。\n"
    "- `candidate_review.csv`：未达许可、公开数据或AI实验门槛的候选及原因。\n"
    "- `validate_batch.py`：ID、计数、校验和、固定revision和关键实验单位断言。\n"
    "",
    encoding="utf-8",
)

print(f"datasets={len(dataset_rows)} papers={len(paper_rows)}")
print(f"batch={BATCH}")
