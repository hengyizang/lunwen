#!/usr/bin/env python3
"""Build the 2026-12-04 16:14 Shanghai evidence batch and core-index deltas."""
from __future__ import annotations

import csv
import hashlib
import json
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
TMP = Path("/tmp/lunwen1601")


def write_text(rel: str, text: str) -> None:
    p = HERE / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.rstrip() + "\n", encoding="utf-8")


def copy(src: str, rel: str) -> None:
    p = HERE / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(TMP / src, p)


for src, rel in [
    ("zenodo_22125381.json", "inverse_design/zenodo_record_22125381.json"),
    ("danxiangnew.csv", "inverse_design/danxiangnew.csv"),
    ("inverse_design.py", "inverse_design/original_author_script.py"),
    ("crossref_79592.json", "inverse_design/crossref_79592.json"),
    ("RoboWild_README.md", "robowild/OFFICIAL_README.md"),
    ("RoboWild_LICENSE", "robowild/LICENSE"),
    ("RoboWild_NOTICE", "robowild/NOTICE"),
    ("robowild_api.json", "robowild/hf_api_40a24c8f.json"),
    ("dexsuite_hf_catalog.json", "dexsuite/hf_catalog_snapshot.json"),
    ("dexsuite_reach_info.json", "dexsuite/reach_franka_robotiq_info.json"),
    ("gearbox_v1_datacite.json", "gearbox/datacite_v1.json"),
    ("gearbox_v2_datacite.json", "gearbox/datacite_v2.json"),
    ("crossref_machines1060.json", "gearbox/crossref_machines1060.json"),
    ("zenodo_22972999.json", "tactile/zenodo_record_22972999.json"),
    ("tactile_DATASET_README.md", "tactile/OFFICIAL_DATASET_README.md"),
    ("Piezo_Decoupling_code_v1.0.zip", "tactile/Piezo_Decoupling_code_v1.0.zip"),
    ("tactile_raw.zip", "tactile/raw.zip"),
    ("crossref_aek1093.json", "tactile/crossref_aek1093.json"),
]:
    copy(src, rel)


write_text("inverse_design/extract_representative_subset.py", r'''#!/usr/bin/env python3
"""Make a deterministic 200-row coverage subset from the official 6,839-row CSV."""
import csv
from pathlib import Path

src = Path(__file__).with_name("danxiangnew.csv")
out = Path(__file__).with_name("representative_unique_200.csv")
rows = []
seen = set()
with src.open(encoding="utf-8-sig", newline="") as f:
    for raw in csv.reader(f):
        if len(raw) != 49:
            raise SystemExit(f"expected 49 fields, got {len(raw)}")
        key = tuple(raw[1:])  # leading column is a constant zero; author script implicitly treats it as the index
        if key not in seen:
            seen.add(key)
            rows.append(raw)
rows.sort(key=lambda r: (sum(float(x) > 0.5 for x in r[22:49]), tuple(map(float, r[1:]))))
pick = [round(i * (len(rows) - 1) / 199) for i in range(200)]
header = ["constant_zero"] + [f"stress_{i}" for i in range(1, 22)] + [f"voxel_{i}" for i in range(1, 28)]
with out.open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(header + ["hard_voxel_count"])
    for i in pick:
        r = rows[i]
        w.writerow(r + [sum(float(x) > 0.5 for x in r[22:49])])
print(f"raw_rows=6839 unique_rows={len(rows)} subset_rows={len(pick)}")
''')

write_text("inverse_design/AUDIT.md", '''# 多材料逆向设计数据与代码审计

- 正式论文：Nature Communications，2026-11-30，DOI `10.1038/s41467-026-79592-5`；首次公开是 Research Square v1（2026-02-20，`10.21203/rs.3.rs-8760116/v1`）。
- 数据：Zenodo v1，2026-08-27，DOI `10.5281/zenodo.22125381`，CC BY 4.0。完整两个文件均保存。
- 平台 MD5：CSV `4f71184e2dff2146c0dea4104ef2293e`；Python `f5e9a562f3f7b60afc9ba2a09a63aaee`。

## 实际 AI 证据

论文以 3×3×3 二相体素和 FEA 曲线训练 forward surrogate 与 inverse generator；报告 forward `R²=0.9874`、inverse `R²=0.9707`，HCC 两案例 NRMSE `0.03150/0.04655`，并做 PLA/TPU FDM 与 Instron 压缩展示。

## 实际文件复核与不可隐藏的差异

1. 论文声称 8,000 个唯一 FEA 样本，方法写 70/30 随机划分，结果又称 2,000 个“new test cases”。官方 CSV 实际为 **6,839 行×49列**，去除 80 个完全重复行后仅 **6,759 个唯一行**。
2. 第1列恒为0；随后为21个应力点和27个体素位。作者脚本用48个列名读取49字段，pandas会把恒0列隐式作为索引。
3. 发布脚本只取 `min(1000, len(data))` 的前1,000行，并以 `validation_split=0.2` 训练 forward model；它不实现论文的8,000样本/2,000测试协议。生成阶段还需要未发布的 `test.csv` 和训练权重。
4. 因此公开工件可核数据和网络结构，但**不能逐字节复现论文主表**。无环境锁、seed、训练权重；物理验证未披露重复试件数/误差条，UAV护罩是设计/仿真展示。

`representative_unique_200.csv` 从去重后数据按硬相体素数排序并等距抽取；脚本可重建。
''')

write_text("robowild/AUDIT.md", '''# RoboWild 固定快照审计

- 官方 Hugging Face 数据固定 revision：`40a24c8f22fe567da47de49a8cddba7c51ae5560`；createdAt `2026-11-20T15:20:32Z`，lastModified `2026-11-22T16:53:03Z`。
- API：14,012 files，`usedStorage=12,946,969,041` bytes；网页显示逻辑总量18.5 GB。非 gated。
- 数据卡及仓库主许可 Apache-2.0；`objects/`、`robots/`、`materials/` 的第三方资产保留各自上游许可。只再分发 README/LICENSE/NOTICE/API库存，不镜像第三方USD资产。
- 官方报告 `RoboWild.pdf` 在固定快照的本地核验 SHA-256：`1d9c1886f3f9240cb0cf9090142871abc669e0be8f83b9a39fb4b2fcc5cb66b8`；报告页眉日期2026-11-21，无 DOI/arXiv。

## AI 实验与评估单位

341 task instances来自239 unique setups：205只在Dexmate，34个setup在四种embodiment复用，故341不是341个独立任务定义。每个模型×reasoning setting×task只跑一次，无seed/CI；计分先对34个跨形态setup各自四次二值结果求均值，再与205个Dexmate setup按239个setup等权。

RGB ReAct最高：Fable 5.2 13.28%、GPT-6 Astra 11.61%、Gemini 4 Carbon 10.56%、Opus 5.5 6.49%、GPT-6.1 Sol 4.60%。Opus harness消融（239 Dexmate setup）：ReAct RGB 6.28%，+depth 6.69%，Claude Code RGB 12.13%，+depth 14.64%。所有G1共享任务均0成功。

限制：公开task/evaluator、无隐藏test；同场景/对象相关且每设置单次运行；仅Isaac Lab仿真，无真机。公开后继续调参会污染基准。
''')

write_text("dexsuite/AUDIT.md", '''# DexSuite 数据与基准审计

官方文档给出4,700个成功episode、20 Hz、16个task–embodiment pair：700 human teleoperation、1,200 scripted expert、2,800 machine-generated successful rollouts。`hf_catalog_snapshot.json`固定了2026-12-04可见的DexSuite组织38个仓库及各自SHA；其中官方基准文档列出的34个数据仓库构成4,700条发布，另外4个组织仓库不擅自计入主规模。

## AI实验

BC-G、BC-GMM、BC-T、Diffusion Policy、ACT，状态/图像共六列。先按训练期50-episode rollout选checkpoint，再以3个新seed×50 episodes复评。state-Diffusion：Reach夹爪100±0%、Allegro 97±1%；Stack 16±2%/9±5%；Rack Mug 82±2%；Toast Bread所有baseline为0。作者指出ACT训练期最优比新seed复评平均乐观7个百分点。

## 数据与许可边界

- 官方数据子仓库卡为Apache-2.0，框架代码MIT；机器人、手、物体资产保留上游许可，PartNet-Mobility资产含非商业研究/教育约束，不能把整套资产写成MIT。
- 2,800条machine-generated只保留成功rollout，存在成功选择偏差。
- 新seed只检验同一Genesis模拟器/同任务定义的rollout随机性，不证明跨仿真器或真机泛化。
- 代表性`reach_franka_robotiq`固定SHA `9b89fac…`，官方meta实际为51 episodes/2,536 frames，而论文/文档汇总写每人类pair 50；应保留这一1条差异。
''')

write_text("gearbox/AUDIT.md", '''# Gearbox v1 与两篇新实验的版本审计

- 实验版本：Mendeley v1，2024-03-20，DOI `10.17632/p92gj2732w.1`，CC BY 4.0，约6.89 GB，240个60秒CSV、12.8 kHz、8列（key-phase、torque、6轴振动）。
- 当前v2：2024-04-09，DOI `10.17632/p92gj2732w.2`，约6.44 GB。两篇2026实验均明确引用v1，成绩不得迁移到v2。
- 大包仅保留官方入口和DataCite元数据，不镜像。

CGSA（arXiv:2608.21302v1，2026-08-21）先在raw signal层划分互斥offline train/online test，再做1024点、步长16的窗口，避免同窗跨集合；Gearbox总体准确率0.918±0.037。窗口仍98.4375%重叠，独立单位是物理record/工况而不是窗口。

Machines论文（2026-09-17，DOI `10.3390/machines14091060`）用DeepSVDD+RB-HCW+SBQA，与MCD/IForest/LOF/OCSVM/VAE/AE比较；四故障×两载荷宏平均TPR 93.31%、ACC 92.58%、F1 94.02%。每个load只有一条healthy record，同一记录同时用于健康趋势、DeepSVDD训练、92分位阈值和健康侧TN，ACC/F1存在健康窗口再用风险；故障record才是独立测试。无代码发布，未验证跨load迁移或fault-onset/报警延迟。
''')

write_text("tactile/AUDIT.md", '''# 硬件编码多模态人工感知数据审计

- 论文在线日：2026-11-25；Science Advances期号日2026-11-27；DOI `10.1126/sciadv.aek1093`。不把12月校方新闻日作为首发。
- Zenodo v1：2026-09-26，DOI `10.5281/zenodo.22972999`，CC BY 4.0，共69.7 MB。本批完整保存6.8 MB `raw.zip`、官方README和64 kB代码快照。
- `raw.zip`平台MD5 `bf60da1166dfbc0117eb8a8600cb37ae`，本批SHA-256 `8d168b12b9bd96751428d0daed85d8c8aca1905eabef6ce4112acaa971fbdedf`；压缩包内2,563 entries（2,550 files）、21,283,584 uncompressed bytes。

主分类为8类×3独立device×10日期×每组合10 trials=2,400条；按日期10-fold，每折1天test、1天validation、8天train。三通道CWT(96×256)准确率95.46%，单混合通道71.83%。另有150条motorized external test和90条contact-position test，不参与训练/验证/调参。

日期完全隔离，但三个device均跨train/val/test，不是device-held-out；对象/装置重复。独立motorized/contact-position测试提供更强条件变化证据。采样约50 Hz，传感器幅值为arbitrary units。Zenodo只明确数据CC BY；代码快照内若无独立LICENSE，不把数据许可扩写为代码许可。
''')

write_text("mfgnet_closed_loop/AUDIT.md", '''# MFGNet-Gear 新闭环激光检查论文补证

新论文 arXiv:2611.40080v1 实际首发2026-11-29；文中“submitted to NAMRC 55, 2027”是未来会议期次，不是发布日期。数据仍为已交付D53：MFGNet-Gear DOI `10.7302/qrdj-n812`（24,000实例、CC BY 4.0）。本研究只使用T30ID30的299个mesh（99正常、100磨损、100破损），不是全24,000件。

条件VAE+图消息传递模型从部分扫描生成完整缺陷场，闭环规划下一条连续激光sweep；三类正确率均至少96%。broken gear平均约16 s，information-gain约22 s，固定扫描约41–47 s。

每类60%/15%/25%按mesh实例划分；validation/test又从每个mesh的两个转台起始角重复检查，因此50次test inspection/类对应约25个独立mesh/类。仅单一合成齿轮设计和理想UR5e/激光传感器，无反射/配准误差，不是真实机器人实验。无独立代码发布，复现需按正文重建。
''')

readme = '''# 2026-12-04 16:14（上海）并行增量

本轮由机械、机器人、机电一体化、智能制造、数据发布审计和交叉复核六个独立任务并行发现；GitHub/本地资料仅用于核重与交付。主流程重新核对官方全文、出版元数据、Zenodo/Mendeley/Hugging Face固定入口。

## 主清单变化

| ID | 方向 | 变化 | 关键边界 |
|---|---|---|---|
| D206/P195 | 机械 | 多材料3×3×3体素逆向设计 | 论文称8,000 unique；公开CSV仅6,839行/6,759 unique，发布脚本只训练前1,000且缺test.csv/权重 |
| D207/P196 | 机器人 | RoboWild 38场景、341 task instances | 独立setup为239；每模型设置每task只跑一次，无CI；仅仿真 |
| D208/P197 | 机器人 | DexSuite 4,700成功episodes | 3新seed×50复评；机器生成数据只留成功rollout，存在选择偏差 |
| D209/P198 + P88补链 | 机电 | Gearbox v1与两篇2026实验 | v1/v2严格分开；CGSA raw-level split较安全，但98.44%重叠窗；异常检测健康record被重复使用 |
| D210/P199 | 机电/机器人触觉 | 2,400条日期隔离人工感知实验 | 日期隔离但device跨fold；另有150+90条独立条件测试 |
| P200→D53 | 智能制造 | MFGNet-Gear闭环激光检查补证 | 2027是会议期次；50次test inspection/类约为25个独立mesh×2角度 |

核心现为203个数据集和200条研究记录。

## 实际保存与校验

- D206：完整2.0 MB CSV和13.8 kB作者脚本；另生成200行去重覆盖子集。平台MD5均通过。
- D207：固定HF元数据、README、LICENSE、NOTICE；不镜像18.5 GB及第三方USD资产。官方PDF只记录核验SHA，不入Git。
- D208：38仓库组织快照与一个固定代表meta；官方基准的4,700条只对应文档列出的34个发布仓库。
- D209：6.89 GB v1及6.44 GB v2只保留官方入口与版本元数据。
- D210：完整6.8 MB原始ZIP、官方README和64 kB代码快照；原始ZIP内2,563 entries（2,550 files）。
- D53：沿用此前已经交付的合法代表子集；新论文只新增P200，不重复数据。

## 暂缓/排除

详见 `candidate_review.csv`。重点包括：LocoMan、DexUnison、HuGEM和SAGE-LabBench尚无实际可访问且有许可的数据包；Crashtral 55k训练语料/权重尚未发布；VirtualRoboBench许可字段缺失；2026-12-04两篇制造论文原始数据明确不可共享或仅可索取；PCB-EDL-9350声称公开但无法定位版本/许可；UPATRAS虽开放，但当前公开证据不足以重建论文learning/inspection清单和精确数值表，本轮不降门槛。
'''
write_text("README.md", readme)

dataset_rows = [
    ["D206","机械","Multi-material anisotropic inverse-design FEA dataset v1","https://doi.org/10.5281/zenodo.22125381","10.5281/zenodo.22125381","Zenodo v1", "2026-08-27","2026-08-27","2026-12-04","3×3×3二相体素的FEA应力曲线与材料布局","6839 / 6759","CSV rows / unique rows；49字段含恒0首列、21应力点、27体素","CC BY 4.0","P195","2026-02预印本、2026-08数据、2026-11正式论文分列","两个官方文件完整保存；200行去重覆盖子集可由脚本重建","updates/2026-12-04/1614-parallel/inverse_design/","论文称8000 unique且70/30，结果称2000 new test；公开CSV只有6839行/6759 unique。物理重复数未披露。","forward surrogate、inverse generator、HCC约束","论文forward R² .9874、inverse R² .9707；发布脚本仅前1000行+20% validation且缺test.csv/权重，不能复现主表。","出版全文、Zenodo记录、完整文件和发布脚本逐行审计","https://doi.org/10.1038/s41467-026-79592-5"],
    ["D207","机器人","RoboWild simulated robot-use benchmark","https://huggingface.co/datasets/xlangai/RoboWild/tree/40a24c8f22fe567da47de49a8cddba7c51ae5560","","HF fixed revision 40a24c8f22fe567da47de49a8cddba7c51ae5560","2026-11-20","2026-11-22","2026-12-04","38个Isaac Lab场景、4480对象、四种机器人形态及60+交互行为","341 / 239 / 14012","task instances / unique setups / files；网页18.5GB，API usedStorage 12946969041 bytes","Apache-2.0主仓库；第三方objects/robots/materials保留上游许可","P196","官方报告与固定资产快照","18.5GB留官方入口；保存固定API、README、LICENSE、NOTICE，不镜像第三方资产","updates/2026-12-04/1614-parallel/robowild/","205 Dexmate-only setup+34跨四形态setup；每模型设置每task仅一次，无seed/CI；公开evaluator、同场景相关、仅仿真。","五个frontier VLM RGB ReAct；Opus harness消融","239-setup等权：Fable 13.28%、Astra 11.61%；Opus ReAct RGB 6.28%到Claude Code+depth 14.64%。","官方报告全文、HF固定API/许可/NOTICE","https://huggingface.co/datasets/xlangai/RoboWild/blob/40a24c8f22fe567da47de49a8cddba7c51ae5560/RoboWild.pdf"],
    ["D208","机器人","DexSuite manipulation datasets","https://dexsuite.readthedocs.io/en/latest/data/index.html","","34 official benchmark dataset repositories with per-repo fixed SHA in batch snapshot","2026-06-08","2026-11-12","2026-12-04","Genesis仿真中16个任务-形态组合的成功演示与策略rollout","4700","successful episodes at 20Hz；700 human、1200 scripted、2800 machine-generated","数据子仓库Apache-2.0；框架MIT；第三方机器人/物体资产按各自许可","P197","论文、官方数据文档和基准协议","完整媒体留官方HF；保存组织API快照、固定SHA目录与代表meta","updates/2026-12-04/1614-parallel/dexsuite/","machine-generated只保留成功rollout；同仿真器/任务，不能证明跨仿真器或真机。代表reach仓库实际51 episodes而汇总写每pair 50。","BC-G、BC-GMM、BC-T、Diffusion Policy、ACT；state/image","3新seed×50 episodes；state-Diffusion Reach 100±0/97±1，Stack 16±2/9±5，Rack Mug 82±2，Toast Bread全0。","arXiv全文、官方ReadTheDocs、HF数据卡与固定API","https://arxiv.org/abs/2610.37799v1"],
    ["D209","机电一体化","Multi-mode Fault Diagnosis Datasets of Gearbox Under Variable Working Conditions v1","https://data.mendeley.com/datasets/p92gj2732w/1","10.17632/p92gj2732w.1","Mendeley v1 experiment version；v2 10.17632/p92gj2732w.2 separately recorded but not substituted","2024-03-20","2024-03-20","2026-12-04","真实齿轮箱台架在变速/变载下的健康、齿轮/轴承单复合故障多通道振动","240 / 6.89","60-second CSV records / GB；12.8kHz，8列","CC BY 4.0","P88|P198","2024旧v1数据配2026 CGSA与Machines论文；v2不承接成绩","大包留Mendeley官方入口；保存v1/v2 DataCite版本元数据","updates/2026-12-04/1614-parallel/gearbox/","CGSA先raw级互斥分割再滑窗，但1024/step16重叠98.4375%；单台架人工故障。Machines每load一条healthy record兼作拟合/训练/阈值/TN。","CGSA在线适配；DeepSVDD+RB-HCW+SBQA及六种异常检测基线","CGSA Gearbox .918±.037；Machines宏平均TPR 93.31%、ACC 92.58%、F1 94.02%，健康侧再用风险单列。","Mendeley v1/v2、arXiv全文、MDPI全文","https://www.mdpi.com/2075-1702/14/9/1060"],
    ["D210","机电一体化","Hardware-encoded multimodal sensing and artificial perception dataset v1","https://doi.org/10.5281/zenodo.22972999","10.5281/zenodo.22972999","Zenodo v1","2026-09-26","2026-09-26","2026-12-04","三独立器件、十测量日的多模态柔性传感器原始测量和CWT张量","2400 + 150 + 90","main trials + motorized external tests + contact-position tests；约50Hz、arbitrary units","CC BY 4.0（数据）；代码快照许可不从数据许可推断","P199","2026-09数据配2026-11 Science Advances论文","完整6.8MB raw.zip、README和64kB代码快照；处理张量保留官方入口","updates/2026-12-04/1614-parallel/tactile/","按日期10-fold隔离，但三个device均跨fold；不是device-held-out。同一对象/装置重复；150+90外部条件测试未参与调参。","CWT 96×256多通道深度分类网络","8类：三通道95.46% vs 单混合通道71.83%；主集按1日test+1日val+8日train轮换。","Science Advances/机构题录、Zenodo完整raw与代码快照","https://doi.org/10.1126/sciadv.aek1093"],
]

paper_rows = [
    ["P195","机械","Deep learning-driven inverse design of multi-material structures with tailored anisotropic mechanical responses","Chen, Zhengda and Zha, Xiangjun and Yang, Haocheng and Chen, Lin and Li, Xianglei and Qi, Qingyi and Huang, Jigang","Nature Communications","journal","2026-02-20","Research Square v1 first public","2026-11-30 Nature online","10.1038/s41467-026-79592-5","D206","https://doi.org/10.1038/s41467-026-79592-5","https://www.nature.com/articles/s41467-026-79592-5","https://assets-eu.researchsquare.com/files/rs-8760116/v1/9b9a6f1b-9db2-437b-b96a-eae215b3c349.pdf","用forward surrogate约束inverse generator生成匹配目标应力曲线的二相体素，并以HCC控制材料比例。","公开CSV规模/唯一性与论文8000不符；发布脚本只用1000行且缺test.csv/权重。物理重复数与误差条未披露。"],
    ["P196","机器人","RoboWild: Can Frontier Models Generalize to Robot Use in the Wild?","XLANG Lab","XLANG Lab technical report","technical report","2026-11-21","report date","2026-11-22 HF data last modified","HF:RoboWild@40a24c8f","D207","https://robowild.xlang.ai","https://huggingface.co/datasets/xlangai/RoboWild","https://huggingface.co/datasets/xlangai/RoboWild/blob/40a24c8f22fe567da47de49a8cddba7c51ae5560/RoboWild.pdf","以统一RGB ReAct控制层比较五种VLM，并对深度与coding harness做消融。","每task/config一次、公开测试、无方差；341实例仅239独立setup；仅仿真且所有G1共享任务失败。"],
    ["P197","机器人","DexSuite: An All-in-One Framework for Dexterous Manipulation Across Arms, Hands, and Tasks","Houssaini, Anas and He, Hugo and Shi, Junming and Abyaneh, Amin and Chahine, Ricardo and Wen, Shuo and Danesh, Mohamad H. and Frechette, Charles-Etienne and Sosa Guzman, Mariana and Desrochers, Mathias and Houssaini, Rayan and Landa, Adam and Soulie, Theophile and Morissette, Charlotte and Tims, Annie and Russi, Martino and Lussier, Jonathan and Dudek, Gregory and Precup, Doina and Urain, Julen and Lin, Hsiu-Chin and Meger, David","arXiv","preprint","2026-10-27","arXiv v1 first submission","","arXiv:2610.37799v1","D208","https://arxiv.org/abs/2610.37799v1","https://dexsuite.readthedocs.io/en/latest/data/benchmark.html","https://arxiv.org/pdf/2610.37799v1","在16个task-embodiment pair上统一比较五类模仿学习算法和状态/图像输入，并以新seed复评选中checkpoint。","数据只含成功rollout；同Genesis模拟器/任务。第三方资产许可不能由数据Apache或代码MIT覆盖。"],
    ["P198","机电一体化","Semi-Supervised Gearbox Anomaly Detection Under Variable Operating Conditions","Shao, Yubo and Chang, Huibo and Yang, Lingyun and Li, Wei","Machines","journal","2026-09-17","publisher online","","10.3390/machines14091060","D209","https://doi.org/10.3390/machines14091060","https://www.mdpi.com/2075-1702/14/9/1060","https://www.mdpi.com/2075-1702/14/9/1060/pdf","将速度趋势残差、机理残差、RB-HCW与DeepSVDD融合，并以SBQA确认持续异常。","同一healthy record用于趋势、训练、阈值和健康TN；窗口重叠且无跨load、fault onset或报警延迟验证。无代码。"],
    ["P199","机电一体化","Hardware-encoded modality separation for multimodal sensing and artificial perception","Kim, Wooseok and Kim, Bosung and Kim, Dae Han and Liu, Pei and Kim, Doyoung and Lee, Hee Kyu and Park, Sang Uk and Joo, Janghoon and Lee, Byeong Woon and Lee, Se Gi and Kim, Bogeun and Lim, Jaejun and Choi, Changsoon and Kim, Jong-Woong and Lee, Geumbee and Yoo, Jae-Young and Kim, Sejin and Kang, Joohoon and Avila, Raudel and Kim, Jong Uk and Won, Sang Min","Science Advances","journal","2026-11-25","online article date","2026-11-27 issue date","10.1126/sciadv.aek1093","D210","https://doi.org/10.1126/sciadv.aek1093","https://pmc.ncbi.nlm.nih.gov/articles/PMC13801650/","https://www.science.org/doi/pdf/10.1126/sciadv.aek1093","以硬件分离应变/温度通道，再将CWT张量送入深度网络做八类物体人工感知。","日期隔离但设备未留出；同对象/装置重复。外部运动与接触位置测试规模较小。"],
    ["P200","智能制造","Closed-loop sweep planning for robotic 3D laser inspection with a generative defect model","Cao, Yue and Mei, Ruo-Syuan and Yang, Yujing and Abell, Jeffrey A. and Shao, Chenhui","arXiv","preprint","2026-11-29","arXiv v1 first submission","2027 NAMRC 55 is future venue issue, not publication date","arXiv:2611.40080v1","D53","https://arxiv.org/abs/2611.40080v1","https://arxiv.org/html/2611.40080v1","https://arxiv.org/pdf/2611.40080v1","以条件VAE和图消息传递模型补全部分扫描缺陷场，闭环选择连续laser sweep并校准停止。","仅T30ID30的299个合成mesh；每test mesh两个起始角，50 inspection约25独立mesh/类。无反射/配准误差、无实机、无代码。"],
]

candidate_rows = [
    ["candidate","domain","decision","reason","source"],
    ["Multi-material inverse design","机械","accepted D206/P195","论文与开放CSV/脚本闭合，但公开工件暴露6839/6759与8000、脚本1000行与论文协议的实质差异","https://doi.org/10.1038/s41467-026-79592-5 | https://doi.org/10.5281/zenodo.22125381"],
    ["RoboWild","机器人","accepted D207/P196","固定数据/报告/许可齐全；按239独立setup计数并保留单次运行限制","https://huggingface.co/datasets/xlangai/RoboWild"],
    ["DexSuite","机器人","accepted D208/P197","4700成功episode与3×50新seed复评可核；成功选择偏差和资产许可分层保留","https://dexsuite.readthedocs.io/en/latest/data/index.html"],
    ["Gearbox v1 + CGSA/Machines","机电一体化","accepted D209/P198 and update P88","只绑定论文实际使用v1，不将v2替换；两种泄漏边界分别记录","https://data.mendeley.com/datasets/p92gj2732w/1 | https://doi.org/10.3390/machines14091060"],
    ["Hardware-encoded multimodal sensing","机电一体化","accepted D210/P199","小型raw完整保存；日期隔离、device跨fold与两个独立条件测试均可核","https://doi.org/10.5281/zenodo.22972999 | https://doi.org/10.1126/sciadv.aek1093"],
    ["MFGNet closed-loop laser inspection","智能制造","accepted P200 linked to existing D53","旧数据配新论文；未来会议期次不当发布日期，重复转角不当独立mesh","https://arxiv.org/abs/2611.40080"],
    ["UPATRAS rotating machinery","机电一体化","defer","数据开放但本轮未从公开全文还原精确learning/inspection文件清单与主数值表；不以ROC概述降门槛","https://data.mendeley.com/datasets/42v3s74gf9/1 | https://doi.org/10.1016/j.ymssp.2025.113204"],
    ["APC/SPC semiconductor v2","智能制造","defer","2025论文只验证v1；v2新增物理变量与元数据，成绩不能迁移，需新复验","https://zenodo.org/records/23442538 | https://doi.org/10.3233/FAIA251482"],
    ["Generative high-fidelity microstructures","机械","defer","25组EBSD/拉伸原始数据未完整公开，代码许可不明确","https://doi.org/10.1038/s41467-026-78118-3"],
    ["LocoMan / DexUnison","机器人","defer","实验强但数据/代码当前未实际发布或coming soon","https://arxiv.org/abs/2612.01678v2 | https://arxiv.org/abs/2612.03165v1"],
    ["SAGE-LabBench / HuGEM / Crashtral","机器人/机械","defer","演示或训练语料/权重尚未公开，不能把will release当当前入口","https://arxiv.org/abs/2612.01851 | https://arxiv.org/abs/2612.05026 | https://arxiv.org/abs/2612.04257"],
    ["VirtualRoboBench","机器人","defer","数据存在但许可字段缺失且同名数据易混淆","https://arxiv.org/abs/2611.41460"],
    ["2026-12-04 manufacturing papers","智能制造","exclude/defer","DenseNet/XGBoost论文明确无权共享数据；人工复眼数据仅可索取；PCB-EDL-9350未定位实际版本/许可","https://doi.org/10.1007/s10845-026-03030-y | https://doi.org/10.1038/s41378-026-01472-1 | https://doi.org/10.1007/s42452-026-09983-2"],
]

def write_csv(path: Path, header: list[str], rows: list[list[str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


with (ROOT / "datasets.csv").open(encoding="utf-8", newline="") as f:
    dr = csv.reader(f); dhead = next(dr); old_d = list(dr)
with (ROOT / "papers" / "papers.csv").open(encoding="utf-8", newline="") as f:
    pr = csv.reader(f); phead = next(pr); old_p = list(pr)
assert len(dhead) == 22 and all(len(r) == 22 for r in dataset_rows)
assert len(phead) == 16 and all(len(r) == 16 for r in paper_rows)
assert not ({r[0] for r in old_d} & {r[0] for r in dataset_rows})
assert not ({r[0] for r in old_p} & {r[0] for r in paper_rows})
for r in old_p:
    if r[0] == "P88":
        r[10] = "D97|D209"
        r[15] = r[15].rstrip("。") + "；本批补链论文同样使用的Gearbox v1 D209，Motor与Gearbox成绩不互相迁移。"
write_csv(ROOT / "datasets.csv", dhead, old_d + dataset_rows)
write_csv(ROOT / "papers" / "papers.csv", phead, old_p + paper_rows)
write_csv(HERE / "datasets_added.csv", dhead, dataset_rows)
write_csv(HERE / "papers_added.csv", phead, paper_rows)
with (HERE / "candidate_review.csv").open("w", encoding="utf-8", newline="") as f:
    csv.writer(f).writerows(candidate_rows)

core = ROOT / "README.md"
txt = core.read_text(encoding="utf-8")
old = "**核心清单含 198 个数据集，文献表含 194 条研究记录。**"
assert old in txt
txt = txt.replace(old, "**核心清单含 203 个数据集，文献表含 200 条研究记录。**", 1)
anchor = "最新增量：[12 月 4 日 14:58"
assert anchor in txt
txt = txt.replace(anchor, "最新增量：[12 月 4 日 16:14 五项数据、RoboWild、DexSuite、Gearbox补链、触觉数据与MFGNet新实验](updates/2026-12-04/1614-parallel/)。\n\n上一轮：[12 月 4 日 14:58", 1)
core.write_text(txt, encoding="utf-8")

notes = ROOT / "papers" / "reading_notes_zh.md"
with notes.open("a", encoding="utf-8") as f:
    f.write("\n\n## 2026-12-04 16:14 上海增量\n\n")
    for p in paper_rows:
        f.write(f"### {p[0]} · {p[2]}\n\n{p[6]} · {p[7]} · [入口]({p[11]}) · 数据 `{p[10]}`\n\n{p[14]} {p[15]}\n\n")

bib = ROOT / "papers" / "references.bib"
with bib.open("a", encoding="utf-8") as f:
    f.write(r'''

@article{chen2026multimaterial_inverse,
  title={Deep learning-driven inverse design of multi-material structures with tailored anisotropic mechanical responses},
  author={Chen, Zhengda and Zha, Xiangjun and Yang, Haocheng and Chen, Lin and Li, Xianglei and Qi, Qingyi and Huang, Jigang},
  journal={Nature Communications}, year={2026}, doi={10.1038/s41467-026-79592-5}
}
@techreport{xlang2026robowild, title={RoboWild: Can Frontier Models Generalize to Robot Use in the Wild?}, author={{XLANG Lab}}, year={2026}, url={https://robowild.xlang.ai}}
@misc{houssaini2026dexsuite, title={DexSuite: An All-in-One Framework for Dexterous Manipulation Across Arms, Hands, and Tasks}, author={Houssaini, Anas and others}, year={2026}, eprint={2610.37799}, archivePrefix={arXiv}}
@article{shao2026gearbox_anomaly, title={Semi-Supervised Gearbox Anomaly Detection Under Variable Operating Conditions}, author={Shao, Yubo and Chang, Huibo and Yang, Lingyun and Li, Wei}, journal={Machines}, year={2026}, doi={10.3390/machines14091060}}
@article{kim2026hardware_encoded, title={Hardware-encoded modality separation for multimodal sensing and artificial perception}, author={Kim, Wooseok and others}, journal={Science Advances}, year={2026}, doi={10.1126/sciadv.aek1093}}
@misc{cao2026closed_loop_sweep, title={Closed-loop sweep planning for robotic 3D laser inspection with a generative defect model}, author={Cao, Yue and Mei, Ruo-Syuan and Yang, Yujing and Abell, Jeffrey A. and Shao, Chenhui}, year={2026}, eprint={2611.40080}, archivePrefix={arXiv}}
''')

print("prepared 5 datasets, 6 papers, and P88 linkage correction")
