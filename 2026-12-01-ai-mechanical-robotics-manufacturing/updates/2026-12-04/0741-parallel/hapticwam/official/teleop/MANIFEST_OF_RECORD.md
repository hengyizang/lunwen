# Manifest of record

Three manifest generations exist across the HapticWAM release. Use this one:

> **`manifests_v6.tar` → `manifests/all.jsonl`, 1,115 rows.**
> This is the teleoperation set the paper's teacher was trained on:
> **790 episodes** from the `tasks/` view plus **325 episodes** from `batch_20260822`.

## All three, and what each is

| Manifest | Rows | Where | What it indexes |
|---|---|---|---|
| **`manifests_v6.tar` → `all.jsonl`** | **1,115** | here | **the manifest of record** — the 8 task shards (790) + `batch_20260822.tar.zst` (325). The teacher's training set. |
| `manifests.tar` → `all.jsonl` | 790 | here | the pre-batch view: the 8 task shards only. Kept because the v4/v5 numbers and the frozen 78-episode val split are defined against it. |
| `manifests_r3.tar` → `all_r3.jsonl` | 1,238 | [`armteam/hapticwam-rollouts`](https://huggingface.co/datasets/armteam/hapticwam-rollouts) | the DAgger round-3 set: the 1,115 teleop episodes plus 123 **policy rollout** episodes. The rollouts are not teleoperation and are not in this repo. |

## Consequences

- Training the teacher as the paper does: unpack the eight task shards **and**
  `batch_20260822.tar.zst`, then use `manifests_v6.tar`. Asserting `n == 1115` after
  normalisation is the correct check.
- Reproducing the earlier 790-episode offline tables: use `manifests.tar` and skip the batch.
- Anything with `_rollout` in its path comes from `hapticwam-rollouts`, never from here.
- The validation split is the same 78 episodes in both the 790 and 1,115 views. It was frozen
  at the v4 view and never re-drawn, so numbers across the two views are comparable on val.
