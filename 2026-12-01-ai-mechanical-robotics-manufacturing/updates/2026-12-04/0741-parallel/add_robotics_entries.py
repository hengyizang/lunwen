#!/usr/bin/env python3
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BATCH = Path(__file__).resolve().parent


def read(path):
    with path.open(newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return list(r), r.fieldnames


def write(path, fields, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\r\n")
        w.writeheader(); w.writerows(rows)


ds_path = ROOT / "datasets.csv"
ps_path = ROOT / "papers/papers.csv"
ds, dsf = read(ds_path); ps, psf = read(ps_path)
assert len(ds) == 153 and len(ps) == 154
assert not ({"D161", "D162"} & {r["dataset_id"] for r in ds})
assert not ({"P155", "P156"} & {r["paper_id"] for r in ps})

d161 = {
    "dataset_id":"D161","domain_zh":"机器人","dataset_title":"HapticWAM Teleoperation, Rig Episodes and Per-Trial Evidence",
    "official_url":"https://huggingface.co/datasets/armteam/hapticwam-teleop-dataset","doi":"",
    "version_or_revision":"teleop 50ee4af29e437b6be5e9dbba37ecf23f468ec280；rig 3f295c0a812b9b48954ba2233d5b712016df7fd1；evidence 8effdb8764708cdc04581d5cabe9c50e5add39f1",
    "first_release_date":"2026-09-19","version_release_date":"2026-09-22","repository_snapshot_date":"2026-12-04",
    "data_origin_zh":"UR3+Robotiq 2F-85、双DM-Tac W2L与RealSense D435的三类接触丰富拣放示教、策略rollout和逐试验证据",
    "count":"855 / 1115 / 1161","unit_zh":"论文episodes / public all.jsonl episodes / public all_r2.jsonl episodes；公开训练仓103105202075 bytes，真机轨迹API usedStorage 38341445624 bytes",
    "dataset_license":"CC BY 4.0","paper_id":"P155",
    "relationship_zh":"论文三任务855 episodes与2026-09公开扩展仓1,115/1,161 views分开；公开manifest不能逐条复原论文split",
    "access_zh":"训练语料、真机轨迹、逐试验证据公开；本批完整提取15文件/1915698 bytes的evidence并保存manifests_v6、index和统计，不镜像103GB/38GB主体",
    "included_directory":"updates/2026-12-04/0741-parallel/hapticwam/",
    "scope_note_zh":"论文855=761 train/94 val；validation仅nominal且不进训练。学生另加99早期rollout。固定公开all为991/124、all_r2为1037/124，均无session交叉；数据卡把1115误写成1037/78。必须按session/episode去重，不能混写三个口径。",
    "ai_model_zh":"HapticWAM tactile teacher；Haptic-Imagination Distillation student；pi0.5与Diffusion Policy基线",
    "tested_protocol_or_result_zh":"三项真实机任务：student 41/50=82% pooled、每任务均值77%，teacher 30/50=60% pooled；student waffles/carton/egg为95/85/50%。94条held-out validation；接触帧clamp使共享30 starts成功从21降至4。",
    "evidence_type_zh":"arXiv全文+三个作者HF固定revision/API+公开manifest逐条解析+CC BY原始逐试验证据实际提取",
    "ai_evidence_url":"https://arxiv.org/abs/2609.23888",
}
d162 = {
    "dataset_id":"D162","domain_zh":"机器人","dataset_title":"EpicWorldModel Planning Datasets and Checkpoints",
    "official_url":"https://huggingface.co/datasets/pci-lab/epic-world-model","doi":"",
    "version_or_revision":"data 6dc8bc8368ab64e522767165dc67fe9234e26e68；weights 300b5a283bafea035b99b7d10bb038bf8b68c7c3",
    "first_release_date":"2026-12-03","version_release_date":"2026-12-03","repository_snapshot_date":"2026-12-04",
    "data_origin_zh":"Visual PointMaze、CarRacing和LabMaze的像素、动作、本体状态与episode offset；部分环境附state/reward/termination/variation/goal",
    "count":"59400","unit_zh":"episodes；5249853 steps、7 HDF5、17084850384 bytes；另12 checkpoints/934459532 bytes",
    "dataset_license":"Apache-2.0","paper_id":"P156",
    "relationship_zh":"2026-10论文配2026-12-03首次公开数据与权重；论文时间和数据发布时间分列",
    "access_zh":"公开不设gate；本批实际保存完整LabMaze eval HDF5 1103804 bytes（100 episodes/775 steps）并核对上游LFS SHA-256",
    "included_directory":"updates/2026-12-04/0741-parallel/epic_world_model/",
    "scope_note_zh":"PointMaze 2000/200、CarRacing 2000/100；LabMaze 50000 train/5000 held-out training-distribution/100 default-maze eval。公开卡未给PointMaze/CarRacing精确scene/seed manifest；RoboCasa原始demo不在此仓，且同场景族不同seed不等于layout OOD。",
    "ai_model_zh":"flow-matching/iMeanFlow stochastic JEPA world model + CEM exploration planning；LeWM/DINO-WM对照",
    "tested_protocol_or_result_zh":"PointMaze success iMF 84±3.6%、FM 86±2.6%（LeWM 64.5、DINO-WM 67.8）；CarRacing 30/28%（DINO-WM 24%）；RoboCasa 60 episodes/method，iMF beta0/beta0.1/FM=71.7/80/90%。",
    "evidence_type_zh":"arXiv/NeurIPS作者全文与项目页+HF数据/模型固定revision、七HDF5逐文件LFS规模和12权重配置核验",
    "ai_evidence_url":"https://arxiv.org/abs/2610.05996",
}
p155 = {
    "paper_id":"P155","domain_zh":"机器人","title":"HapticWAM: Distilling Imagined Touch into a World-Action Model without Inference-Time Tactile Sensing",
    "authors_bibtex":"Sannikov, Mikhail and Mikhalchuk, Ilya and Gubernatorov, Konstantin and Kovalev, Petr and Oluwatobi, Ogunwoye Faith and Tsetserukou, Dzmitry",
    "venue":"arXiv","publication_type":"preprint","primary_date":"2026-09-20","date_type_zh":"arXiv v1首次公开","revision_date":"2026-09-20","identifier":"arXiv:2609.23888",
    "dataset_ids":"D161","canonical_url":"https://arxiv.org/abs/2609.23888","publisher_or_fulltext_url":"https://arxiv.org/html/2609.23888","pdf_url":"https://arxiv.org/pdf/2609.23888",
    "method_zh":"以异构触觉teacher生成未来接触状态，并用Haptic-Imagination Distillation把接触未来与动作预测蒸馏给部署时无指尖触觉输入的student；用UR3三项真实机接触任务比较teacher、pi0.5和Diffusion Policy。",
    "limitation_zh":"公开仓扩展manifest与论文855条split不能一一对应；student另用99条rollout，需按session核重。每项试验数量有限，接触clamp先后顺序存在session-order效应，论文也未隔离触觉监督相对纯动作蒸馏的独立增益。",
}
p156 = {
    "paper_id":"P156","domain_zh":"机器人","title":"EpicWorldModel: Exploration-driven Planning with Latent World Models",
    "authors_bibtex":"Feng, Bowen and Ost, Julian and Mei, May and Majumdar, Anirudha and Heide, Felix",
    "venue":"NeurIPS 2026","publication_type":"conference paper","primary_date":"2026-10-05","date_type_zh":"arXiv v1首次公开","revision_date":"2026-10-05","identifier":"10.48550/arXiv.2610.05996",
    "dataset_ids":"D162","canonical_url":"https://arxiv.org/abs/2610.05996","publisher_or_fulltext_url":"https://princeton-computational-imaging.github.io/epic-world-model/","pdf_url":"https://arxiv.org/pdf/2610.05996",
    "method_zh":"用conditional flow matching或iMeanFlow训练随机JEPA潜在世界模型，并以预测方差引导CEM在部分可观测环境中探索和规划；覆盖迷宫、赛车和RoboCasa。",
    "limitation_zh":"公开数据只覆盖PointMaze/CarRacing/LabMaze，AntMaze/Scene和RoboCasa需另取；部分精确scene/seed manifest未发布。RoboCasa checkpoint依赖需另行接受许可的gated DINOv3，且评估是同场景族不同seed而非严格layout OOD。",
}

ds.extend([d161,d162]); ps.extend([p155,p156])
write(ds_path, dsf, ds); write(ps_path, psf, ps)
added_ds, _ = read(BATCH/"datasets_added.csv"); added_ds.extend([d161,d162]); write(BATCH/"datasets_added.csv", dsf, added_ds)
added_ps, _ = read(BATCH/"papers_added.csv"); added_ps.extend([p155,p156]); write(BATCH/"papers_added.csv", psf, added_ps)

reviews, rf = read(BATCH/"candidate_review.csv")
reviews.extend([
    {"candidate":"HapticWAM","decision":"纳入D161/P155（旧漏项）","reason":"真实机teacher/student实验、CC BY训练/评估/逐试验证据完整；论文split与公开扩展manifest分列并实测纠正数据卡错误"},
    {"candidate":"EpicWorldModel","decision":"纳入D162/P156（12月新数据/权重）","reason":"旧论文配12月3日首次公开7个HDF5与12权重；拆分、实验、Apache-2.0和代表原件均可核"},
])
write(BATCH/"candidate_review.csv", rf, reviews)

notes = """

## P155/D161 · HapticWAM：论文split与公开扩展manifest不可混写

HapticWAM以触觉teacher生成未来接触状态，再把接触未来和动作预测蒸馏给部署时不读指尖触觉图像的student。三项UR3真实机任务中student为41/50（82% pooled、每任务均值77%），teacher为30/50；接触帧clamp使共享30 starts的成功从21降到4。

论文数据是三任务855 episodes=761 train/94 validation，validation只来自nominal且不进入训练；student还加入99条早期rollout。公开仓后来扩展：固定manifests_v6的all.jsonl是1,115=991/124，all_r2是1,161=1,037/124，二者train/val session交集为0。数据卡把1,115误写成1,037/78，本批以原始manifest实测纠正，但不声称公开扩展能逐条复原论文855 split。

论文2026-09-20 · [论文](https://arxiv.org/abs/2609.23888) · [数据](https://huggingface.co/datasets/armteam/hapticwam-teleop-dataset) · [原始证据包](../updates/2026-12-04/0741-parallel/hapticwam/)

## P156/D162 · EpicWorldModel：旧论文配12月新数据与权重

EpicWorldModel用flow matching/iMeanFlow训练随机JEPA世界模型并用预测方差引导CEM。公开包含PointMaze、CarRacing、LabMaze共59,400 episodes/5,249,853 steps和12个FM/iMF checkpoints。PointMaze success为iMF 84±3.6%、FM 86±2.6%，CarRacing为30/28%；RoboCasa每方法60 episodes，iMF beta0/beta0.1/FM为71.7/80/90%。

数据首次公开于2026-12-03，不能倒灌为论文日期；论文v1是2026-10-05。公开卡没有PointMaze/CarRacing精确scene/seed manifest，RoboCasa原始demo也不在此仓，且同场景族不同seed不应表述成严格layout OOD。本批保存完整LabMaze 100-episode eval HDF5并核对LFS SHA-256。

论文2026-10-05；数据/权重2026-12-03 · [论文](https://arxiv.org/abs/2610.05996) · [数据](https://huggingface.co/datasets/pci-lab/epic-world-model) · [代表原件](../updates/2026-12-04/0741-parallel/epic_world_model/)
"""
notes_path = ROOT/"papers/reading_notes_zh.md"
notes_path.write_text(notes_path.read_text(encoding="utf-8") + notes, encoding="utf-8")

bib = """

@misc{P155,
  title = {{HapticWAM: Distilling Imagined Touch into a World-Action Model without Inference-Time Tactile Sensing}},
  author = {Sannikov, Mikhail and Mikhalchuk, Ilya and Gubernatorov, Konstantin and Kovalev, Petr and Oluwatobi, Ogunwoye Faith and Tsetserukou, Dzmitry},
  year = {2026}, eprint = {2609.23888}, archivePrefix = {arXiv}, url = {https://arxiv.org/abs/2609.23888}
}

@inproceedings{P156,
  title = {{EpicWorldModel: Exploration-driven Planning with Latent World Models}},
  author = {Feng, Bowen and Ost, Julian and Mei, May and Majumdar, Anirudha and Heide, Felix},
  booktitle = {Advances in Neural Information Processing Systems}, year = {2026}, url = {https://arxiv.org/abs/2610.05996}
}
"""
bib_path=ROOT/"papers/references.bib"; bib_path.write_text(bib_path.read_text(encoding="utf-8")+bib,encoding="utf-8")

readme=ROOT/"README.md"
text=readme.read_text(encoding="utf-8")
text += "\n\n同一07:41批次再补入D161/P155 HapticWAM与D162/P156 EpicWorldModel。D161把论文855=761/94与公开1,115/1,161 manifest严格分开，实测纠正数据卡split错误，并完整提取CC BY逐试验证据；D162把2026-10论文与12月3日首次公开的59,400 episodes和12权重分开，保存完整LabMaze eval原件，同时标明缺精确scene manifest及RoboCasa同场景族风险。\n"
readme.write_text(text,encoding="utf-8")
