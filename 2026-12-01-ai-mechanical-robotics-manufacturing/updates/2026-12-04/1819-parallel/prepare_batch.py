from __future__ import annotations

import csv
import gzip
import hashlib
import io
import json
import zipfile
from pathlib import Path

import pandas as pd


BATCH = Path(__file__).resolve().parent


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def write_csv(path: Path, fieldnames: list[str], records: list[dict[str, object]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


# UCI SECOM: preserve the complete 1,567-record table while giving the anonymous
# columns stable names and separating label/timestamp from the 590 measurements.
secom_zip = BATCH / "gads_secom" / "secom.zip"
with zipfile.ZipFile(secom_zip) as zf:
    data = pd.read_csv(zf.open("secom.data"), sep=r"\s+", header=None)
    labels = pd.read_csv(zf.open("secom_labels.data"), sep=r"\s+", header=None, quotechar='"')
data.columns = [f"sensor_{i:03d}" for i in range(data.shape[1])]
clean = pd.concat(
    [labels.rename(columns={0: "label", 1: "timestamp"}), data], axis=1
)
selected = sorted(
    list(labels.index[labels[0] == 1][:13])
    + list(labels.index[labels[0] == -1][:187])
)
representative = clean.iloc[selected].copy()
clean_path = BATCH / "gads_secom" / "secom_clean_representative_200.csv.gz"
with clean_path.open("wb") as raw_handle:
    with gzip.GzipFile(filename="", mode="wb", fileobj=raw_handle, mtime=0) as gz_handle:
        with io.TextIOWrapper(gz_handle, encoding="utf-8", newline="") as handle:
            representative.to_csv(handle, index=False, na_rep="")
profile = {
    "source": "https://archive.ics.uci.edu/dataset/179/secom",
    "source_doi": "10.24432/C54305",
    "records": int(clean.shape[0]),
    "sensor_columns": int(data.shape[1]),
    "output_columns": int(clean.shape[1]),
    "fail_label_1": int((labels[0] == 1).sum()),
    "pass_label_minus_1": int((labels[0] == -1).sum()),
    "missing_sensor_cells": int(data.isna().sum().sum()),
    "constant_or_single_valued_sensor_columns": int((data.nunique(dropna=True) <= 1).sum()),
    "raw_zip_bytes": secom_zip.stat().st_size,
    "raw_zip_sha256": sha256(secom_zip),
    "representative_records": int(representative.shape[0]),
    "representative_fail_label_1": int((representative["label"] == 1).sum()),
    "representative_pass_label_minus_1": int((representative["label"] == -1).sum()),
    "representative_selection": "First 13 failures and first 187 passes in source order, then restored to source row order.",
    "representative_gzip_bytes": clean_path.stat().st_size,
    "representative_gzip_sha256": sha256(clean_path),
    "transformation": "Stable sensor names were added and label/timestamp joined by row order; no imputation, scaling, feature deletion, or label change.",
}
(BATCH / "gads_secom" / "profile.json").write_text(
    json.dumps(profile, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
)


# Composite-beam archive: retain the original licensed ZIP and extract the raw
# table plus the compact result/audit files needed to check the published claims.
ltb_zip = BATCH / "composite_beam" / "official_v1.zip"
audit = BATCH / "composite_beam" / "audit"
audit.mkdir(exist_ok=True)
wanted_suffixes = {
    "README.md",
    "data/train_and_tune_v2_results.csv",
    "data/ablation_leakage_results.csv",
    "data/experimental_ml_benchmark.csv",
    "code/train_and_tune_models_v2.py",
    "code/ablation_leakage_study.py",
    "code/benchmark_experimental.py",
}
with zipfile.ZipFile(ltb_zip) as zf:
    main_name = next(n for n in zf.namelist() if n.endswith("data/dataset_10000_LTB.csv"))
    main_bytes = zf.read(main_name)
    ltb_data = pd.read_csv(io.BytesIO(main_bytes))
    for info in zf.infolist():
        match = next((s for s in wanted_suffixes if info.filename.endswith(s)), None)
        if match:
            out = audit / match.replace("/", "__")
            out.write_bytes(zf.read(info))
parts = []
for (material, regime), group in ltb_data.groupby(["material", "regime"], sort=True):
    n = 50 if regime == "Case_6_Combinatorial_Mix" else 10
    parts.append(group.head(n))
ltb_representative = pd.concat(parts).sort_index()
ltb_rep_path = audit / "data__representative_200.csv"
ltb_representative.to_csv(ltb_rep_path, index=False, lineterminator="\n")
ltb_profile = {
    "source": "https://data.mendeley.com/datasets/27xts4ddtx/1",
    "doi": "10.17632/27xts4ddtx.1",
    "version": 1,
    "rows": int(ltb_data.shape[0]),
    "columns": int(ltb_data.shape[1]),
    "missing_cells": int(ltb_data.isna().sum().sum()),
    "duplicate_rows": int(ltb_data.duplicated().sum()),
    "unique_pcr_kg": int(ltb_data["Pcr_kg"].nunique()),
    "material_counts": ltb_data["material"].value_counts().to_dict(),
    "regime_counts": ltb_data["regime"].value_counts().to_dict(),
    "official_zip_bytes": ltb_zip.stat().st_size,
    "official_zip_sha256": sha256(ltb_zip),
    "main_csv_bytes": len(main_bytes),
    "main_csv_sha256": hashlib.sha256(main_bytes).hexdigest(),
    "representative_rows": int(ltb_representative.shape[0]),
    "representative_selection": "Per material: first 50 Case_6 rows and first 10 rows from each of Cases_1-5, preserving source row order.",
    "representative_csv_bytes": ltb_rep_path.stat().st_size,
    "representative_csv_sha256": sha256(ltb_rep_path),
}
(BATCH / "composite_beam" / "profile.json").write_text(
    json.dumps(ltb_profile, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
)


dataset_fields = [
    "dataset_id", "domain_zh", "dataset_title", "official_url", "doi",
    "version_or_revision", "first_release_date", "version_release_date",
    "repository_snapshot_date", "data_origin_zh", "count", "unit_zh",
    "dataset_license", "paper_id", "relationship_zh", "access_zh",
    "included_directory", "scope_note_zh", "ai_model_zh",
    "tested_protocol_or_result_zh", "evidence_type_zh", "ai_evidence_url",
]
datasets = [
    {
        "dataset_id": "D213", "domain_zh": "智能制造",
        "dataset_title": "SECOM semiconductor manufacturing process data",
        "official_url": "https://archive.ics.uci.edu/dataset/179/secom",
        "doi": "10.24432/C54305",
        "version_or_revision": "UCI dataset 179；无显式版本标签",
        "first_release_date": "2008-11-18", "version_release_date": "2008-11-18",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "半导体制造过程590个匿名传感/工艺变量、通过/失败标签与时间戳",
        "count": "1567 / 590", "unit_zh": "process records / sensor columns；104失败、1463通过",
        "dataset_license": "CC BY 4.0", "paper_id": "P203",
        "relationship_zh": "2008旧数据配2026-12-03新GADS论文；论文另有合成数据与不公开生产数据",
        "access_zh": "完整官方ZIP已校验并留UCI入口；保存200行无插补代表表与full-table profile",
        "included_directory": "updates/2026-12-04/1819-parallel/gads_secom/",
        "scope_note_zh": "论文先在80% construction split拟合中位数/标准化再用于全表，虽不使用标签但形成轻度传导式协变量泄漏；五折不按设备分组。设备、故障与标签为半合成，任务只覆盖已知设备的新观测。",
        "ai_model_zh": "XGBoost、LightGBM、OOF TreeSHAP、GADS Wasserstein ranking",
        "tested_protocol_or_result_zh": "20 scenario seeds×5 model/CV seeds；Dataset B四主场景等权MRR 0.739 vs joint-L2 GLM 0.713，但配对CI含0且删一场景会逆转；S4-null FAR@1=0.55。",
        "evidence_type_zh": "MDPI出版全文、UCI官方数据页、完整原始文件与本批逐行profile",
        "ai_evidence_url": "https://doi.org/10.3390/bdcc10120416",
    },
    {
        "dataset_id": "D214", "domain_zh": "机电一体化",
        "dataset_title": "Millisecond fault dataset of a four-bus networked microgrid with converter telemetry",
        "official_url": "https://doi.org/10.5281/zenodo.24785173",
        "doi": "10.5281/zenodo.24785173",
        "version_or_revision": "dataset v1.0；software v1.0.0 / DOI 10.5281/zenodo.24785618",
        "first_release_date": "2026-12-03", "version_release_date": "2026-12-03",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "OpenDSS四母线网络微电网准静态故障仿真；15工况、147光伏/风电/负荷点、7故障型、7电阻及多位置",
        "count": "965202 / 96520200 / 217", "unit_zh": "fault events / 1-ms rows / columns；15 Parquet共5020264655 bytes",
        "dataset_license": "CC BY 4.0（数据）；MIT（软件）", "paper_id": "",
        "relationship_zh": "数据与可执行实验软件同批公开；关联稿仅submitted/unpublished，不建立论文条目或论文发布日期",
        "access_zh": "5.02GB Parquet保留官方入口；保存两份官方API、完整清单/字典/README及214912-byte软件ZIP",
        "included_directory": "updates/2026-12-04/1819-parallel/microgrid_fault/",
        "scope_note_zh": "GroupShuffleSplit按simulation_id留20%测试、训练内15%校准；近邻全因子事件仍高度相关，未留出工况/拓扑/模拟器。truth-relative诊断列会泄漏标签且数据字典标记ml_input_allowed=no；准静态仿真非EMT/HIL/实网。",
        "ai_model_zh": "六头分层校准Random Forest；RF-full、RF-noconv、RF-15ms、RF-10ms",
        "tested_protocol_or_result_zh": "冻结代码provenance记录RF-full vs RF-noconv McNemar：检测b=65/c=24、故障型609/605；false trips 21/41、misses 46/67；保护评估192717 runs中998不收敛。未发布权重与全量结果文件。",
        "evidence_type_zh": "Zenodo固定版本、完整MIT软件、数据字典/manifest与代码provenance；无正式论文",
        "ai_evidence_url": "https://doi.org/10.5281/zenodo.24785618",
    },
    {
        "dataset_id": "D215", "domain_zh": "机械",
        "dataset_title": "Composite-beam lateral-torsional-buckling mechanics-informed ML dataset and code",
        "official_url": "https://data.mendeley.com/datasets/27xts4ddtx/1",
        "doi": "10.17632/27xts4ddtx.1",
        "version_or_revision": "Mendeley Data v1",
        "first_release_date": "2026-12-01", "version_release_date": "2026-12-01",
        "repository_snapshot_date": "2026-12-04",
        "data_origin_zh": "由经典层合板理论与闭式侧扭屈曲式生成的薄壁复合梁；另有10根文献实测梁盲测表",
        "count": "10000 / 24 / 10", "unit_zh": "synthetic beams / CSV columns / experimentally tested beams；GFRP/CFRP各5000",
        "dataset_license": "CC BY 4.0", "paper_id": "",
        "relationship_zh": "数据/代码/模型已公开；关联稿仅Results in Engineering投稿号RINENG-D-26-26016，未找到正式论文页或DOI",
        "access_zh": "完整23967130-byte官方ZIP已校验并留Mendeley入口；保存200行分层代表表、结果与复算代码",
        "included_directory": "updates/2026-12-04/1819-parallel/composite_beam/",
        "scope_note_zh": "80/20按regime×material分层随机留出，训练内5折调参；标签由公开公式直接决定且physics特征含公式项，同分布R²接近1主要是公式重建。去几何/仅角度后最佳R²约0.578/0.493；10根真实梁上最佳RF MAPE 13.66%，仍差于FEA eigen 11.01%。",
        "ai_model_zh": "XGBoost、LightGBM、Random Forest、SVR、MLP；physics features与泄漏消融",
        "tested_protocol_or_result_zh": "seed42的8000/2000留出；RandomizedSearchCV五折×20；physics-SVR test R²=0.99977、RMSE=0.1618kg、MAPE=0.803%；真实10梁XGB/LGBM/RF MAPE=18.06/16.43/13.66%。",
        "evidence_type_zh": "Mendeley固定v1、完整CC BY包、冻结模型、结果CSV及训练/消融/盲测代码",
        "ai_evidence_url": "https://doi.org/10.17632/27xts4ddtx.1",
    },
]
write_csv(BATCH / "datasets_added.csv", dataset_fields, datasets)


paper_fields = [
    "paper_id", "domain_zh", "title", "authors_bibtex", "venue",
    "publication_type", "primary_date", "date_type_zh", "revision_date",
    "identifier", "dataset_ids", "canonical_url", "publisher_or_fulltext_url",
    "pdf_url", "method_zh", "limitation_zh",
]
papers = [{
    "paper_id": "P203", "domain_zh": "智能制造",
    "title": "Bridging Explainable AI and Equipment Matching: Root Cause Localization via Group-Wise Attribution Distribution Shift",
    "authors_bibtex": "Luo, Shucheng and Sun, Luohao and He, Tianxiang and Zhou, Junlin and Fu, Yan and Chen, Duanbing",
    "venue": "Big Data and Cognitive Computing", "publication_type": "journal article",
    "primary_date": "2026-12-03", "date_type_zh": "publisher online",
    "revision_date": "", "identifier": "10.3390/bdcc10120416", "dataset_ids": "D213",
    "canonical_url": "https://doi.org/10.3390/bdcc10120416",
    "publisher_or_fulltext_url": "https://www.mdpi.com/2504-2289/10/12/416",
    "pdf_url": "https://www.mdpi.com/2504-2289/10/12/416/pdf",
    "method_zh": "在保留设备身份的KPI模型上做五折OOF TreeSHAP，比较异常设备与正常池每个特征的归因分布，以一阶Wasserstein距离形成GADS检查排序；XGBoost为主并用LightGBM复核。",
    "limitation_zh": "SECOM部分的设备/机制/标签为半合成；预处理在80% construction split拟合后应用全表，CV折并非完全隔离；20 scenario seeds才是主要统计单位。总体MRR优势CI含0且生产案例未复现排序，输出只能视为检查优先级。",
}]
write_csv(BATCH / "papers_added.csv", paper_fields, papers)


candidate_fields = ["candidate", "domain_zh", "decision", "reason_zh", "official_url"]
candidates = [
    {"candidate": "RoboInF-4K", "domain_zh": "机器人", "decision": "duplicate already delivered", "reason_zh": "已作为D66/P65交付并固定revision 1893df…、场景级划分及clear/random配对风险。", "official_url": "https://sjtu-deepvisionlab.github.io/RoboInF/"},
    {"candidate": "NORA industrial 3D dataset", "domain_zh": "智能制造", "decision": "defer", "reason_zh": "公开数据CC BY 4.0且有NORA测试成绩，但训练/验证数据和checkpoint私有，只能部分复现。", "official_url": "https://doi.org/10.1038/s41597-026-08663-5"},
    {"candidate": "EoL3D desktop disassembly", "domain_zh": "机器人/智能制造", "decision": "defer", "reason_zh": "数据卡仍pre-release且无正式data license/tag/DOI，只允许inspection/research evaluation并禁止未经许可再分发。", "official_url": "https://arxiv.org/abs/2611.41449v1"},
    {"candidate": "SafeCasa", "domain_zh": "机器人", "decision": "exclude", "reason_zh": "无可访问原始数据、固定版本或许可；输入帧以真值unsafe onset为中心采样，存在标签相关选择泄漏。", "official_url": "https://arxiv.org/abs/2611.38430v1"},
    {"candidate": "Milling-entry force/vibration quaternion dataset", "domain_zh": "机械", "decision": "defer", "reason_zh": "数据公开但关联论文/DOI不可核，官方ZIP下载持续502，无法复跑成绩并确认窗口/记录是否跨折。", "official_url": "https://data.mendeley.com/datasets/y93db8mvhm/1"},
    {"candidate": "Few-label envelope-order bearing diagnosis", "domain_zh": "机电一体化", "decision": "already deferred", "reason_zh": "Sensors 10.3390/s26237643已在08:13批次延后；五数据许可链与复现代码仍不完整。", "official_url": "https://doi.org/10.3390/s26237643"},
    {"candidate": "HuGEM", "domain_zh": "机器人", "decision": "defer", "reason_zh": "论文实验强，但作者数据Hub仍称开发测试、公开数据集为0，且无可访问原始数据许可。", "official_url": "https://arxiv.org/abs/2612.05026v1"},
    {"candidate": "RoboMoCap", "domain_zh": "机器人", "decision": "defer", "reason_zh": "公开split manifest的test仅151路径，而论文基准称543 sessions；代码仍Coming soon，当前不能复现论文测试切片。", "official_url": "https://bitrobot-foundation.github.io/robomocap/"},
]
write_csv(BATCH / "candidate_review.csv", candidate_fields, candidates)


print(json.dumps({
    "secom": profile,
    "composite_beam": ltb_profile,
    "datasets_added": len(datasets),
    "papers_added": len(papers),
}, indent=2, ensure_ascii=False))
