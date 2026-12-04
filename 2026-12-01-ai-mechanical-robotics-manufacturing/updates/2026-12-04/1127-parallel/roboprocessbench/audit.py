#!/usr/bin/env python3
import hashlib
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
SFT = pd.read_parquet(ROOT / "splits/processdata_sft.parquet")
EVAL = pd.read_parquet(ROOT / "splits/processdata_eval.parquet")

def counts(frame, column):
    return {str(k): int(v) for k, v in frame[column].value_counts().sort_index().items()}

overlap = {}
for column in ["item_id", "split_group_id", "source_episode_ref", "source_unit_id", "visual_ref"]:
    overlap[column] = len(set(SFT[column].dropna()) & set(EVAL[column].dropna()))

# A deliberately visual-free shortcut audit: infer the answer from the majority
# SFT answer for the exact public question+choice signature, then score Eval.
signature_columns = ["question", "choice_A", "choice_B", "choice_C", "choice_D", "choice_E", "choice_F"]
for frame in (SFT, EVAL):
    frame["prompt_signature"] = frame[signature_columns].fillna("").astype(str).agg("\x1f".join, axis=1)
answer_map = SFT.groupby("prompt_signature").answer.agg(lambda x: x.value_counts().index[0]).to_dict()
EVAL["prompt_only_prediction"] = EVAL.prompt_signature.map(answer_map)
covered = EVAL.prompt_only_prediction.notna()
prompt_prior_by_task = {}
for task, frame in EVAL.groupby("task_id"):
    mask = frame.prompt_only_prediction.notna()
    prompt_prior_by_task[task] = {
        "rows": int(len(frame)),
        "coverage": float(mask.mean()),
        "accuracy_on_covered": float((frame.loc[mask, "prompt_only_prediction"] == frame.loc[mask, "answer"]).mean()) if mask.any() else None,
    }

qa_columns = ["source", "task_id", "question", "choice_A", "choice_B", "choice_C", "choice_D", "answer"]
sft_qa = set(map(tuple, SFT[qa_columns].fillna("").astype(str).to_numpy()))
eval_qa = set(map(tuple, EVAL[qa_columns].fillna("").astype(str).to_numpy()))

representative = EVAL.groupby("task_id", sort=True).head(1).drop(columns=["prompt_signature", "prompt_only_prediction"])
representative_path = ROOT / "representative_eval_12.csv"
representative.to_csv(representative_path, index=False)

summary = {
    "fixed_hf_revision": "e1ef9c39b8e4311120e3d9b5033c33a80d1abc92",
    "hf_created_at": "2026-05-03T12:53:34Z",
    "hf_last_modified_at_fixed_revision": "2026-11-03T03:28:24Z",
    "current_tree_logical_bytes": 206155230,
    "sft_rows": int(len(SFT)),
    "eval_rows": int(len(EVAL)),
    "total_rows": int(len(SFT) + len(EVAL)),
    "columns_sft": int(SFT.shape[1] - 1),
    "columns_eval": int(EVAL.shape[1] - 2),
    "source_counts_sft": counts(SFT, "source"),
    "source_counts_eval": counts(EVAL, "source"),
    "task_counts_sft": counts(SFT, "task_id"),
    "task_counts_eval": counts(EVAL, "task_id"),
    "sft_groups": int(SFT.split_group_id.nunique()),
    "eval_groups": int(EVAL.split_group_id.nunique()),
    "cross_split_overlap": overlap,
    "exact_qa_tuples_shared_across_splits": len(sft_qa & eval_qa),
    "eval_rows_covered_by_prompt_prior": int(covered.sum()),
    "prompt_prior_coverage": float(covered.mean()),
    "prompt_prior_accuracy_on_covered": float((EVAL.loc[covered, "prompt_only_prediction"] == EVAL.loc[covered, "answer"]).mean()),
    "prompt_prior_by_task": prompt_prior_by_task,
    "blank_question_rows_sft": int((SFT.question.fillna("").str.len() == 0).sum()),
    "blank_question_rows_eval": int((EVAL.question.fillna("").str.len() == 0).sum()),
    "blank_question_tasks": sorted(EVAL.loc[EVAL.question.fillna("").str.len() == 0, "task_id"].unique()),
    "manifest_filename_mismatch": {
        "eval_manifest_names": ["splits/processbench_eval.jsonl", "splits/processbench_eval.parquet"],
        "actual_names": ["splits/processdata_eval.jsonl", "splits/processdata_eval.parquet"],
    },
    "representative_rows": int(len(representative)),
    "representative_sha256": hashlib.sha256(representative_path.read_bytes()).hexdigest(),
}
(ROOT / "audit_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(summary, ensure_ascii=False, indent=2))
