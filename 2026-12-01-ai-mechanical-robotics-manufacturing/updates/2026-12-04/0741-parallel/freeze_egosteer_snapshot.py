#!/usr/bin/env python3
"""Freeze the observed EgoSteer moving-main media coverage into D141."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BATCH = Path(__file__).resolve().parent
DATASETS = ROOT / "datasets.csv"

OLD_REVISION = "38a7319f759f7f0b9da53514cfb1f08438835c19"
SNAPSHOT = {
    "official_api": "https://huggingface.co/api/datasets/EgoSteer/EgoSteer-Egocentric/revision/506f9b3b1d5b196719d339d4b74d7de7b2d8ad86?blobs=true",
    "revision": "506f9b3b1d5b196719d339d4b74d7de7b2d8ad86",
    "last_modified_utc": "2026-12-03T23:51:11.000Z",
    "observed_shanghai": "2026-12-04 07:51:11+08:00",
    "files": 12598,
    "logical_tree_bytes": 2303741704576,
    "api_used_storage_bytes": 2622890423906,
    "semantic_episodes": 3001216,
    "semantic_frames": 974544367,
    "egocentric_100k_data_parquet": 7810,
    "egocentric_100k_expected_shards": 7812,
    "egocentric_100k_rgb_mp4": 3478,
    "readme_tree_mismatch": "README still says the repository contains no images or video, while the fixed tree contains MP4 files.",
    "interpretation": "Media coverage upload only; semantic episode/frame totals are unchanged and main remains moving.",
}


def main():
    with DATASETS.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        rows = list(reader)
    d141 = next(r for r in rows if r["dataset_id"] == "D141")
    assert OLD_REVISION in d141["version_or_revision"]
    before = dict(d141)
    d141.update({
        "version_or_revision": SNAPSHOT["revision"] + "（移动main，本批cut-off）",
        "unit_zh": "episodes；974544367 frames、约9023.56小时；12598 live files/2303741704576 live-tree bytes；API usedStorage 2622890423906 bytes",
        "access_zh": "固定提交公开；相对38a7319f增加956个RGB MP4。egocentric_100k固定树实有7810/7812 data shards、3478/7812 RGB video shards，上传仍未完成；部分媒体按上游条款取得，不再分发",
        "scope_note_zh": "8个config全部只有train；随机episode划分会泄漏同source_media/场景/人员。应按source dataset+source_media分组。论文3K/6K/9.6K不仅数据量不同，steps/GPU/global batch也变化。当前包缺4个论文来源；本轮新增只是媒体覆盖，语义总数不变。README仍称无图像/视频但固定树已有MP4；移动head复现必须固定本批cut-off。",
        "evidence_type_zh": "arXiv v2+作者项目页+HF 2026-12-03T23:51:11Z固定API/tree+八个meta/info.json逐项复核；语义规模未变",
        "included_directory": "updates/2026-12-04/0741-parallel/egosteer/",
    })
    with DATASETS.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\r\n")
        writer.writeheader()
        writer.writerows(rows)

    out = BATCH / "egosteer"
    out.mkdir(parents=True, exist_ok=True)
    (out / "hf_fixed_snapshot.json").write_text(
        json.dumps(SNAPSHOT, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    correction_fields = ["dataset_id", "field", "old_value", "new_value"]
    correction_rows = []
    for field in ("version_or_revision", "unit_zh", "access_zh", "scope_note_zh", "evidence_type_zh", "included_directory"):
        correction_rows.append({"dataset_id": "D141", "field": field, "old_value": before[field], "new_value": d141[field]})
    with (out / "datasets_corrected.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=correction_fields, lineterminator="\r\n")
        writer.writeheader()
        writer.writerows(correction_rows)


if __name__ == "__main__":
    main()
