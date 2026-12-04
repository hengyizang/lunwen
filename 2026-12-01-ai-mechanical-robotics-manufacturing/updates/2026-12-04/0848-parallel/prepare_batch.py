#!/usr/bin/env python3
"""Append the audited 08:48 Shanghai batch to the two core indexes."""

from __future__ import annotations

import csv
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DATASETS = ROOT / "datasets.csv"
PAPERS = ROOT / "papers" / "papers.csv"


dataset_rows = [
    {
        "dataset_id": "D169", "domain_zh": "智能制造", "dataset_title": "AMVOS: Cross-Domain Additive Manufacturing Video Object Segmentation Dataset", "official_url": "https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/5GSQTS", "doi": "10.7910/DVN/5GSQTS", "version_or_revision": "Harvard Dataverse v1.0", "first_release_date": "2026-05-15", "version_release_date": "2026-05-15", "repository_snapshot_date": "2026-12-04", "data_origin_zh": "五个视频源、四种增材制造工艺的一次物理build视频，逐帧实例掩码", "count": "900 / 90", "unit_zh": "JPG frames / mutually exclusive 10-frame segments；610 train+290 test frames；官方ZIP 31684071 bytes", "dataset_license": "CC0 1.0", "paper_id": "P163", "relationship_zh": "2026-05数据v1配2026-09数据论文与2026-10 SAM2-LoRA正式AI论文；三个日期分列", "access_zh": "完整31.68MB公开；本批核验MD5并确定性保存每工艺每split首个完整片段，共200个原始JPG/PNG、3142926 bytes", "included_directory": "updates/2026-12-04/0848-parallel/amvos/", "scope_note_zh": "61/29个train/test片段虽不重合，但每种工艺仅一个build，随机片段可共享相邻时段、背景、设备与视角；不是跨build或跨工厂泛化。", "ai_model_zh": "SAM 2 baseline、full fine-tuning与LoRA parameter-efficient fine-tuning", "tested_protocol_or_result_zh": "五个工艺源分别适配；LoRA相对基础模型最高提升45.8个J&F百分点，整体匹配或超过full FT，合并adapter后推理开销不变且checkpoint缩小130×；每工艺最多400标注帧。", "evidence_type_zh": "Springer Version of Record+Data in Brief数据论文+Harvard Dataverse v1 API/CC0原件实际下载、逐帧抽取与校验", "ai_evidence_url": "https://doi.org/10.1007/s10845-026-02973-6"
    },
    {
        "dataset_id": "D170", "domain_zh": "机器人", "dataset_title": "Robot40 Self-Collision Checking Dataset with Positional Encoding", "official_url": "https://data.mendeley.com/datasets/5xkxwbc6wr/2", "doi": "10.17632/5xkxwbc6wr.2", "version_or_revision": "v2；v1/v2 29个file ID、size与SHA-256逐项相同", "first_release_date": "2026-03-02", "version_release_date": "2026-09-15", "repository_snapshot_date": "2026-12-04", "data_origin_zh": "Robot40平台上的UR5六关节配置，经FCL精细CAD模型生成self-collision标签；另含synthetic-2D", "count": "6", "unit_zh": "Robot40 size variants：100k/200k/500k/1M/2M/5M configurations；v2共29 files/973877884 bytes", "dataset_license": "CC BY 4.0", "paper_id": "P164", "relationship_zh": "2025正式论文配2026-03数据首发与09-15 v2元数据版本；v2没有数据内容变化", "access_zh": "完整公开；本批实际保存100k官方70k/10k/20k train/val/test CSV共5445298 bytes并核验三集合零重复", "included_directory": "updates/2026-12-04/0848-parallel/robot40/", "scope_note_zh": "同一UR5/FCL生成器的随机行划分，不验证新机器人几何或sim-to-real。100k实包标签0/1=51650/48350，并非论文所称严格1:1；只主报accuracy，安全关键FN/FPR不足。不同规模是否嵌套未说明。", "ai_model_zh": "MLP、NeRF/NeRFMLP/BN、LDA/GNB/RF/KNN/SVM/Gradient Boosting与FCL对照", "tested_protocol_or_result_zh": "70/10/20随机行split，Adam+BCE 200 epochs、10重复；MLP12 0.9706 vs raw 0.9630，NeRFMLP+BN 0.9671 vs 0.9456，GB 0.9766；MLP9单状态比精细FCL快6.6×。", "evidence_type_zh": "出版方开放全文+Mendeley v1/v2官方public API逐文件比对+CC BY 100k完整split实际下载与交叉重复审计", "ai_evidence_url": "https://doi.org/10.2478/fcds-2025-0015"
    },
    {
        "dataset_id": "D171", "domain_zh": "机械", "dataset_title": "Noise-Aware Corrosion-Induced Concrete Crack-Path Neural Surrogate Artifact", "official_url": "https://zenodo.org/records/24355914", "doi": "10.5281/zenodo.24355914", "version_or_revision": "v3 fields；复现代码/标签/预测为v2 record 24345516；v1弃用", "first_release_date": "2026-10-25", "version_release_date": "2026-11-18", "repository_snapshot_date": "2026-12-04", "data_origin_zh": "AT2数值模拟的钢筋腐蚀诱发混凝土保护层裂纹路径，含DOE、半网格位移replicate、整网格控制与敏感性场", "count": "373 / 7918", "unit_zh": "valid geometry cases / non-missing crack-height labels；A=198×25=4950，B=175 cases/2968 points；mm", "dataset_license": "Zenodo CC BY 4.0；v2 README代码MIT", "paper_id": "P165", "relationship_zh": "v1 10-25存在replicate配对错误；v2 11-18修复并含完整实验工件；v3只补场文件，完整复现须联合v2+v3", "access_zh": "v2 3,054,053-byte RAR与v3 485,934,358-byte fields公开；本批完整保存并解出v2全部文件，v3保留官方入口/API", "included_directory": "updates/2026-12-04/0848-parallel/noise_aware_crack/", "scope_note_zh": "25个裂纹位置按几何case成组避免点级泄漏，但相邻DOE几何可跨fold，主要是参数空间插值而非几何族外推；全为AT2模拟，无真实腐蚀试验外测，B低高度点APE最高369%。", "ai_model_zh": "scikit-learn MLPRegressor；10-seed ensemble；5×5 nested GroupKFold在六种架构中选模", "tested_protocol_or_result_zh": "A ensemble MAE/RMSE/R²=0.65mm/1.08mm/0.988，nested MAE 0.65mm、noise-floor ratio 0.78[0.62,0.96]；B为0.95mm/1.37mm/0.987，nested MAE 1.00mm、ratio 1.05[0.85,1.31]。", "evidence_type_zh": "Zenodo三版本API/DOI+v2 CC BY官方RAR完整下载、MD5核验、代码/日志/预测逐项提取；research artifact非期刊论文", "ai_evidence_url": "https://doi.org/10.5281/zenodo.24345516"
    },
    {
        "dataset_id": "D172", "domain_zh": "机械", "dataset_title": "PerSiVal Upper-Limb Continuum-Mechanical Surrogate Data and Models", "official_url": "https://doi.org/10.18419/DARUS-3795", "doi": "10.18419/DARUS-3795", "version_or_revision": "DaRUS V1", "first_release_date": "2026-05-26", "version_release_date": "2026-05-26", "repository_snapshot_date": "2026-12-04", "data_origin_zh": "单一人体上肢连续体力学模型；1053个LS-DYNA FE状态经五维sparse-grid生成神经网络训练表面坐标", "count": "1743 / 1053", "unit_zh": "NN surrogate samples / LS-DYNA support states；训练数组1743×8432 float64，13个发布文件、约415.6MB", "dataset_license": "MIT", "paper_id": "P166", "relationship_zh": "2026-02正式论文配2026-05 DaRUS V1数据/模型/脚本", "access_zh": "完整公开；本批实际核验117575936-byte主训练数组，并保存均匀64行、完整8432列的4317312-byte原始数值子集", "included_directory": "updates/2026-12-04/0848-parallel/persival/", "scope_note_zh": "公开cross_validation.py让同一模型连续跨五fold训练而未重置，不能作为无偏CV；真正较独立证据只有随机SG测试和25个新FE状态。单一人体几何/肌肉，无患者或真实实验外测。", "ai_model_zh": "三个坐标维度分开的五隐层全连接网络（mid-width 700），最后合并；sparse-grid surrogate对照", "tested_protocol_or_result_zh": "随机关节角测试MAE 0.97mm、MRE 0.57%；25个新FE激活上SG/NN MAE 2.86/2.84mm；合并模型GPU 3.48ms，TFLite CPU 9.88ms。", "evidence_type_zh": "Springer Version of Record+University of Stuttgart DaRUS DOI/MIT原始NPY实际下载、shape/dtype/hash核验与确定性代表子集", "ai_evidence_url": "https://doi.org/10.1007/s11517-026-03519-x"
    },
    {
        "dataset_id": "D173", "domain_zh": "机器人", "dataset_title": "OpenNeoData Tactile-Enabled Real-World Manipulation Corpus", "official_url": "https://huggingface.co/datasets/NeoteAIEmbodied/OpenNeoData", "doi": "", "version_or_revision": "cd440d2b9bba9fed7bf30c4040c22ee14ca52aa0", "first_release_date": "2026-07-15", "version_release_date": "2026-11-23", "repository_snapshot_date": "2026-12-04", "data_origin_zh": "多机器人与N0-TacUMI真实接触操作，同步RGB、触觉和动作；OpenNeoData为更大NeoData的公开子集", "count": "200000+", "unit_zh": "trajectories；5000+ hours、257 tasks、26096 files、9405839942069 HF usedStorage bytes；卡称6 embodiment families但树有7顶层目录", "dataset_license": "CC BY-NC-SA 4.0；代码MIT；NeoForce权重HF未声明license", "paper_id": "P167", "relationship_zh": "数据07-15创建/11-23更新；项目报告07-25、arXiv v1 08-30/v2 09-20分别记录", "access_zh": "manual gated；未登录数据体HTTP401，本批未代用户接受门控，只保存固定README、API和26096文件元数据清单；原始主体需官方页申请", "included_directory": "updates/2026-12-04/0848-parallel/openneodata/", "scope_note_zh": "NeoForce 20k/2.5k精确split索引及task/session/operator隔离未公开；NeoReal/NeoSim策略还依赖未完整公开的400k+ NeoData预训练和每任务300条post-train，不能称仅凭OpenNeoData完全复现。", "ai_model_zh": "NeoForce ViT-B（DINOv2初始化）+force reconstruction与EMA-teacher latent prediction；另有π0.5 tactile policy", "tested_protocol_or_result_zh": "20,000 demonstrations/30 tasks训练、2,500 held-out episodes，8×A100/100k steps；加入latent objective使MAE/RMSE 0.070/0.095→0.066/0.089，mIoU 0.968→0.966。NeoReal 20 trials/task只作更大系统附加证据。", "evidence_type_zh": "作者机构项目页+arXiv v2+作者HF data/model固定revisions/API；门控主体不重分发，权重许可缺口明示", "ai_evidence_url": "https://arxiv.org/abs/2608.29601v2"
    },
    {
        "dataset_id": "D174", "domain_zh": "机器人", "dataset_title": "RAM Reachability Across Morphologies Dataset", "official_url": "https://huggingface.co/datasets/TimWalter/RAM", "doi": "", "version_or_revision": "da9d297dd95706400cc779f04c036b47477b62ed", "first_release_date": "2026-07-06", "version_release_date": "2026-07-07", "repository_snapshot_date": "2026-12-04", "data_origin_zh": "5–7 DoF串联机器人形态的forward-kinematics合成末端位姿、形态参数、可达性与自碰撞标签", "count": "30000000000", "unit_zh": "train samples / 30000 train morphologies；val/test各30M samples/300 unseen morphologies；445 files/220358653607 logical bytes", "dataset_license": "MIT", "paper_id": "P168", "relationship_zh": "2026-06论文v1、07固定数据、10-12 CoRL v2修订分别记录", "access_zh": "220.36GB公开不设gate；本批保存固定HF API、445文件清单与README，不镜像大体量shards", "included_directory": "updates/2026-12-04/0848-parallel/ram/", "scope_note_zh": "形态分区严格，但数据和标签全由同一合成流程生成；标签器预期balanced accuracy仅约87%。random test FPR 25%，boundary test FPR 49%，不可把84% headline解释为安全可靠。", "ai_model_zh": "morphology-conditioned implicit neural reachability representation RAM；GGIK生成式逆运动学基线", "tested_protocol_or_result_zh": "10 seeds，未见形态random-test balanced accuracy 84% vs GGIK 69%，boundary 72% vs62%；推理约147ns vs22ms，训练21h vs756h；论文摘要F1 86%。", "evidence_type_zh": "CoRL/arXiv v2+TUM作者项目页+HF MIT固定revision/API与train/val/test morphology shards核验", "ai_evidence_url": "https://arxiv.org/abs/2606.09108v2"
    },
    {
        "dataset_id": "D175", "domain_zh": "机器人", "dataset_title": "Teleoperated Hello Robot Stretch 3 Operator Authentication Dataset and Evaluation Playbooks", "official_url": "https://zenodo.org/records/20789999", "doi": "10.5281/zenodo.20789999", "version_or_revision": "dataset v1.0.0 + evaluation artifact v1.0.0 DOI 10.5281/zenodo.22718981", "first_release_date": "2026-10-08", "version_release_date": "2026-10-08", "repository_snapshot_date": "2026-12-04", "data_origin_zh": "一台Hello Robot Stretch 3由8名操作员连续5天执行8项任务的50Hz机器人与gamepad遥操作遥测", "count": "320 / 2898881", "unit_zh": "recordings / frames；16.4 h、84 raw columns/frame、46 robot+20 gamepad signals；raw SQL 2374853082 bytes", "dataset_license": "CC BY 4.0", "paper_id": "P169", "relationship_zh": "同日发布原始数据DOI和独立评估playbook DOI；没有公开论文/稿件，严格标为research artifact", "access_zh": "数据ZIP 260550256 bytes、评估ZIP 276035924 bytes均公开；本批核验MD5并保存全部关键官方配置/结果及一条4389×84完整recording代表CSV", "included_directory": "updates/2026-12-04/0848-parallel/operatorauth/", "scope_note_zh": "固定D1-D2训练、D3阈值、D4-D5报告，50%重叠窗但CI按recording聚类。仅一台机器人、8人、同任务；impostor来自已登记8人，无外部cohort。holdout best-of-N LOF为乐观探索，不是冻结主结果。", "ai_model_zh": "15种RF/SVM/LOF/Gaussian-template等单模态与融合身份分类/连续认证算法", "tested_protocol_or_result_zh": "RF both top1 0.4016（chance .125），recording-clustered 95%CI [.3205,.4834]、permutation p=.0005；预选Gaussian-template actuator holdout macro EER .4455、FAR .3521/FRR .5890；best-of-N LOF .4063并标注+3.9pp乐观偏差。", "evidence_type_zh": "Zenodo双DOI/CC BY完整数据与playbook元数据+官方锁定requirements/config/results+SQL确定性整recording代表提取与hash", "ai_evidence_url": "https://doi.org/10.5281/zenodo.22718981"
    },
]


paper_rows = [
    {"paper_id":"P163","domain_zh":"智能制造","title":"Domain-specific adaptation: low-rank adaptation fine-tuning of SAM 2 for manufacturing processes","authors_bibtex":"Wetzel, Calvin and Haley, James and Paquit, Vincent and Orlyanchik, Vladimir and Santos-Villalobos, Hector","venue":"Journal of Intelligent Manufacturing","publication_type":"journal article","primary_date":"2026-10-01","date_type_zh":"Springer Version of Record","revision_date":"","identifier":"10.1007/s10845-026-02973-6","dataset_ids":"D169","canonical_url":"https://doi.org/10.1007/s10845-026-02973-6","publisher_or_fulltext_url":"https://link.springer.com/article/10.1007/s10845-026-02973-6","pdf_url":"","method_zh":"在AMVOS五个制造视频源上比较SAM2基础模型、全量微调和LoRA微调，以小样本逐帧mask适配跨工艺视频对象分割。","limitation_zh":"同一工艺train/test来自同一物理build与源视频，片段互斥不等于跨build；近邻时间、背景和设备条件共享，45.8点提升不可外推为新工厂泛化。"},
    {"paper_id":"P164","domain_zh":"机器人","title":"Improving Machine Learning-Based Robot Self-Collision Checking with Input Positional Encoding","authors_bibtex":"Kulecki, Bartłomiej and Belter, Dominik","venue":"Foundations of Computing and Decision Sciences 50(3):383–402","publication_type":"journal article","primary_date":"2025-08-21","date_type_zh":"online publication；print 2025-09-01","revision_date":"","identifier":"10.2478/fcds-2025-0015","dataset_ids":"D170","canonical_url":"https://doi.org/10.2478/fcds-2025-0015","publisher_or_fulltext_url":"https://reference-global.com/article/10.2478/fcds-2025-0015","pdf_url":"https://reference-global.com/download/article/10.2478/fcds-2025-0015.pdf","method_zh":"把关节角作多频正弦/余弦位置编码，比较MLP、NeRF系与六种经典分类器对UR5 FCL self-collision标签的近似速度和accuracy。","limitation_zh":"随机行split只覆盖同一CAD/FCL生成器；未报告跨机器人/真机，且FN比FP安全代价更高却只主报accuracy。论文说1:1平衡，但公开100k实包为51650/48350。"},
    {"paper_id":"P165","domain_zh":"机械","title":"A noise-aware criterion for neural network surrogates of corrosion-induced crack paths in the concrete cover","authors_bibtex":"Ho, Xuan Ba and Nguyen, Tien The","venue":"Zenodo","publication_type":"research artifact","primary_date":"2026-10-25","date_type_zh":"Zenodo v1首次公开；非已发表论文","revision_date":"2026-11-18","identifier":"10.5281/zenodo.24345516；current fields 10.5281/zenodo.24355914","dataset_ids":"D171","canonical_url":"https://doi.org/10.5281/zenodo.24345516","publisher_or_fulltext_url":"https://zenodo.org/records/24345516","pdf_url":"","method_zh":"以case-grouped nested CV和10-seed MLP ensemble预测25个x位置的腐蚀裂纹路径，并用半网格位移replicate估计数值噪声地板。","limitation_zh":"当前无可核对手稿或期刊论文；v2代码/标签与v3场文件必须联合使用。结果是AT2模拟DOE插值，无真实腐蚀试验或几何族外推；v1配对错误已弃用。"},
    {"paper_id":"P166","domain_zh":"机械","title":"PerSiVal: deep neural networks for pervasive simulation of an activation-driven continuum-mechanical upper limb model","authors_bibtex":"Rosin, David and Kässinger, Johannes and Yu, Xingyao and Sedlmair, Michael and Avci, Okan and Bleiler, Christian and Röhrle, Oliver","venue":"Medical & Biological Engineering & Computing","publication_type":"journal article","primary_date":"2026-02-03","date_type_zh":"Springer Version of Record","revision_date":"","identifier":"10.1007/s11517-026-03519-x","dataset_ids":"D172","canonical_url":"https://doi.org/10.1007/s11517-026-03519-x","publisher_or_fulltext_url":"https://link.springer.com/article/10.1007/s11517-026-03519-x","pdf_url":"","method_zh":"用LS-DYNA连续体上肢模型和五维sparse grid生成训练样本，分别学习表面坐标三个维度并合并为实时代理。","limitation_zh":"公开cross_validation.py让同一模型跨fold连续训练，所谓五折不能当无偏CV；只剩随机SG测试和25个FE组合较独立。单一人体模型，无真实测量外测。"},
    {"paper_id":"P167","domain_zh":"机器人","title":"N0-Foundation: Towards the Age of Tactile Intelligence","authors_bibtex":"NeoteAI Team and Fudan TEAI Team","venue":"arXiv","publication_type":"technical report / preprint","primary_date":"2026-08-30","date_type_zh":"arXiv v1首次提交；项目报告日期2026-07-25另列","revision_date":"2026-09-20","identifier":"arXiv:2608.29601v2","dataset_ids":"D173","canonical_url":"https://arxiv.org/abs/2608.29601v2","publisher_or_fulltext_url":"https://research.neoteai.com/n0-foundation/","pdf_url":"https://arxiv.org/pdf/2608.29601v2","method_zh":"把多硬件触觉图像映射为稠密三轴力场，以NeoForce视觉触觉Transformer做力重建、接触定位和latent prediction，并在更大NeoData体系上评估策略。","limitation_zh":"OpenNeoData只占完整NeoData子集；NeoForce exact split和隔离单位未发布，NeoReal/NeoSim policy还依赖未完整开放的400k+预训练与任务后训练。manual gate及模型权重许可缺口限制完整复现。"},
    {"paper_id":"P168","domain_zh":"机器人","title":"RAM: Reachability Across Morphologies","authors_bibtex":"Walter, Tim and Chen, Xinyu and Külz, Jonathan and Althoff, Matthias","venue":"CoRL 2026 / arXiv","publication_type":"conference paper / preprint","primary_date":"2026-06-08","date_type_zh":"arXiv v1首次提交","revision_date":"2026-10-12","identifier":"10.48550/arXiv.2606.09108","dataset_ids":"D174","canonical_url":"https://arxiv.org/abs/2606.09108v2","publisher_or_fulltext_url":"https://timwalter.github.io/ram/","pdf_url":"https://arxiv.org/pdf/2606.09108v2","method_zh":"训练形态条件隐式可达性网络，在未见5–7DoF串联机器人上同时近似可达域与自碰撞，并用于形态和轨迹优化。","limitation_zh":"严格形态留出仍是同一合成标签流程；标签本身约87%BAcc。random/boundary FPR为25%/49%，84%BAcc不能解释为安全碰撞判定器。"},
    {"paper_id":"P169","domain_zh":"机器人","title":"Robot-Side Teleoperation Telemetry for Continuous Operator Authentication: Evaluation Playbooks","authors_bibtex":"Anonymous","venue":"Zenodo","publication_type":"research artifact","primary_date":"2026-10-08","date_type_zh":"Zenodo v1.0.0首次公开；非论文","revision_date":"","identifier":"10.5281/zenodo.22718981","dataset_ids":"D175","canonical_url":"https://doi.org/10.5281/zenodo.22718981","publisher_or_fulltext_url":"https://zenodo.org/records/22718981","pdf_url":"","method_zh":"在冻结的日级split上比较15种机器人/gamepad遥测身份分类与连续认证算法，并用recording-clustered bootstrap、permutation test和阈值校准评估。","limitation_zh":"仅一台机器人、8名已登记操作员和同一任务套件；相邻窗重叠且无外部impostor cohort。作者匿名、无公开稿件，只能作为可复现实验工件。"},
]


def read_rows(path: Path):
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        return reader.fieldnames, list(reader)


def write_rows(path: Path, fieldnames, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


dataset_fields, existing_datasets = read_rows(DATASETS)
paper_fields, existing_papers = read_rows(PAPERS)
assert list(dataset_rows[0]) == dataset_fields
assert list(paper_rows[0]) == paper_fields
dataset_ids = {row["dataset_id"] for row in existing_datasets}
paper_ids = {row["paper_id"] for row in existing_papers}
for row in dataset_rows:
    if row["dataset_id"] not in dataset_ids:
        existing_datasets.append(row)
for row in paper_rows:
    if row["paper_id"] not in paper_ids:
        existing_papers.append(row)
write_rows(DATASETS, dataset_fields, existing_datasets)
write_rows(PAPERS, paper_fields, existing_papers)
write_rows(HERE / "datasets_added.csv", dataset_fields, dataset_rows)
write_rows(HERE / "papers_added.csv", paper_fields, paper_rows)

review_fields = ["candidate", "domain", "decision", "reason"]
review_rows = [
    {"candidate":"AMVOS + SAM2-LoRA","domain":"智能制造","decision":"include D169/P163","reason":"正式论文+CC0 v1原始数据+实际分割实验；同build风险明示"},
    {"candidate":"Robot40 v2","domain":"机器人","decision":"include D170/P164","reason":"开放全文+CC BY v2完整数据；v2无内容变化与随机行边界明示"},
    {"candidate":"Noise-aware crack surrogate","domain":"机械","decision":"include D171/P165","reason":"完整nested GroupKFold实验工件；明确research artifact且v2+v3联合"},
    {"candidate":"PerSiVal","domain":"机械","decision":"include D172/P166","reason":"正式论文+MIT DaRUS；顺序训练式伪CV作为主限制"},
    {"candidate":"OpenNeoData/N0-Foundation","domain":"机器人","decision":"include D173/P167","reason":"重要固定大规模数据与实际NeoForce实验；gate、split和权重许可缺口明示"},
    {"candidate":"RAM","domain":"机器人","decision":"include D174/P168","reason":"30B样本、形态隔离和10-seed实验；高FPR/合成标签边界明示"},
    {"candidate":"Stretch 3 operator authentication","domain":"机器人","decision":"include D175/P169","reason":"双Zenodo可复现实验工件与真实机器人数据；无论文身份明示"},
    {"candidate":"ALETHEIA","domain":"机电一体化","decision":"defer","reason":"数据固定版本、字节规模和明确许可缺失；具体入口仅GitHub"},
    {"candidate":"MetroAT","domain":"机电一体化","decision":"exclude","reason":"配套论文无实际AI基准且数据页无具体许可"},
    {"candidate":"Prompt-Free Metal Crack","domain":"智能制造","decision":"exclude","reason":"真正序列视频私有、代码不公开、公开SteelCrack无正式许可"},
    {"candidate":"Open-Industry/Open3D-AD","domain":"智能制造","decision":"defer","reason":"15/20类与2400/3200点云冲突，归档门控且许可表述不一致"},
    {"candidate":"Motor fusion fragility","domain":"机电一体化","decision":"defer","reason":"只有8页Zenodo PDF，无代码/结果工件且仅6个实体、identity-class强共线"},
]
write_rows(HERE / "candidate_review.csv", review_fields, review_rows)

readme = ROOT / "README.md"
text = readme.read_text(encoding="utf-8")
text = re.sub(r"\*\*核心清单含 \d+ 个数据集，文献表含 \d+ 条研究记录。\*\*", "**核心清单含 168 个数据集，文献表含 169 条研究记录。**", text, count=1)
text = re.sub(r"最新增量：.*?\n\n上一轮：", "最新增量：[12 月 4 日 08:48 七项并行增量、AMVOS、Robot40、RAM与机械代理审计](updates/2026-12-04/0848-parallel/)。\n\n上一轮：[12 月 4 日 08:13 四方向并行增量、GeoPINONet、CONFORM‑MV、SMART‑Data、HandUMI与两项传感器研究](updates/2026-12-04/0813-parallel/)。\n\n更早轮次：", text, count=1, flags=re.S)
text = text.replace("| AI × 机械 | 33 |", "| AI × 机械 | 35 |", 1)
text = text.replace("| AI × 机器人 | 56 |", "| AI × 机器人 | 60 |", 1)
text = text.replace("| AI × 智能制造 | 38 |", "| AI × 智能制造 | 39 |", 1)
readme.write_text(text, encoding="utf-8")

print(f"prepared {len(dataset_rows)} datasets and {len(paper_rows)} research records")
