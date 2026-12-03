# C-PHAST representative artifact provenance

Source dataset: <https://huggingface.co/datasets/cvc-lab/c-phast-artifacts>

Pinned revision: `95c7a51a2304bf5f20ae97a99b54dd7022bb4c8f`

License declared by source dataset: Apache-2.0.

Original files were downloaded from `resolve/<pinned revision>/...`. The official manifest and hashes are retained. The 50-row CSV is a deterministic representative extract from `battery_states.parquet`: row indices are `round(i*(n-1)/49)` for `i=0..49`; the device `identifiers` field and redundant per-battery duplicates were omitted; `elapsed_s=(time_ns-time_ns[0])/1e9` was added. No interpolation or value imputation was performed.

This subset is for inspection only and is not a replacement for the complete 914 MB release or the frozen benchmark inputs/checkpoints.
