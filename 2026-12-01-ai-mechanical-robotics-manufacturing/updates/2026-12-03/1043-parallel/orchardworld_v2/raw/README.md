# OrchardWorld-Sim: simulated apple-orchard interaction data and trained models

Data and trained models for the paper "OrchardWorld-Sim: Physics-Grounded Action-Conditioned World Models for Robotic Apple Harvesting in Digital Orchards" (R. Sapkota, K. I. Roumeliotis). Code: https://github.com/SustainableFieldRoboticsLab/OrchardWorld. All data are simulated (OrchardBench on NVIDIA Newton).

| File | Contents (paths relative to the repository root) |
|---|---|
| `orchardworld_rollouts_main_and_counterfactual.tar` | `results/collect/shards/` (randomized-action rollouts, 340 tree-generation seeds) and `results/cf/shards/` (checkpoint-restored counterfactual rollouts, 3,697 seven-trial groups) |
| `orchardworld_dataset_arrays.tar` | `results/dataset/`: decision table (`table.csv`, 21,943 logged decisions), RGB-D, state and outcome arrays, and frozen V-JEPA 2 features |
| `orchardworld_model_checkpoints.tar` | `results/runs/<variant>_s<seed>/best.pt` for the world-model variants full, rgbd, rgb, rgb_state, no_action, tdmpc, vjepa and fullcf (seeds 0-2); `results/revision2/nodyn/root/runs/full_s<seed>/best.pt` (world model trained with the outcome terms only, seeds 0-2); `results/revision2/gbm/models.pkl` (gradient-boosted trees, scikit-learn 1.9.1) |
| `orchardworld_twostep_counterfactual_rollouts.tar` | `results/revision2/cf2/shards/`: two-step checkpoint-restored rollouts (15 batches; 267 complete groups from 14 tree-generation seeds; every reposition followed by each pick) |
| `orchardworld_prediction_dumps.tar` | `results/revision2/dumps/`: predictions of all models on the validation, test and counterfactual sets |
| `SHA256SUMS.txt` | SHA-256 checksums of the archives |

Extract each archive at the root of a clone of the code repository:

```bash
tar -xf <archive>.tar
sha256sum -c SHA256SUMS.txt
```

The per-job result files, summaries and analysis scripts are in the code repository. License: CC BY 4.0.
