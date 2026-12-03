#!/usr/bin/env python3
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BATCH = Path(__file__).resolve().parent
DATASETS = ROOT / "datasets.csv"
PAPERS = ROOT / "papers" / "papers.csv"
NOTES = ROOT / "papers" / "reading_notes_zh.md"
BIB = ROOT / "papers" / "references.bib"
ROOT_README = ROOT / "README.md"

DATASET_FIELDS = [
    "dataset_id", "domain_zh", "dataset_title", "official_url", "doi",
    "version_or_revision", "first_release_date", "version_release_date",
    "repository_snapshot_date", "data_origin_zh", "count", "unit_zh",
    "dataset_license", "paper_id", "relationship_zh", "access_zh",
    "included_directory", "scope_note_zh", "ai_model_zh",
    "tested_protocol_or_result_zh", "evidence_type_zh", "ai_evidence_url",
]
PAPER_FIELDS = [
    "paper_id", "domain_zh", "title", "authors_bibtex", "venue",
    "publication_type", "primary_date", "date_type_zh", "revision_date",
    "identifier", "dataset_ids", "canonical_url", "publisher_or_fulltext_url",
    "pdf_url", "method_zh", "limitation_zh",
]

NEW_DATASETS = [
    {
        "dataset_id": "D158", "domain_zh": "机器人",
        "dataset_title": "HABIT: Human-Aware Behavior and Interaction Training Dataset for Robot Manipulation",
        "official_url": "https://huggingface.co/datasets/configinc/HABIT", "doi": "",
        "version_or_revision": "bae97d251907743f8fb6db7e70c61d361df4dc1e；LeRobot v2.0",
        "first_release_date": "2026-07-01", "version_release_date": "2026-07-01",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "双Franka Research 3在有人共域环境中的真实双臂遥操作示范；5路同步RGB、状态、动作和人/机器人子任务边界",
        "count": "10563", "unit_zh": "episode；5946347帧、164.19小时、60个任务场景、5路相机；HF API存储250134941418 bytes",
        "dataset_license": "CC BY 4.0", "paper_id": "P152",
        "relationship_zh": "论文v1于2026-06-30首发，数据固定快照于07-01公开，NeurIPS camera-ready v2于11-10修订",
        "access_zh": "完整约250GB公开无门禁；本批保存官方README、sample全部7个metadata文件及一条episode的50行等距代表CSV",
        "included_directory": "updates/2026-12-04/0720-parallel/habit/",
        "scope_note_zh": "官方full/sample均只有train split；论文只用六个已见任务语义做实体评估，ID初态固定且同一人执行。OOD衣着与两个未见人体轮廓更有力，但仍是同机器人/同实验室。sample含60条episode、58个唯一高层instruction，不能把instruction数当60个独立任务ID。",
        "ai_model_zh": "π0.5与GR00T N1.6视觉语言动作模型",
        "tested_protocol_or_result_zh": "六任务微调，每个(task,model,condition) 20次真机trial；π0.5在Box Packaging由Robot-only 10%升至HABIT 85%。发布版人脸匿名数据重训π0.5后六任务与原始数据差至多1次trial；另有OOD衣着/人体轮廓评估。",
        "evidence_type_zh": "arXiv v2全文+NeurIPS项目页+HF固定revision/API+CC BY原始metadata与代表序列提取/SHA-256",
        "ai_evidence_url": "https://arxiv.org/abs/2606.31682v2",
    },
    {
        "dataset_id": "D159", "domain_zh": "机器人",
        "dataset_title": "RoboArena Dataset Snapshot — 2026-07-17",
        "official_url": "https://huggingface.co/datasets/RoboArena/DataDump_07-17-2026", "doi": "",
        "version_or_revision": "7931db81f3f6a48a3245427f7213a4c461f92ccc",
        "first_release_date": "2026-07-17", "version_release_date": "2026-07-17",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "分布式RoboArena真实DROID机器人A/B策略执行；多视角视频、动作/本体NPZ、任务成功与人类偏好",
        "count": "3883", "unit_zh": "evaluation sessions；10783 policy episodes、27148 MP4、10783 NPZ、41817文件、21676174280 bytes",
        "dataset_license": "MIT", "paper_id": "P153",
        "relationship_zh": "2026-07-17旧公开快照配2026-12-01新VLM-as-judge论文；论文分析称release 3884 sessions/3879双策略，固定公开树实际3883",
        "access_zh": "完整21.68GB公开无门禁；本批保存README、全局metadata、HF API摘要及一条删除evaluator_name邮箱后的代表session metadata",
        "included_directory": "updates/2026-12-04/0720-parallel/roboarena/",
        "scope_note_zh": "不是train/val/test；论文1000/250随机子集在调用前冻结但seed和session清单未公开。榜单prior在同一人票上拟合再评分偏乐观；57% leaderboard sessions来自单站，session bootstrap不是site holdout；托管VLM版本会漂移。",
        "ai_model_zh": "Qwen3.7 Flash、Gemma 4 26B-A4B、Gemini 3.1 Flash Lite、Gemini 3.8 Flash视频语言模型",
        "tested_protocol_or_result_zh": "Qwen全量双顺序进度投票与人票一致率77.5%；250会话上Gemini 3.8为86.8%，清晰盲复评人票92.9%、Qwen85.3%；九策略judge-only榜相对人榜Kendall tau 0.67。",
        "evidence_type_zh": "arXiv v1全文+RoboArena官方页+HF固定revision/API/树计数+MIT代表metadata去PII及SHA-256",
        "ai_evidence_url": "https://arxiv.org/abs/2612.02846v1",
    },
]

NEW_PAPERS = [
    {
        "paper_id": "P152", "domain_zh": "机器人",
        "title": "HABIT: Human-Aware Behavior and Interaction Training Dataset for Robot Manipulation",
        "authors_bibtex": "Song, Jaehwi and Jeong, Suchae and Jeon, Byeongguk and Kim, Sungdong and Son, Hyungmok and Lee, Kimin",
        "venue": "NeurIPS 2026 Evaluations & Datasets Track", "publication_type": "conference paper / arXiv camera-ready",
        "primary_date": "2026-06-30", "date_type_zh": "arXiv v1首次提交；NeurIPS 2026 Oral camera-ready后修订",
        "revision_date": "2026-11-10", "identifier": "10.48550/arXiv.2606.31682", "dataset_ids": "D158",
        "canonical_url": "https://doi.org/10.48550/arXiv.2606.31682", "publisher_or_fulltext_url": "https://arxiv.org/html/2606.31682v2",
        "pdf_url": "https://arxiv.org/pdf/2606.31682v2",
        "method_zh": "在六个真实双臂人机协作任务上分别微调π0.5与GR00T N1.6，并比较HABIT有人示范与匹配的Robot-only示范；另测衣着/人体轮廓OOD、事件级yield与匿名化数据重训。",
        "limitation_zh": "完整公开数据只有train；六个实体测试任务语义已见，ID还固定初态/同一操作员。论文主结果先用未匿名数据训练，发布匿名版仅对π0.5做等价复核；无跨机器人、跨实验室或未见任务评估。",
    },
    {
        "paper_id": "P153", "domain_zh": "机器人",
        "title": "Judging the Robot Arena: Cheap Video-Language Models versus Human A/B Votes",
        "authors_bibtex": "Bakshi, Soovadeep and Bose, Apurba", "venue": "arXiv", "publication_type": "preprint",
        "primary_date": "2026-12-01", "date_type_zh": "arXiv v1首次提交（22:19:15 UTC）", "revision_date": "",
        "identifier": "arXiv:2612.02846v1", "dataset_ids": "D159",
        "canonical_url": "https://arxiv.org/abs/2612.02846v1", "publisher_or_fulltext_url": "https://arxiv.org/html/2612.02846v1",
        "pdf_url": "https://arxiv.org/pdf/2612.02846v1",
        "method_zh": "用四个VLM对真实机器人A/B rollout多视角视频双顺序判定，比较直接偏好、进度差、人类盲复评、leaderboard偏置及固定人力预算混合评审。",
        "limitation_zh": "论文称judge outputs与分析代码将发布，当前尚未公开；1000/250子集seed与清单缺失，托管模型版本未冻结。固定公开树少于论文口径1个session，且单站与单人票占主导。",
    },
]


def read_csv(path: Path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_csv(path: Path, fields, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        # Core CSVs use CRLF; retain it to avoid rewriting every historical row.
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\r\n")
        w.writeheader(); w.writerows(rows)


def main():
    ds = read_csv(DATASETS)
    ps = read_csv(PAPERS)
    assert {x["dataset_id"] for x in ds}.isdisjoint({"D158", "D159"})
    assert {x["paper_id"] for x in ps}.isdisjoint({"P152", "P153"})

    d88 = next(x for x in ds if x["dataset_id"] == "D88")
    assert "bidirectional influence" in d88["dataset_title"]
    d88["dataset_title"] = "Bi3 Dataset for Social Robot Navigation"

    p79 = next(x for x in ps if x["paper_id"] == "P79")
    assert "Bidirectional Influence" in p79["title"]
    p79.update({
        "title": "Bi3: A Biplatform, Bicultural, Biperson Dataset for Social Robot Navigation",
        "venue": "2026 IEEE International Conference on Robotics and Automation (ICRA)",
        "publication_type": "conference paper",
        "date_type_zh": "arXiv v1首次公开；正式ICRA DOI后补，会议月不作首发日",
        "identifier": "10.1109/ICRA57385.2026.11695969",
        "canonical_url": "https://doi.org/10.1109/ICRA57385.2026.11695969",
        "publisher_or_fulltext_url": "https://arxiv.org/html/2605.06863v1",
        "pdf_url": "https://arxiv.org/pdf/2605.06863v1",
    })

    ds.extend(NEW_DATASETS); ps.extend(NEW_PAPERS)
    write_csv(DATASETS, DATASET_FIELDS, ds)
    write_csv(PAPERS, PAPER_FIELDS, ps)
    write_csv(BATCH / "datasets_added.csv", DATASET_FIELDS, NEW_DATASETS)
    write_csv(BATCH / "papers_added.csv", PAPER_FIELDS, NEW_PAPERS)

    write_csv(BATCH / "corrections.csv",
              ["target", "field", "old_value", "new_value", "evidence"], [
        {"target":"D88","field":"dataset_title","old_value":"Bi³ bidirectional influence in social-robot navigation dataset","new_value":"Bi3 Dataset for Social Robot Navigation","evidence":"Zenodo 10.5281/zenodo.24715011 official title"},
        {"target":"P79","field":"title","old_value":"Bi³: A Dataset for Bidirectional Influence in Social Robot Navigation","new_value":"Bi3: A Biplatform, Bicultural, Biperson Dataset for Social Robot Navigation","evidence":"arXiv:2605.06863v1 + ICRA program + LAAS/HAL"},
        {"target":"P79","field":"identifier/canonical_url","old_value":"arXiv:2605.06863v1 / arXiv URL","new_value":"10.1109/ICRA57385.2026.11695969 / DOI URL","evidence":"LAAS/HAL institutional record; IEEE ICRA proceedings"},
    ])

    write_csv(BATCH / "candidate_review.csv", ["candidate", "decision", "reason"], [
        {"candidate":"HABIT","decision":"纳入D158/P152（历史漏收）","reason":"253GB真实双臂HRI数据、CC BY 4.0、NeurIPS Oral、两VLA真机实验与OOD/匿名化复核"},
        {"candidate":"RoboArena + Judging the Robot Arena","decision":"纳入D159/P153（旧数据+12月新论文）","reason":"固定MIT真实机器人快照与四VLM/人类盲复评；显式保留3883/3884口径差和复现缺口"},
        {"candidate":"Bi3 metadata","decision":"实质修正D88/P79","reason":"纠正正式题名并补IEEE DOI，不把会议月误作首次公开"},
        {"candidate":"EmbodiVerse","decision":"暂缓","reason":"公开树仍license=other且无数据授权正文；当前main是未发布98-task修正版"},
        {"candidate":"AerialDojo-200K","decision":"暂缓","reason":"MIT标签与禁止修改/再上传附加条款冲突，且OOD test受限"},
        {"candidate":"PhysVideo / Frontiers RL / FePt active learning / antenna surrogate","decision":"暂缓","reason":"原始任务包、数据固定版本、许可或匿名访问至少一项不足"},
    ])

    clean_session = """evaluation_location: frodobots\nredaction: evaluator_name removed because the original value is an email address\nsession_creation_timestamp: '2025-10-17T08:45:57.934664Z'\nsession_completion_timestamp: '2025-10-17T08:52:23.273819Z'\nlanguage_instruction: open the fridge door\npreference: TIE\nlongform_feedback: >-\n  Policy A moved the gripper randomly during entire time of the episode, as if could\n  not find the target. Policy B also moved the gripper randomly during the whole trial.\n  Neither policy completed the task; the evaluator selected tie.\npolicies:\n  B:\n    policy_name: paligemma_fast_specialist_droid\n    binary_success: 0\n    partial_success: 0.1\n    duration: 399\n  A:\n    policy_name: paligemma_fast_droid\n    binary_success: 0\n    partial_success: 0.1\n    duration: 399\n"""
    (BATCH / "roboarena" / "session_00008df3_metadata_redacted.yaml").write_text(clean_session, encoding="utf-8")

    habit_summary = {
        "fixed_revision": "bae97d251907743f8fb6db7e70c61d361df4dc1e",
        "hf_api_last_modified": "2026-07-01T13:57:58Z",
        "hf_api_storage_bytes": 250134941418,
        "sample": {"episodes":60, "frames":35529, "task_strings":58, "videos_referenced":300, "fps":10.0,
                   "source_parquet":"sample/data/chunk-000/episode_000012.parquet", "source_rows":279, "source_columns":124,
                   "source_sha256":"7cda5e9cd722ca255157384f707afd76133a4439bca37aeaef2af59df9e0161e",
                   "representative_csv":"representative_episode_000012_50.csv", "representative_rows":50},
        "warning":"The sample card says one episode per 60 tasks, while the fixed sample metadata contains 60 episodes but 58 unique high-level instruction strings; do not treat instruction strings as scenario IDs.",
    }
    (BATCH / "habit" / "extraction_summary.json").write_text(json.dumps(habit_summary, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")

    notes_add = """

## P152 · HABIT：真实有人共域示范充分，但测试仍以已见任务和同实验室为主

HABIT固定公开版含10,563个真实双臂episode、5,946,347帧、164.19小时和5路相机。π0.5与GR00T N1.6只在六个代表任务微调并每cell做20次真机trial；π0.5的Box Packaging从Robot-only 10%升至HABIT 85%。论文还用未见衣着和两名未进训练的人体轮廓做OOD，并证明发布的人脸匿名版重训π0.5与原始版最多相差一次trial。

公开full/sample都只有train split；六个测试任务语义已见，ID初态固定且同一操作员执行，不能宣称跨任务、跨机器人或跨实验室泛化。固定sample实际为60个episode/58个唯一高层instruction；本批保存全部sample metadata和一条完整Parquet原件，不把instruction字符串数当独立任务ID。

论文v1 2026-06-30、数据2026-07-01、camera-ready v2 2026-11-10 · [论文](https://doi.org/10.48550/arXiv.2606.31682) · [数据](https://huggingface.co/datasets/configinc/HABIT) · [证据包](../updates/2026-12-04/0720-parallel/habit/)

## P153 · RoboArena VLM裁判：真实视频有效，但模型偏置足以改变榜单

2026-07-17固定快照实际含3,883个session、10,783个policy episode、27,148个MP4和10,783个NPZ；论文则写release 3,884、可双策略分析3,879，二者不混写。Qwen3.7 Flash全量双顺序进度投票与决定性人票一致77.5%；250会话上Gemini 3.8为86.8%，清晰盲复评的人票92.9%、Qwen85.3%。judge-only九策略榜相对人榜Kendall tau只有0.67。

1000/250会话子集虽在调用前固定，seed和清单未公开；榜单prior在同一人票上拟合再评分，论文自己标为optimistic。57% leaderboard sessions来自单站，session bootstrap也不是site holdout；托管VLM版本未冻结，judge outputs和分析代码目前仍只是“will release”。代表metadata中的evaluator邮箱已删除并记录清洗。

数据2026-07-17、论文v1 2026-12-01 22:19:15 UTC · [论文](https://arxiv.org/abs/2612.02846v1) · [数据](https://huggingface.co/datasets/RoboArena/DataDump_07-17-2026) · [证据包](../updates/2026-12-04/0720-parallel/roboarena/)

## P79/D88 元数据纠错 · Bi3并非“Bidirectional Influence”缩写

正式题名为 *Bi3: A Biplatform, Bicultural, Biperson Dataset for Social Robot Navigation*，数据页题名为 *Bi3 Dataset for Social Robot Navigation*。本轮补入IEEE DOI `10.1109/ICRA57385.2026.11695969`，同时保留2026-05-07为arXiv首次公开日；ICRA会议月份不冒充首发日。
"""
    NOTES.write_text(NOTES.read_text(encoding="utf-8") + notes_add, encoding="utf-8")

    bib_add = """

@inproceedings{P79,
  title = {{Bi3: A Biplatform, Bicultural, Biperson Dataset for Social Robot Navigation}},
  author = {Stratton, Andrew and Singamaneni, Phani Teja and Goyal, Pranav and Alami, Rachid and Mavrogiannis, Christoforos},
  booktitle = {2026 IEEE International Conference on Robotics and Automation (ICRA)},
  year = {2026},
  pages = {9887--9894},
  doi = {10.1109/ICRA57385.2026.11695969},
  url = {https://doi.org/10.1109/ICRA57385.2026.11695969}
}

@inproceedings{P152,
  title = {{HABIT: Human-Aware Behavior and Interaction Training Dataset for Robot Manipulation}},
  author = {Song, Jaehwi and Jeong, Suchae and Jeon, Byeongguk and Kim, Sungdong and Son, Hyungmok and Lee, Kimin},
  booktitle = {NeurIPS 2026 Evaluations and Datasets Track},
  year = {2026},
  doi = {10.48550/arXiv.2606.31682},
  url = {https://arxiv.org/abs/2606.31682v2}
}

@misc{P153,
  title = {{Judging the Robot Arena: Cheap Video-Language Models versus Human A/B Votes}},
  author = {Bakshi, Soovadeep and Bose, Apurba},
  year = {2026},
  eprint = {2612.02846},
  archivePrefix = {arXiv},
  primaryClass = {cs.RO},
  url = {https://arxiv.org/abs/2612.02846v1}
}
"""
    assert "@inproceedings{P79," not in BIB.read_text(encoding="utf-8")
    BIB.write_text(BIB.read_text(encoding="utf-8") + bib_add, encoding="utf-8")

    root_add = """

D158–D159 于 2026-12-04 07:20 批次并行复核。D158补齐HABIT的10,563个真实有人共域双臂episode、两类VLA真机对照和OOD/匿名化复核，同时明确full仅train、六个测试任务已见及sample的60 episode/58 instruction差异；D159把2026-07 RoboArena旧快照与12-01新VLM裁判论文分开，公开树3,883 sessions不冒充论文3,884/3,879口径，代表metadata已去除邮箱PII。P79/D88正式题名与IEEE DOI同步纠正；EmbodiVerse、AerialDojo及当日制造/机械候选因许可或原始数据固定版本不足继续暂缓。完整证据、原始代表数据、split与校验和见07:20批次。
"""
    ROOT_README.write_text(ROOT_README.read_text(encoding="utf-8") + root_add, encoding="utf-8")


if __name__ == "__main__":
    main()
