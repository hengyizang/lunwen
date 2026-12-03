# Transfer prediction arrays

These are group-id predictions, not probabilities.

- `results_v2/transfer/preds/{source}_{model}_seed{seed}.npz`: source is `cwru` or `pu`.
- `results_v2/transfer/preds_seu/{model}_seed{seed}.npz`: source is `seu`.
- Each array key is `{target}_k{k}`.
- The value is a 1-D int array. Position i is the predicted group of evaluation window i.
- Group ids are 0=N, 1=IR, 2=B, 3=OR.
- For a PU source, the evaluation pool keeps only groups 0, 1 and 3. The saved `eval_truth_*_013.npy` files are those labels, in the same order, and do not contain file names.
- For other sources, use the matching `eval_truth_{target}_{groups}.npy` when it exists.
- The model name in the filename is the code name. `MyModel` is MLBA-Net.
- These arrays do not contain window IDs. Rebuilding the ID order requires the excluded cache and `load_target`.
