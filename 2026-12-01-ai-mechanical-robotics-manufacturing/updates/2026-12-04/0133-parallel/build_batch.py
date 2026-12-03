#!/usr/bin/env python3
"""Merge the verified 01:33 Shanghai batch without touching unrelated files."""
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
        return rows, reader.fieldnames


def write_csv(path, fieldnames, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)


datasets, dfields = read_csv(DATASETS)
papers, pfields = read_csv(PAPERS)
if len(datasets) == 134 and len(papers) == 133 and {"D139", "D140", "D141"} <= {r["dataset_id"] for r in datasets}:
    print("batch already merged; no changes made")
    raise SystemExit(0)
assert len(datasets) == 131 and len(papers) == 127
assert not ({"D139", "D140", "D141"} & {r["dataset_id"] for r in datasets})
assert not ({f"P{i}" for i in range(128, 134)} & {r["paper_id"] for r in papers})

d02 = next(r for r in datasets if r["dataset_id"] == "D02")
d02.update({
    "version_or_revision": "7e44523d7a2c6f1d8cba2aa7fdd0a67218594b3f",
    "first_release_date": "2026-11-28",
    "version_release_date": "2026-12-02",
    "repository_snapshot_date": "2026-12-04",
    "data_origin_zh": "RoboTwin与RoboDojo仿真失败/成功轨迹",
    "count": "124354",
    "unit_zh": "原始轨迹；118354/3000/3000 full split；29500 structured轨迹",
    "dataset_license": "未授予统一新许可；RoboTwin/RoboDojo沿用各自上游条款",
    "relationship_zh": "2026-12-02冻结视图替代12-01上传进度revision；论文与数据同源",
    "access_zh": "官方1352个归档/5577085629350原始bytes可访问；HF仓库usedStorage 2811512632364 bytes；不再分发",
    "included_directory": "updates/2026-12-04/0133-parallel/robofailatlas_correction/",
    "scope_note_zh": "RoboTwin 81972条/50任务，RoboDojo 42382条/35任务。验证和测试各3000条仅从RoboTwin同任务池预留；全部RoboDojo进入训练，不能宣称任务或平台留出。四个浏览配置合计1083568评分行、31006531 parquet bytes，不等于原始轨迹数或原始体积。",
    "ai_model_zh": "Qwen3-VL-4B结构化奖励模型、PPO；失败引导数据选择与PiPER纠正示教",
    "tested_protocol_or_result_zh": "奖励MAE 0.0956、terminal AUC 0.9949；失败action/type/outcome micro-F1 0.9376/0.9369/0.9682，recovery 0.7605。5个RoboTwin任务×100固定场景时结构化奖励PPO成功50.6%；真实PiPER两任务×50次/策略，纠正示教相对成功示教+7.0pp。",
    "evidence_type_zh": "arXiv全文+HF固定提交/冻结split/README与datasets-server规模交叉审计",
})

new_datasets = [
{
"dataset_id":"D139","domain_zh":"机器人","dataset_title":"SimSure-100K","official_url":"https://huggingface.co/collections/3dailab/simsure","doi":"10.48550/arXiv.2612.04156","version_or_revision":"公开仓a7e484df4163182fa480ad1bc8e35a19c6c99d41；terms仓c0c926bfd2ea6f3e1d1800296b83be144e55cc30；数据卡v1","first_release_date":"2026-12-03","version_release_date":"2026-12-03","repository_snapshot_date":"2026-12-04","data_origin_zh":"8个上游三维资产库经仿真行为测试与定向修复形成的交互式资产","count":"106687","unit_zh":"发布对象；24562 articulated；公开仓85879对象/221162555325 bytes，terms仓20808对象/48209420521 bytes","dataset_license":"逐对象许可：公开仓CC-BY-4.0 60238、CC-BY-NC-SA-4.0 13387、CC-BY-NC-4.0 12083、CC0 171；terms仓另受ShapeNet/3D-FUTURE条款","paper_id":"P129","relationship_zh":"论文104904对象/26076 articulated/45020 joints与当前发布106687/24652不一致，分别保留","access_zh":"公开仓可直接下载；terms仓需登录并接受源条款；本批只保留对象级索引统计和固定SHA-256，不复制主体","included_directory":"updates/2026-12-04/0133-parallel/simsure/","scope_note_zh":"公开viewer仅有存储train split；论文22127训练对象/850测试对象的精确ID清单未发布。作者移除与测试Chamfer<0.015的4460个训练对象，并排除测试的UniPhys counterpart；跨来源近重复和预训练视觉先验仍需审计。","ai_model_zh":"Qwen2.5-VL-7B+LoRA布局/物理属性模型、1.3B TRELLIS.2；diffusion policy+CLIP机器人策略","tested_protocol_or_result_zh":"200资产人工行为基准precision/recall/F1为88/96/92%；850对象图生3D joint accuracy 19%（最佳基线8%）；三项机器人任务各300对象×20专家尝试、30未见对象测试，成功45/18/11%。","evidence_type_zh":"arXiv v1全文+作者项目页+HF固定公开/条款仓API+官方index.parquet逐行统计","ai_evidence_url":"https://arxiv.org/abs/2612.04156v1"},
{
"dataset_id":"D140","domain_zh":"智能制造","dataset_title":"3D-ADAM","official_url":"https://huggingface.co/datasets/pmchard/3D-ADAM","doi":"10.57967/hf/5526","version_or_revision":"原始ed7530023e03173d304b7d6ab51a6ee4796ba7f7；prepared b1081b2953e8075a1985dde729cabd498e67d84b","first_release_date":"2025-05-16","version_release_date":"2025-10-13","repository_snapshot_date":"2026-12-04","data_origin_zh":"217个独立3D打印物理工件、4种工业深度传感器的工业现场RGB+3D扫描","count":"14120","unit_zh":"高分辨率扫描；27346缺陷标注/12类和27346机械元素标注/16类；原始673954238510 bytes","dataset_license":"CC BY-NC-SA 4.0","paper_id":"P130","relationship_zh":"2025数据/2025 arXiv与2026 ICRA终版分开标日","access_zh":"完整原始数据及15.718GB prepared数据官方公开；本批合法保留同一test/bulge的RGB、XYZ和mask代表样本","included_directory":"updates/2026-12-04/0133-parallel/3d_adam/","scope_note_zh":"论文称按物理工件实例划分以阻断多视角泄漏；但prepared树validation/good与ground-truth布局不能透明复建论文缺陷工件60:40 test/validation，须取得part-instance manifest。共享23类CAD/制造/采集域不代表未见几何或设备泛化。","ai_model_zh":"PatchCore、UniNet、DinoMaly、3DSR、TransFusion、GLFM等2D/3D/RGB+3D异常检测","tested_protocol_or_result_zh":"PatchCore 2D image/pixel AUROC 0.962/0.865；RGB+3D基准0.976/0.842；3DSR、TransFusion、GLFM 3D image AUROC 0.485/0.633/0.791。单固定split，无重复seed/CI。","evidence_type_zh":"arXiv v2+IEEE DOI+HF DOI/固定树逐文件审计+CC许可代表样本SHA-256","ai_evidence_url":"https://arxiv.org/abs/2507.07838v2"},
{
"dataset_id":"D141","domain_zh":"机器人","dataset_title":"EgoSteer-Egocentric","official_url":"https://huggingface.co/datasets/EgoSteer/EgoSteer-Egocentric","doi":"","version_or_revision":"ebdc4cb39ab3d729548e57cd19a69ce9577a4017（移动main，无tag）","first_release_date":"2026-09-23","version_release_date":"2026-12-04","repository_snapshot_date":"2026-12-04","data_origin_zh":"8个第一视角人手视频来源转换的双手腕/指尖状态、动作、相机与指令标注；部分源直接含RGB","count":"3001216","unit_zh":"episodes；974544367 frames、约9023.56小时；7436 files/964613873207 bytes","dataset_license":"逐来源：CC BY-SA 4.0、CC BY-NC 4.0、CDLA-Permissive 2.0、Ego4D custom、Apache-2.0等；无统一许可","paper_id":"P133","relationship_zh":"2026-06/10旧论文配2026-12-04数据实质扩充；论文12源/9606h与公开8源/9023.56h分开","access_zh":"固定提交公开；部分配置仅标签/源帧索引，媒体需按上游条款取得；本批保留8源库存CSV，不复制964.6GB主体","included_directory":"updates/2026-12-04/0133-parallel/egosteer/","scope_note_zh":"8个config全部只有train；随机episode划分会泄漏同source_media/场景/人员。应按source dataset+source_media分组。论文3K/6K/9.6K不仅数据量不同，steps/GPU/global batch也变化。当前包缺4个论文来源及固定规模样本清单。","ai_model_zh":"Qwen3-VL-2B+flow-matching action expert+DINOv3 world-model objective；DAgger","tested_protocol_or_result_zh":"10任务×10实机trial：scratch/3K/6K/9.6K为30/40/43/60%；同任务EgoSteer/Being-H0.5/pi0.5为74/39/22%；四项难任务DAgger 62.5%对普通FT 22.5%。","evidence_type_zh":"arXiv v2+作者项目页+HF固定提交完整tree/meta库存与逐来源许可审计","ai_evidence_url":"https://arxiv.org/abs/2607.09701v2"},
]

p01 = next(r for r in papers if r["paper_id"] == "P01")
p01.update({
    "method_zh":"以Qwen3-VL-4B把失败轨迹编码为进度、结果、失败action/type/outcome与恢复奖励，再用于PPO和失败引导示教选择；含仿真和PiPER实机验证。",
    "limitation_zh":"full split为118354/3000/3000，验证/测试只从RoboTwin同任务池预留，全部42382条RoboDojo进入训练；没有任务或平台holdout，不能据此声称跨任务/平台迁移。29500条structured是细粒度子集，history/single的464857行分别是评分行而非新增轨迹。",
})

new_papers = [
{"paper_id":"P128","domain_zh":"机械","title":"AeroPartBench: Error Dilution and Cancellation in the Evaluation of Neural Aerodynamics","authors_bibtex":"Zang, Peiyu and Xu, Chenheng and Zhu, Yixin","venue":"arXiv","publication_type":"preprint","primary_date":"2026-12-02","date_type_zh":"arXiv v1首次提交18:41:56 UTC","revision_date":"","identifier":"2612.04313","dataset_ids":"","canonical_url":"https://arxiv.org/abs/2612.04313v1","publisher_or_fulltext_url":"https://arxiv.org/html/2612.04313v1","pdf_url":"https://arxiv.org/pdf/2612.04313v1","method_zh":"在DrivAerStar和DrivAerML上逐部件评估九种气动代理模型，并把轮部压力误差作为Transolver/PointNet的定向训练信号。DrivAerStar按车辆2000/201/1400划分并留出E/F/N车身风格。","limitation_zh":"DrivAerStar公开主卡规模/许可与当前可见1250行审阅子集冲突，DrivAerML当前484-case revision也不同于论文旧48-case外测，故P-only。轮压RMSE比全表面高21–79%，DrivAerML只有4.3–17.3% cellwise绝对阻力误差残留为净误差；继续研究复用了已检查的1400测试车。"},
{"paper_id":"P129","domain_zh":"机器人","title":"SimSure: Towards Behavior Guarantees for Interactive 3D Assets","authors_bibtex":"Jauhri, Snehal and Schmid, Katharina and Nießner, Matthias and Dai, Angela","venue":"arXiv","publication_type":"preprint","primary_date":"2026-12-02","date_type_zh":"arXiv v1首次提交16:51:41 UTC","revision_date":"","identifier":"2612.04156","dataset_ids":"D139","canonical_url":"https://arxiv.org/abs/2612.04156v1","publisher_or_fulltext_url":"https://arxiv.org/html/2612.04156v1","pdf_url":"https://arxiv.org/pdf/2612.04156v1","method_zh":"用行为规范自动测试并修复关节、碰撞体、静止姿态与质量；用修复资产训练单图可仿真3D生成器和三项机器人扩散策略。","limitation_zh":"论文104904/26076与发布106687/24652未协调；精确22127/850训练测试ID未公开。公开viewer的train仅是存储split；terms仓需接受上游条款，视觉资产还需从源库重建。"},
{"paper_id":"P130","domain_zh":"智能制造","title":"3D-ADAM: A Dataset for 3D Anomaly Detection in Additive Manufacturing","authors_bibtex":"McHard, Paul and Audonnet, Florent P. and Summerell, Oliver and Andraos, Sebastian and Henderson, Paul and Aragon-Camarasa, Gerardo","venue":"IEEE International Conference on Robotics and Automation (ICRA)","publication_type":"conference paper","primary_date":"2025-07-10","date_type_zh":"arXiv v1首次提交；数据更早于2025-05公开","revision_date":"2025-09-23","identifier":"10.1109/ICRA57385.2026.11697283","dataset_ids":"D140","canonical_url":"https://doi.org/10.1109/ICRA57385.2026.11697283","publisher_or_fulltext_url":"https://arxiv.org/abs/2507.07838v2","pdf_url":"https://arxiv.org/pdf/2507.07838v2","method_zh":"在工业现场RGB+3D增材制造扫描上比较2D、3D及融合异常检测，评价图像级与像素级AUROC/F1/AUPRO。","limitation_zh":"论文称按物理工件阻断多视角泄漏，但当前prepared目录无法透明复建缺陷工件60:40验证/测试；仅单固定split且共享CAD/制造/传感域，不证明未见几何、材料、打印机或传感器泛化。"},
{"paper_id":"P131","domain_zh":"机械","title":"The Hidden Adapter: Transductive Standardisation in Time Series Domain Adaptation","authors_bibtex":"T T, Simhaa","venue":"arXiv","publication_type":"preprint","primary_date":"2026-12-02","date_type_zh":"arXiv v1首次提交10:06:56 UTC","revision_date":"","identifier":"2612.03549","dataset_ids":"","canonical_url":"https://arxiv.org/abs/2612.03549v1","publisher_or_fulltext_url":"https://arxiv.org/html/2612.03549v1","pdf_url":"https://arxiv.org/pdf/2612.03549v1","method_zh":"以1D-CNN/ResNet18/TCN复核12种UDA、5种source-free和8种TTA，区分source、独立target calibration、running、complete-test与label-oracle标准化；约训练19700个模型。","limitation_zh":"Paderborn 2016旧原始数据与2026新审计分开。整份target test均值/方差属于Level-3 transductive访问；换source统计量后四种UDA在FD平均macro-F1下降14.8点。Zenodo工件26/26表可复现但不含受CC BY-NC约束的原始信号。"},
{"paper_id":"P132","domain_zh":"机械","title":"Statistical model distillation for discovery of inelastic constitutive models with quantified uncertainty","authors_bibtex":"Potnis, Atharva and Urrea-Quintero, Jorge-Humberto and Anton, David and Wessels, Henning","venue":"arXiv","publication_type":"preprint","primary_date":"2026-12-01","date_type_zh":"arXiv v1首次提交14:33:49 UTC","revision_date":"","identifier":"2612.02550","dataset_ids":"","canonical_url":"https://arxiv.org/abs/2612.02550v1","publisher_or_fulltext_url":"https://arxiv.org/html/2612.02550v1","pdf_url":"https://arxiv.org/pdf/2612.02550v1","method_zh":"用精确GP、IAF normalizing flow、Wasserstein-1 critic与Sobol约简，从9条含噪应力历史恢复五类广义标准材料本构结构及不确定性。","limitation_zh":"E/VE/EVP 10/10、VEEP 9/10恢复，但VEVP参数g_MW/H_iso的95%覆盖仅22%/54%；全部是同一合成生成体系。公开GPL-3.0包可生成数据，本批seed42015复现2477积分点、1394测量点、976/418 GP训练/留出点，未运行A100级完整NF。"},
{"paper_id":"P133","domain_zh":"机器人","title":"EgoSteer: An Open-Source Full-Stack System Towards Steerable Dexterous Manipulation from Egocentric Videos","authors_bibtex":"Zhong, Yifan and Chen, Zhang and Guan, Tianrui and Zeng, Fanlian and Lui, Ka Nam and Ye, Yuyao and Zhang, Tingrui and Li, Jiayi and He, Tianjia and Lou, Wenjie and Yan, Ruilin and Ji, Xinhao and Zhao, Guangyu and Zhang, Jiayuan and Xu, Wenxi and Ma, Chengdong and Chen, Yuanpei and Yang, Yaodong","venue":"arXiv","publication_type":"preprint","primary_date":"2026-06-21","date_type_zh":"arXiv v1首次提交","revision_date":"2026-10-05","identifier":"2607.09701","dataset_ids":"D141","canonical_url":"https://arxiv.org/abs/2607.09701v2","publisher_or_fulltext_url":"https://arxiv.org/html/2607.09701v2","pdf_url":"https://arxiv.org/pdf/2607.09701v2","method_zh":"Qwen3-VL-2B连接flow-matching动作专家，并以DINOv3世界模型目标预训练第一视角人手视频；再用实机post-training与DAgger适配灵巧手。","limitation_zh":"论文12源/9606h不能由当前8源/9023.56h公开包完整重建；缺固定3K/6K/9.6K样本清单和逐trial outcome。规模消融同时改变训练步数、GPU与global batch，每任务10次试验无独立模型seed/CI。"},
]

datasets.extend(new_datasets)
papers.extend(new_papers)
write_csv(DATASETS, dfields, datasets)
write_csv(PAPERS, pfields, papers)
write_csv(HERE / "datasets_added.csv", dfields, new_datasets)
write_csv(HERE / "papers_added.csv", pfields, new_papers)

correction_fields = ["id", "change", "evidence", "risk"]
corrections = [
    {"id":"D02","change":"固定冻结revision并分离5.577TB原始归档、2.811TB仓库存储与31MB浏览parquet；重写split","evidence":"HF fixed revision 7e44523d... + README + datasets-server size","risk":"原条目把上传进度revision当正式版本"},
    {"id":"P01","change":"撤回按任务/平台划分可检验迁移的表述","evidence":"val/test仅从RoboTwin同任务池预留；RoboDojo全部train","risk":"同任务随机轨迹留出会高估迁移"},
]
write_csv(HERE / "corrections.csv", correction_fields, corrections)

review_fields = ["candidate", "decision", "reason"]
reviews = [
    {"candidate":"SimSure-100K","decision":"纳入D139/P129","reason":"固定公开数据、逐对象许可、三组真实AI实验；保留paper/release统计冲突"},
    {"candidate":"AeroPartBench","decision":"纳入P128","reason":"九模型双基准及部件级误差实验；数据版本/许可冲突故不新增D"},
    {"candidate":"3D-ADAM","decision":"纳入D140/P130（历史漏收）","reason":"物理工件、固定公开版本、CC BY-NC-SA、真实异常检测基准与代表样本"},
    {"candidate":"The Hidden Adapter","decision":"纳入P131（旧数据+新审计）","reason":"约19700模型和26/26表复算；揭示complete-test统计量信息访问"},
    {"candidate":"Statistical model distillation","decision":"纳入P132","reason":"GPL生成器、冻结合成协议、90 runs与seed42015最小生成复现"},
    {"candidate":"EgoSteer-Egocentric","decision":"纳入D141/P133（实质数据更新）","reason":"固定移动main完整tree；公开8源规模大幅扩充且有实机实验"},
    {"candidate":"AfterMath","decision":"暂缓","reason":"过滤后54572-clip语料及精确split manifest未公开"},
    {"candidate":"Driving Events Dataset / 2612.01717","decision":"暂缓","reason":"官方单驾驶员三趟与论文三驾驶员/LODO描述冲突"},
    {"candidate":"SUDA-400K","decision":"暂缓","reason":"manual gated、无许可证、视觉数量仍为计划值"},
]
write_csv(HERE / "candidate_review.csv", review_fields, reviews)

readme = ROOT / "README.md"
text = readme.read_text(encoding="utf-8")
text = text.replace("核心清单含 131 个数据集，文献表含 127 条研究记录。", "核心清单含 134 个数据集，文献表含 133 条研究记录。", 1)
text = text.replace("最新增量：[12 月 4 日 00:35 四方向并行增量、三项数据、五篇研究与版本边界复核](updates/2026-12-04/0035-parallel/)。", "最新增量：[12 月 4 日 01:33 四方向并行增量、三项数据、六篇研究与RoboFailAtlas实质纠错](updates/2026-12-04/0133-parallel/)。\n\n上一轮：[12 月 4 日 00:35 四方向并行增量、三项数据、五篇研究与版本边界复核](updates/2026-12-04/0035-parallel/)。", 1)
text = text.replace("| AI × 机器人 | 44 |", "| AI × 机器人 | 46 |", 1)
text = text.replace("| AI × 智能制造 | 32 |", "| AI × 智能制造 | 33 |", 1)
text += "\n\nD139–D141 于 2026-12-04 01:33 批次并行复核。D139 将SimSure论文104,904对象/26,076 articulated与公开双仓106,687/24,652分列，并保留对象级许可及未公开精确split manifest的边界；D140把2025数据、2025预印本和2026 ICRA终版分开，随批保留CC BY-NC-SA代表RGB/XYZ/mask，同时警示prepared目录不能透明复建论文工件级验证划分；D141固定01:35仍在扩充的EgoSteer移动main，公开8源/9,023.56小时不冒充论文12源/9,606小时。P128/P131/P132分别补入部件级气动误差、新的transductive标准化审计和可生成合成本构基准。D02/P01同步撤回任务/平台迁移表述：验证/测试只从RoboTwin同任务池预留，RoboDojo全部进入训练；5.577TB原始归档、2.811TB仓库存储和31MB浏览视图三种规模不再混写。完整证据、代表原件和校验和见01:33批次。\n"
readme.write_text(text, encoding="utf-8")

print("built D139-D141, P128-P133, corrected D02/P01, updated README")
