#!/usr/bin/env python3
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


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader), list(reader.fieldnames)


def write_csv(path, fields, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\r\n")
        w.writeheader()
        w.writerows(rows)


def main():
    ds, ds_fields = read_csv(DATASETS)
    ps, ps_fields = read_csv(PAPERS)
    assert "D160" not in {r["dataset_id"] for r in ds}
    assert "P154" not in {r["paper_id"] for r in ps}

    d14 = next(r for r in ds if r["dataset_id"] == "D14")
    d14_old = dict(d14)
    d14.update({
        "version_or_revision": "v3；record 24275093；concept DOI 10.5281/zenodo.22744389",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "MATLAB/Simulink R2024a高保真PMSM驱动与UAV螺旋桨Model-in-the-Loop仿真",
        "count": "252126 + 22500",
        "unit_zh": "恒速时间样本行 + Monte Carlo故障仿真",
        "relationship_zh": "2026-09/10基础数据与论文；2026-11 v3实质新增Monte Carlo归档",
        "access_zh": "7文件共1651440334 bytes公开；本批提取覆盖14转速×10类的1400行CC BY代表子集",
        "included_directory": "updates/2026-12-04/0741-parallel/pmsm_v3/",
        "scope_note_zh": "基础ZIP含5800–7100 rpm共14个CSV，每个18009行、12列；每转速9009行Nominal及九故障各1000行。v3另含R/L各50样本的2500种笛卡尔组合×9故障。仅仿真，无HIL或实机。",
        "ai_model_zh": "6-75-10单隐藏层前馈NN + Stateflow counter判决",
        "tested_protocol_or_result_zh": "按完整转速留出：6300/6400 rpm测试、6200/7000 rpm验证；z-score只拟合训练。20次独立训练准确率94.86±0.33/95.12±0.33/95.01±0.27%；MC各故障隔离成功99.68–99.96%。",
        "evidence_type_zh": "Zenodo v3原始文件/API与MD5、出版方全文、官方恒速ZIP逐行审计与分层代表抽取",
    })

    p13 = next(r for r in ps if r["paper_id"] == "P13")
    p13_old = dict(p13)
    p13.update({
        "publisher_or_fulltext_url": "https://www.mdpi.com/2076-0825/15/10/539",
        "method_zh": "以六输入、75隐层、十输出的前馈NN识别一类健康与九类MOSFET/开相故障，并用Stateflow计数器抑制瞬时误判；完成转速外推、20次独立训练及R/L全因子Monte Carlo MIL验证。",
        "limitation_zh": "训练、验证、测试和MC均来自同一Simulink模型；无HIL/实机验证。模拟器与训练代码未随数据归档，公开的是信号和MC结果；重新建模必须按完整转速/仿真运行分组，不能随机拆相邻时间窗。",
    })

    d160 = {
        "dataset_id": "D160",
        "domain_zh": "机械",
        "dataset_title": "CADBench: A Multimodal Benchmark for AI-Assisted CAD Program Generation",
        "official_url": "https://huggingface.co/datasets/DeCoDELab/CADBench",
        "doi": "10.57967/hf/8666",
        "version_or_revision": "7cf5b3ec195228e4342cfa534d25662d36e96cbc",
        "first_release_date": "2026-05-11",
        "version_release_date": "2026-06-10",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "DeepCAD、Fusion 360 Gallery、ABC、MCB与Objaverse既有CAD/3D对象的复杂度分层与多模态派生",
        "count": "18000",
        "unit_zh": "CAD评测对象；六family各3000，每对象五种输入模态",
        "dataset_license": "复合许可：DeepCAD/ABC/MCB MIT；Fusion 360仅非商业研究；Objaverse ODC-By 1.0并逐对象CC",
        "paper_id": "P154",
        "relationship_zh": "旧公开数据配2026-05论文；v2论文2026-06-18",
        "access_zh": "完整公开；下载80229154806 bytes、解包103734295182 bytes；因复合许可不镜像原件",
        "included_directory": "updates/2026-12-04/0741-parallel/cadbench/",
        "scope_note_zh": "六个公开evaluation split而非train/val/test；B/F/E/A按B-rep face count分L/M/H各1000，M/O各k=3000多样性抽样。同一对象五模态不可当独立样本；公开答案与旧源test集带训练污染/适配风险。",
        "ai_model_zh": "CADFit、CAD-Recode、CADEvolve、Cadrille、CAD-Coder及Claude/Gemini/GPT/Kimi/Qwen等11模型",
        "tested_protocol_or_result_zh": "超过140万CAD程序；除确定性模型外三次独立运行。clean mesh上CADFit IoU/SIoU/CD/VSR=0.859/0.679/0.038/0.981；单视图最高IoU Claude 0.412、最低CD Gemini 0.087、最高VSR CAD-Coder 0.950。",
        "evidence_type_zh": "arXiv v2全文与许可附录、HF DOI/固定revision/API规模与六split核验",
        "ai_evidence_url": "https://arxiv.org/abs/2605.10873v2",
    }
    p154 = {
        "paper_id": "P154",
        "domain_zh": "机械",
        "title": "CADBench: A Multimodal Benchmark for AI-Assisted CAD Program Generation",
        "authors_bibtex": "Doris, Anna C. and Sony, Jacob Thomas and Nehme, Ghadi and Syla, Era and Nobari, Amin Heyrani and Ahmed, Faez",
        "venue": "arXiv",
        "publication_type": "preprint",
        "primary_date": "2026-05-11",
        "date_type_zh": "arXiv v1首次公开",
        "revision_date": "2026-06-18",
        "identifier": "arXiv:2605.10873v2",
        "dataset_ids": "D160",
        "canonical_url": "https://arxiv.org/abs/2605.10873v2",
        "publisher_or_fulltext_url": "https://arxiv.org/pdf/2605.10873v2",
        "pdf_url": "https://arxiv.org/pdf/2605.10873v2",
        "method_zh": "构造六family、五模态、六指标的18,000对象统一CAD程序生成评测，以复杂度分层和DINOv3嵌入k-means多样性抽样比较11个专用模型/VLM和超过140万次生成。",
        "limitation_zh": "全部是公开评测对象，无隐藏测试；多个family来自长期公开数据和旧test split，训练污染无法排除。复合许可限制再分发；不同模态属于同一对象，统计必须按object聚合。",
    }
    ds.append(d160)
    ps.append(p154)
    write_csv(DATASETS, ds_fields, ds)
    write_csv(PAPERS, ps_fields, ps)
    write_csv(BATCH / "datasets_added.csv", ds_fields, [d160])
    write_csv(BATCH / "papers_added.csv", ps_fields, [p154])
    write_csv(BATCH / "datasets_corrected.csv", ["dataset_id", "field", "old_value", "new_value"], [
        {"dataset_id":"D14","field":"count/unit","old_value":f"{d14_old['count']} {d14_old['unit_zh']}","new_value":f"{d14['count']} {d14['unit_zh']}"},
        {"dataset_id":"D14","field":"access/included_directory","old_value":f"{d14_old['access_zh']} / {d14_old['included_directory']}","new_value":f"{d14['access_zh']} / {d14['included_directory']}"},
        {"dataset_id":"D14","field":"split/results/scope","old_value":d14_old['tested_protocol_or_result_zh'],"new_value":d14['tested_protocol_or_result_zh']},
    ])
    write_csv(BATCH / "papers_corrected.csv", ["paper_id", "field", "old_value", "new_value"], [
        {"paper_id":"P13","field":"method_zh","old_value":p13_old['method_zh'],"new_value":p13['method_zh']},
        {"paper_id":"P13","field":"limitation_zh","old_value":p13_old['limitation_zh'],"new_value":p13['limitation_zh']},
    ])
    write_csv(BATCH / "candidate_review.csv", ["candidate", "decision", "reason"], [
        {"candidate":"CADBench 18K","decision":"纳入D160/P154（旧漏项）","reason":"18,000对象、11模型和>140万程序的真实评测完整；复合许可、对象级实验单位和公开评测污染单列"},
        {"candidate":"PMSM Drive Fault v3","decision":"实质修正D14/P13","reason":"原条目把规模误写为10状态；补齐252126恒速行、22500 MC故障仿真、完整转速留出和20次重复训练"},
        {"candidate":"CAD-bench Functional Failure Modes","decision":"暂缓","reason":"仅17个公共任务且gold.py与答案公开、无holdout；优先保留规模和许可链更完整的CADBench 18K"},
        {"candidate":"DexUnison","decision":"暂缓","reason":"论文有100任务/9000 demonstrations/六策略实验，但项目页明确Code & Data Coming soon"},
        {"candidate":"RePatchNet / MSC-YOLO / 纳米流ANN","decision":"淘汰","reason":"2026-12-04新上线，但固定划分、代码、公开原始数据或许可不足"},
        {"candidate":"EmbodiVerse / AerialDojo","decision":"继续暂缓","reason":"分别缺明确数据许可正文，或MIT标签与禁止修改/再上传条款冲突"},
    ])

    notes = """

## P154 · CADBench：规模充分，但六个公开split都是evaluation suite

CADBench把18,000个CAD对象分成六个family，每个对象提供clean/noisy mesh、单视图、PBR和多视图五种输入。论文对11个专用CAD模型和VLM执行超过140万次生成；除确定性模型外做三次独立运行。clean mesh上CADFit的IoU/SIoU/CD/VSR为0.859/0.679/0.038/0.981；单视图上Claude Opus 4.7的IoU最高0.412，Gemini 3.1 Pro的CD最低0.087，CAD-Coder的VSR最高0.950。

六个split各3000对象，但不是训练/验证/隐藏测试。B/F/E/A按B-rep face count分层后各层抽1000，M/O各做k=3000多样性抽样。同一几何的五种模态是配对观测，不能当成五个独立样本。DeepCAD、Fusion 360、ABC、MCB和Objaverse长期公开，且部分直接来自既有test集，预训练记忆和公开基准适配风险无法排除。

数据采用复合许可：DeepCAD/ABC/MCB为MIT，Fusion 360仅许可非商业研究，Objaverse整体ODC-By 1.0且每个对象另有CC条款。因此本批只保存官方revision、规模、split和许可覆盖，不再分发对象原件。

论文v1 2026-05-11、v2 2026-06-18 · [论文](https://arxiv.org/abs/2605.10873v2) · [数据](https://huggingface.co/datasets/DeCoDELab/CADBench) · [证据包](../updates/2026-12-04/0741-parallel/cadbench/)

## P13/D14 实质修正 · PMSM v3规模与泄漏边界

D14原条目只把“10个运行状态”写作规模。本轮官方原件核验后，基础ZIP实际为14个转速CSV、每个18,009行，共252,126个时间样本；v3又发布五个Monte Carlo分卷，对R/L各50个样本的2,500种组合逐一测试九种故障，即22,500次故障仿真。官方七文件合计1,651,440,334 bytes。

论文的拆分按完整转速执行：6300/6400 rpm为测试，6200/7000 rpm为验证，z-score只在训练侧拟合。6-75-10前馈NN的20次独立训练准确率为94.86±0.33%/95.12±0.33%/95.01±0.27%；Stateflow计数逻辑在MC网格上各故障隔离成功率99.68–99.96%。不过全部来自同一个Simulink模型，没有HIL或实机；重新建模不得随机拆分相邻时间窗。

论文2026-10-14、v3数据2026-11-16 · [论文](https://doi.org/10.3390/act15100539) · [数据](https://doi.org/10.5281/zenodo.24275093) · [代表数据](../updates/2026-12-04/0741-parallel/pmsm_v3/)
"""
    NOTES.write_text(NOTES.read_text(encoding="utf-8") + notes, encoding="utf-8")

    bib = """

@misc{P154,
  title = {{CADBench: A Multimodal Benchmark for AI-Assisted CAD Program Generation}},
  author = {Doris, Anna C. and Sony, Jacob Thomas and Nehme, Ghadi and Syla, Era and Nobari, Amin Heyrani and Ahmed, Faez},
  year = {2026},
  eprint = {2605.10873},
  archivePrefix = {arXiv},
  primaryClass = {cs.CV},
  url = {https://arxiv.org/abs/2605.10873v2}
}
"""
    BIB.write_text(BIB.read_text(encoding="utf-8") + bib, encoding="utf-8")

    root_note = """

D160/P154 与 D14/P13 于 2026-12-04 07:41 批次并行复核。D160补入18,000对象、六family、五模态和超过140万次模型生成的CADBench，并把复合许可、对象级实验单位、公开evaluation suite污染风险单列；不镜像受Fusion 360非商业条款和Objaverse逐对象CC约束的原件。D14原先以“10运行状态”代替规模，本轮纠正为252,126恒速时间行及v3的22,500次Monte Carlo故障仿真，实际抽取覆盖14转速×10类的1,400行CC BY代表子集，并补齐完整转速留出、20次重复训练及无HIL/实机限制。完整证据和校验和见07:41批次。
"""
    ROOT_README.write_text(ROOT_README.read_text(encoding="utf-8") + root_note, encoding="utf-8")

    cad_api = {
        "id":"DeCoDELab/CADBench", "sha":"7cf5b3ec195228e4342cfa534d25662d36e96cbc",
        "createdAt":"2026-02-21T04:50:23Z", "lastModified":"2026-06-10T02:01:54Z",
        "doi":"10.57967/hf/8666", "download_size":80229154806, "dataset_size":103734295182,
        "usedStorage_api":650351759824, "siblings_count":211,
        "splits":{"benchB":3000,"benchF":3000,"benchE":3000,"benchA":3000,"benchM":3000,"benchO":3000},
        "warning":"usedStorage includes repository/Xet history and is not the current logical dataset size; use download_size/dataset_size for current coverage."
    }
    (BATCH / "cadbench").mkdir(parents=True, exist_ok=True)
    (BATCH / "cadbench" / "hf_api_fixed_summary.json").write_text(json.dumps(cad_api, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    write_csv(BATCH / "cadbench" / "license_matrix.csv", ["source_family","license","redistribution_decision"], [
        {"source_family":"DeepCAD","license":"MIT","redistribution_decision":"本批不镜像；官方CADBench入口覆盖"},
        {"source_family":"ABC","license":"MIT","redistribution_decision":"本批不镜像；官方CADBench入口覆盖"},
        {"source_family":"MCB","license":"MIT","redistribution_decision":"本批不镜像；官方CADBench入口覆盖"},
        {"source_family":"Fusion 360 Gallery","license":"non-commercial research only; ImageNet-like terms","redistribution_decision":"不再分发"},
        {"source_family":"Objaverse","license":"ODC-By 1.0 aggregate + per-object Creative Commons","redistribution_decision":"不再分发，须逐对象核许可"},
    ])


if __name__ == "__main__":
    main()
