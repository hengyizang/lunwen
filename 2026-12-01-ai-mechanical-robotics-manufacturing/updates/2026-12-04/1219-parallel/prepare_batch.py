#!/usr/bin/env python3
"""Append the 12:19 Shanghai batch to the core CSV indexes."""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BATCH = Path(__file__).resolve().parent
DATASETS = ROOT / "datasets.csv"
PAPERS = ROOT / "papers" / "papers.csv"


def read_csv(path: Path):
    with path.open(newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write_csv(path: Path, fields, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="raise")
        w.writeheader()
        w.writerows(rows)


dataset_rows = [
    {
        "dataset_id": "D189", "domain_zh": "机械",
        "dataset_title": "MCC5-THU to Ottawa bearing-fault classification reproducibility package v3",
        "official_url": "https://doi.org/10.5281/zenodo.24503848", "doi": "10.5281/zenodo.24503848",
        "version_or_revision": "Zenodo version-chain v3；当前记录2026-11-24创建、2026-12-03更新",
        "first_release_date": "2026-11-19", "version_release_date": "2026-11-24", "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "旧MCC5-THU与Ottawa真实轴承振动数据配2026新实验工件",
        "count": "59+32", "unit_zh": "source+target recordings；7200条target逐记录预测",
        "dataset_license": "实验工件CC BY 4.0；MCC5-THU v1与Ottawa v2均CC BY 4.0",
        "paper_id": "P183", "relationship_zh": "原始数据2026-01/02；新实验工件2026-11/12，日期与版本分开",
        "access_zh": "公开实验ZIP、split、OOF/target预测与代码；旧8.9GB原始数据保留官方入口",
        "included_directory": "updates/2026-12-04/1219-parallel/mcc5_ottawa_v3/",
        "scope_note_zh": "source-only 3×2 grouped CV的三个outer fold均8/4工况组且零交叉；Ottawa 32 recordings只对应两台物理电机/类别，target结果为探索性迁移，不是32台电机外推。",
        "ai_model_zh": "physical-time/memoryless SNN、RF、ExtraTrees、SVM及集成；5 arms、11 classifiers、4 rules",
        "tested_protocol_or_result_zh": "9-feature physical-time SNN Ottawa AUC .9765625/Macro-F1 .87451；continuous ExtraTrees .980469/.906158；T2/16 ET source-threshold .992188/.968720。",
        "evidence_type_zh": "Zenodo版本链、DataCite旧数据元数据、完整split/逐记录预测与本地指标复算",
        "ai_evidence_url": "https://doi.org/10.5281/zenodo.24503848",
    },
    {
        "dataset_id": "D190", "domain_zh": "机电一体化", "dataset_title": "BLDC-LSEC v1 run-level data with grouped encoder-speed baseline",
        "official_url": "https://doi.org/10.17632/gphc6wy6p5.1", "doi": "10.17632/gphc6wy6p5.1",
        "version_or_revision": "Mendeley v1；配套代码v1.0.0 DOI 10.5281/zenodo.24649878",
        "first_release_date": "2026-12-01", "version_release_date": "2026-12-01", "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "单台真实BLDC装置的空载、发电机带载与PI控制运行",
        "count": "192", "unit_zh": "hardware runs（41 no-load/91 loaded/60 PI）；AI子集91 runs/55工况组",
        "dataset_license": "数据CC BY 4.0；代码MIT", "paper_id": "",
        "relationship_zh": "无AI论文；官方数据配本批新增可重做分组基线，不冒充作者发表结果",
        "access_zh": "官方ZIP 8166135697 bytes；保存覆盖192 run的7个摘要原件269860 bytes、官方代码与完整OOF",
        "included_directory": "updates/2026-12-04/1219-parallel/bldc_lsec/",
        "scope_note_zh": "5-fold GroupKFold保持同condition重复不跨折；特征排除编码器target、日期、路径、repeat和人工outcome。只说明单装置相邻命令/负载插值，不是跨电机或原始波形诊断。",
        "ai_model_zh": "Ridge、ExtraTrees（500 trees, leaf≥2）与sensorless-feedback identity baseline",
        "tested_protocol_or_result_zh": "Ridge MAE/RMSE/R²=8.221/19.739rpm/.9811；ExtraTrees 9.106/20.594/.9795；identity 115.230/611.544/-17.114。",
        "evidence_type_zh": "Mendeley固定元数据/官方哈希摘要、Zenodo MIT代码与本批grouped OOF实验",
        "ai_evidence_url": "https://doi.org/10.5281/zenodo.24649878",
    },
    {
        "dataset_id": "D191", "domain_zh": "智能制造", "dataset_title": "ShapeGen3DCP filament cross-section dataset v1.1",
        "official_url": "https://doi.org/10.5281/zenodo.22897761", "doi": "10.5281/zenodo.22897761",
        "version_or_revision": "v1.1 corrective release；v1 DOI 10.5281/zenodo.19473878",
        "first_release_date": "2026-04-13", "version_release_date": "2026-09-22", "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "PFEM虚拟3D混凝土打印与三篇既有研究的实验截面",
        "count": "357+22", "unit_zh": "numerical cases + experimental contours；379 contours/384 files",
        "dataset_license": "记录和包内README未声明数据许可；open access不代替许可，本批不再分发轮廓",
        "paper_id": "P184", "relationship_zh": "论文2026-02-11先上线；数据v1/v1.1于4月/9月后公开，v1.1不是论文原训练版本",
        "access_zh": "官方v1.1 ZIP 2232310 bytes；只保存官方元数据、库存和两版本差异审计",
        "included_directory": "updates/2026-12-04/1219-parallel/shapegen3dcp_v11/",
        "scope_note_zh": "论文split 1L=154/14/16、2L=154/12/6，但后者仅和为172而释放表有173例；无split manifest。归一化称基于dataset统计，是否仅train拟合不明。N5论文密度2846而匹配公开行ID36为2486。",
        "ai_model_zh": "五输入残差NN预测Fourier轮廓描述子；AdamW、batch16、重建+平滑损失",
        "tested_protocol_or_result_zh": "10个未见PFEM与10个外部实验案例；多数宽/高/面积/接触长度误差1–10%，实验最大18.1%。v1.1实际改变两层目录12文件，面积变化-27.31%至+156.55%。",
        "evidence_type_zh": "出版方/Polimi全文、Zenodo v1/v1.1原件哈希与逐文件几何差异审计",
        "ai_evidence_url": "https://doi.org/10.1016/j.compstruc.2026.108142",
    },
    {
        "dataset_id": "D192", "domain_zh": "机器人", "dataset_title": "RedPhys / REALM physical-world model red-teaming benchmark v1.0.0",
        "official_url": "https://doi.org/10.5281/zenodo.23653093", "doi": "10.5281/zenodo.23653093",
        "version_or_revision": "Zenodo v1.0.0（旧名REALM）；论文当前arXiv v2已改名RedPhys",
        "first_release_date": "2026-10-26", "version_release_date": "2026-10-26", "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "7个物理域的832个既有单帧MCQ，经12种攻击生成同源对抗变体",
        "count": "9980 / 129740 + 10816", "unit_zh": "实际对抗cases / attack-model calls + clean calls；论文设计值9984/129792",
        "dataset_license": "顶层Apache-2.0；原图/衍生图沿上游混合许可，62个AgiBot为CC BY-NC-SA 4.0",
        "paper_id": "P185", "relationship_zh": "v1数据先于11月论文v2，未覆盖v2新增三类PhyAgent扩展",
        "access_zh": "evaluation.zip 20974639 bytes公开；本批仅交付无图像/问题/回答的文本行数与缺失键审计",
        "included_directory": "updates/2026-12-04/1219-parallel/redphys/",
        "scope_note_zh": "纯测试benchmark无train/val。独立单位是832 source scenes，12 attacks×13 models是重复测量；公开旧基准来源存在预训练污染且目标只人工抽查。公开产物缺AgiBot 705三攻击及706的CoA。",
        "ai_model_zh": "13个PhyModels、12种黑盒red-team方法、3种预处理防御；v2另测3类tool-using agents",
        "tested_protocol_or_result_zh": "平均clean accuracy 67.1%；PromptInject/CoA/AnyAttack平均ASR 64.8/54.6/49.9%；BlueSuffix使PromptInject 65.6→43.9%。实际总calls 140556与论文总数一致。",
        "evidence_type_zh": "arXiv v2全文、Zenodo固定evaluation结果、169个结果文件逐行计数与缺失source复算",
        "ai_evidence_url": "https://arxiv.org/abs/2606.23892v2",
    },
    {
        "dataset_id": "D193", "domain_zh": "智能制造", "dataset_title": "ML for Microscopy Hackathon 3 cryo-FIB segmentation development set",
        "official_url": "https://doi.org/10.5281/zenodo.24786597", "doi": "10.5281/zenodo.24786597",
        "version_or_revision": "未声明version字段的2026-12-03固定记录",
        "first_release_date": "2026-12-03", "version_release_date": "2026-12-03", "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "旧Zenodo 21804785的cryo-FIB SEM与三模型分割输出、人工校对标签",
        "count": "169 / 507+169", "unit_zh": "唯一SEM / 模型候选masks+proofread masks；ZIP物理复制676 images",
        "dataset_license": "CC BY 4.0", "paper_id": "P186",
        "relationship_zh": "旧训练图/模型配12月新带答案挑战开发集；不是新训练采集或未公开测试集",
        "access_zh": "官方ZIP 1072167412 bytes；保存3个完整CSV与Range提取1图+4 masks（约1.5MB）",
        "included_directory": "updates/2026-12-04/1219-parallel/cryo_fib_hackathon/",
        "scope_note_zh": "无train/val/test；页面所称另169张test未公开。169原图各复制A/B/C/D四份且CRC相同，不能作676独立图；公开源库可文件匹配，规则禁止不等于技术隔离。",
        "ai_model_zh": "三个匿名cryo-FIB语义分割模型输出；挑战任务识别/评分人工proofread候选",
        "tested_protocol_or_result_zh": "公开含507模型masks可全量复算；本批只在img_0001核验model_2/3/1前景宏IoU=.900813/.939372/.938815，不冒充全榜成绩。",
        "evidence_type_zh": "Zenodo新旧记录、官方CSV、ZIP中央目录CRC、Range代表原件与单图指标复算",
        "ai_evidence_url": "https://doi.org/10.5281/zenodo.24786597",
    },
    {
        "dataset_id": "D194", "domain_zh": "机器人", "dataset_title": "WET-OP Bench Train wet-lab manipulation demonstrations",
        "official_url": "https://huggingface.co/datasets/InternRobotics/WETOP-Bench-Train/tree/043dbdb6a26134876bebf82b4468d922f614d0d9",
        "doi": "", "version_or_revision": "fixed revision 043dbdb6a26134876bebf82b4468d922f614d0d9",
        "first_release_date": "2026-11-20", "version_release_date": "2026-11-20", "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "Lift2双臂湿实验室仿真，14个有示范任务",
        "count": "7000 / 19654550", "unit_zh": "episodes / frames；35056 payload files/541374302769 bytes",
        "dataset_license": "MIT", "paper_id": "P187",
        "relationship_zh": "训练数据11月先公开，论文arXiv v1于2026-12-03首发",
        "access_zh": "504.19GiB固定manifest公开；保存完整Task01 episode parquet、任务元数据与16帧摘要",
        "included_directory": "updates/2026-12-04/1219-parallel/wetop_bench/",
        "scope_note_zh": "独立单位是episode；四同步相机和帧不可拆，唯一键为(task,index)。同任务test仍复用任务/资产/操作结构；完整680-episode test只在在线服务，无法离线精确重放。",
        "ai_model_zh": "pi0.5、OpenWAM、InternW0-Delta；100k steps、batch256",
        "tested_protocol_or_result_zh": "三独立runs；InternW0-Delta示范14任务SR/stage=34.2/60.7%，6个零样本任务=.8/15.5%，20任务总体24.2/47.1%。",
        "evidence_type_zh": "arXiv全文、HF固定API/manifest/LICENSE、原始episode parquet与payload规模审计",
        "ai_evidence_url": "https://arxiv.org/abs/2612.05836v1",
    },
]

paper_rows = [
    {"paper_id":"P183","domain_zh":"机械","title":"Reproducible Python Code and Experimental Results for AI-Based Bearing Fault Classification Using Vibration Sensor Data: Effects of Signal Representations and Decision Thresholds","authors_bibtex":"","venue":"Zenodo","publication_type":"research artifact; version-chain v3","primary_date":"2026-11-19","date_type_zh":"artifact v1 first public","revision_date":"2026-12-03 current record update","identifier":"10.5281/zenodo.24503848","dataset_ids":"D189","canonical_url":"https://doi.org/10.5281/zenodo.24503848","publisher_or_fulltext_url":"https://zenodo.org/records/24503848","pdf_url":"","method_zh":"MCC5-THU source-only分组嵌套CV比较SNN/传统分类器与阈值规则，并零训练使用Ottawa作探索性target评估。","limitation_zh":"无正式论文；Ottawa 32记录只来自两台物理电机/类别，source 12 groups也是工况组，不支持跨设备泛化。"},
    {"paper_id":"P184","domain_zh":"智能制造","title":"ShapeGen3DCP: A deep learning framework for layer shape prediction in 3D concrete printing","authors_bibtex":"Rizzieri, Giacomo and Lanteri, Federico and Ferrara, Liberato and Cremonesi, Massimiliano","venue":"Computers & Structures","publication_type":"journal article","primary_date":"2026-02-11","date_type_zh":"first available online","revision_date":"2026-09-22 dataset v1.1","identifier":"10.1016/j.compstruc.2026.108142","dataset_ids":"D191","canonical_url":"https://doi.org/10.1016/j.compstruc.2026.108142","publisher_or_fulltext_url":"https://re.public.polimi.it/handle/11311/1305845","pdf_url":"https://re.public.polimi.it/retrieve/83fb9de3-2864-4881-b4f4-911299220861/Rizzieri%20et%20al%20C%26S%202026.pdf","method_zh":"残差NN把材料/工艺无量纲输入映射为Fourier轮廓描述子，分别预测单层和双层3D混凝土打印截面。","limitation_zh":"v1.1晚于论文且无split manifest；双层split计数与173例释放数据相差1，归一化边界不明，论文N5密度与数据表冲突。"},
    {"paper_id":"P185","domain_zh":"机器人","title":"RedPhys: An Extensible Red-Teaming Platform for Physical-World Models and Agents","authors_bibtex":"Zhao, Yifei and Lou, Qian and Zheng, Mengxin","venue":"arXiv; accepted NeurIPS 2026 E&D per authors","publication_type":"preprint","primary_date":"2026-06-22","date_type_zh":"arXiv v1 first submission","revision_date":"2026-11-07 arXiv v2 renamed RedPhys","identifier":"arXiv:2606.23892v2","dataset_ids":"D192","canonical_url":"https://arxiv.org/abs/2606.23892v2","publisher_or_fulltext_url":"https://arxiv.org/html/2606.23892v2","pdf_url":"https://arxiv.org/pdf/2606.23892v2","method_zh":"在832物理场景上统一比较13个VLM、12种黑盒攻击、3种防御，并在v2扩展tool-using agents。","limitation_zh":"Zenodo v1仍是旧名且不含v2 agent扩展；同源场景重复、公开旧基准预训练污染、生成目标仅抽查，混合上游许可不能整体按Apache再分发。"},
    {"paper_id":"P186","domain_zh":"智能制造","title":"Machine Learning for Microscopy Hackathon 3 dataset: Evaluating performance of machine-learning based cryo-FIB lamella segmentation","authors_bibtex":"Berger, Casper and Darrow, Michele","venue":"Zenodo","publication_type":"challenge development artifact","primary_date":"2026-12-03","date_type_zh":"fixed record first public","revision_date":"","identifier":"10.5281/zenodo.24786597","dataset_ids":"D193","canonical_url":"https://doi.org/10.5281/zenodo.24786597","publisher_or_fulltext_url":"https://zenodo.org/records/24786597","pdf_url":"","method_zh":"公开169幅cryo-FIB SEM、三模型匿名候选分割与人工校对mask，供识别和评分最佳候选。","limitation_zh":"只是带答案开发集，未公开另169图测试集或排行榜；每张原图在ZIP复制四份，且可与旧公开源库匹配。"},
    {"paper_id":"P187","domain_zh":"机器人","title":"Beyond Motion Execution: Benchmarking Embodied Agents on Wet-Lab Operations and Procedures","authors_bibtex":"Gao, Xing and Chen, Jiantong and Zhu, Zihou and Zou, Yude and Li, Xinyu and others","venue":"arXiv","publication_type":"preprint","primary_date":"2026-12-03","date_type_zh":"arXiv v1 first submission","revision_date":"","identifier":"arXiv:2612.05836v1","dataset_ids":"D194","canonical_url":"https://arxiv.org/abs/2612.05836v1","publisher_or_fulltext_url":"https://arxiv.org/abs/2612.05836v1","pdf_url":"https://arxiv.org/pdf/2612.05836v1","method_zh":"在20个湿实验室双臂任务上微调和评测pi0.5、OpenWAM与InternW0-Delta，分同任务因素留出和六任务零样本。","limitation_zh":"完整680-episode测试只在线；公开validation无轨迹。同任务测试复用资产和操作结构，六零样本任务成功率仅0.8%。"},
]

candidate_rows = [
    ["MCC5-THU→Ottawa v3","机械","include D189/P183","新实验工件完整split/逐记录预测可复算；物理电机单位边界明确","https://doi.org/10.5281/zenodo.24503848"],
    ["BLDC-LSEC v1","机电一体化","include D190","官方192 run数据配本批严格按condition分组的可重做AI基线","https://doi.org/10.17632/gphc6wy6p5.1"],
    ["ShapeGen3DCP v1.1","智能制造","include D191/P184","出版全文有真实PFEM/外部实验评估；v1.1十二文件实质修正与许可缺失显式审计","https://doi.org/10.5281/zenodo.22897761"],
    ["RedPhys/REALM","机器人","include D192/P185","固定evaluation结果有13模型×12攻击；实际文件规模、版本错位与混合许可已纠正","https://doi.org/10.5281/zenodo.23653093"],
    ["ML for Microscopy Hackathon 3","智能制造","promote D193/P186 from prior exclusion","实际提取模型输出并核出169图四重复制；明确仅开发集和源库匹配风险","https://doi.org/10.5281/zenodo.24786597"],
    ["WET-OP Bench","机器人","include D194/P187","504GiB固定manifest和原始episode；三策略三runs且任务级零样本结果可核","https://arxiv.org/abs/2612.05836v1"],
    ["PVD APC/SPC v2","智能制造","dedupe","已于12-03交付；本轮新核出lot/batch随机拆分泄漏但不重复计数","https://doi.org/10.5281/zenodo.23442538"],
    ["Industrial Foundation Model","智能制造","defer","数据不公开再分发、代码/权重仅请求，缺原始数据和复现资产","https://doi.org/10.3390/technologies14120816"],
    ["Sensors physics-informed bearing representations","机械","defer","分实例拆分良好但无作者代码/固定split，若干源数据版本和许可不足","https://doi.org/10.3390/s26237643"],
    ["Microscopy mask collection v1.1","智能制造","defer","无聚合分数且MetalDAM上游CC BY-NC-ND与集合CC BY冲突，spot跨split","https://doi.org/10.5281/zenodo.24402746"],
    ["TDCR current/vision","机电一体化","exclude","主要是物理最小二乘而非AI，电流与视觉不同步且仅按14命令配对","https://doi.org/10.17632/zxgrzmyn52.1"],
    ["HuGEM/RoboIntervene/FINEST/TachinPose-VET","机器人","defer","固定公开数据、许可或论文监督集尚不可得","https://arxiv.org/abs/2612.05836v1"],
]


def main():
    dfields, existing_d = read_csv(DATASETS)
    assert [r["dataset_id"] for r in dataset_rows] == [f"D{i}" for i in range(189, 195)]
    assert not ({r["dataset_id"] for r in dataset_rows} & {r["dataset_id"] for r in existing_d})
    write_csv(DATASETS, dfields, existing_d + dataset_rows)
    write_csv(BATCH / "datasets_added.csv", dfields, dataset_rows)

    pfields, existing_p = read_csv(PAPERS)
    assert not ({r["paper_id"] for r in paper_rows} & {r["paper_id"] for r in existing_p})
    write_csv(PAPERS, pfields, existing_p + paper_rows)
    write_csv(BATCH / "papers_added.csv", pfields, paper_rows)

    with (BATCH / "candidate_review.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["candidate", "domain_zh", "decision", "reason", "official_url"])
        w.writerows(candidate_rows)

    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    text = text.replace("**核心清单含 181 个数据集，文献表含 182 条研究记录。**", "**核心清单含 187 个数据集，文献表含 187 条研究记录。**")
    old_latest = "最新增量：[12 月 4 日 11:27 七项并行增量、风机载荷、生物肌环、RoboProcessBench、MotionDLO、钢缺陷、LiDAR与塔吊隐私修正](updates/2026-12-04/1127-parallel/)。"
    new_latest = "最新增量：[12 月 4 日 12:19 六项并行增量、轴承迁移、BLDC、ShapeGen3DCP、RedPhys、cryo-FIB与WET-OP](updates/2026-12-04/1219-parallel/)。\n\n上一轮：" + old_latest
    assert old_latest in text
    text = text.replace(old_latest, new_latest, 1)
    text = text.replace("| AI × 机械 | 40 |", "| AI × 机械 | 41 |")
    text = text.replace("| AI × 机器人 | 64 |", "| AI × 机器人 | 66 |")
    text = text.replace("| AI × 机电一体化 | 35 |", "| AI × 机电一体化 | 36 |")
    text = text.replace("| AI × 智能制造 | 42 |", "| AI × 智能制造 | 44 |")
    readme.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
