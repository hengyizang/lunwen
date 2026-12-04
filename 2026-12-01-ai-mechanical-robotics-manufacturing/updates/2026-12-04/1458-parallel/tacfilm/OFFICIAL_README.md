---
task_categories:
- robotics
tags:
- robotics
- franka
- tactile
- rlds
- openvla
pretty_name: TacFiLM Dataset
size_categories:
- n<1K
license: cc-by-4.0
---

# TacFiLM Dataset

Real-world Franka Emika Panda demonstrations for four contact-rich manipulation tasks. The data includes agentview RGB images, two DIGIT tactile image streams, proprioceptive state, and language instructions. All four datasets are stored in [RLDS](https://github.com/google-research/rlds) / TensorFlow Datasets format, so they work with OpenVLA- and Octo-style training pipelines.

This dataset accompanies the paper [*Tactile Modality Fusion for Vision-Language-Action Models*](https://doi.org/10.1007/978-3-032-37092-1_2) (ECCV 2026).

## Datasets

| Dataset | Task instruction | Train episodes | Val episodes | Size |
|---|---|---|---|---|
| `circle_m_peg_insert` | "Insert the peg in the black and green base." (medium circular peg, 3mm clearance) | 51 | 11 | 1.3 GB |
| `circle_l_peg_insert` | "Insert the peg in the black and green base." (large circular peg, 2mm clearance) | 81 | 21 | 2.4 GB |
| `usb_cable_plug` | "Plug the usb cable into the black and green base." | 81 | 21 | 2.2 GB |
| `open_drawer` | "Hook the gripper under the green lip of the top drawer and pull it open." | 66 | 16 | 3.2 GB |


## Data format

Each episode has the standard RLDS structure, and all four datasets share the same schema:

| Key | Shape / dtype | Description |
|---|---|---|
| `steps/observation/image` | 224×224×3 uint8 | Main camera RGB |
| `steps/observation/tactile_primary` | 384×288×3 uint8 | Main tactile image |
| `steps/observation/tactile_secondary` | 384×288×3 uint8 | Second tactile image, recorded 5 frames after `tactile_primary` |
| `steps/observation/state` | (7,) float32 | `[x, y, z, roll, pitch, yaw, gripper_width]`: EEF position (m), EEF orientation as Euler angles (rad), gripper width (m) |
| `steps/action` | (7,) float32 | `[dx, dy, dz, droll, dpitch, dyaw, gripper]`: per-step delta EEF position (m), delta EEF rotation (rad), gripper command (-1 = open, +1 = close) |
| `steps/language_instruction` | string | Natural-language task instruction |
| `steps/language_embedding` | (512,) float32 | [Universal Sentence Encoder](https://tfhub.dev/google/universal-sentence-encoder-large/5) embedding of the instruction |
| `steps/reward` | float32 | 1 on the last 10 steps of every episode, 0 otherwise (all episodes are successful demonstrations) |
| `steps/discount` | float32 | Always 1.0 (RLDS placeholder; unused for imitation learning) |
| `steps/is_first` / `is_last` / `is_terminal` | bool | Standard RLDS episode flags |
| `episode_metadata/file_path` | string | Path of the original raw recording |

## Loading

Requires `tensorflow` and `tensorflow-datasets`.

```python
from huggingface_hub import snapshot_download
import tensorflow_datasets as tfds

path = snapshot_download(repo_id="cmori7/TacFiLM-dataset", repo_type="dataset",
                         allow_patterns="usb_cable_plug/*")  # or omit to fetch all four

builder = tfds.builder_from_directory(f"{path}/usb_cable_plug/1.0.0")
ds = builder.as_dataset(split="train")   # splits: "train", "val"

for episode in ds.take(1):
    for step in episode["steps"]:
        image   = step["observation"]["image"]
        tactile = step["observation"]["tactile_primary"]
        action  = step["action"]
```


## Using with TacFiLM

Dataset config entries (`configs.py`):

```python
for name in ["circle_m_peg_insert", "circle_l_peg_insert", "usb_cable_plug", "open_drawer"]:
    OXE_DATASET_CONFIGS[name] = {
        "image_obs_keys": {"primary": "image", "secondary": None, "wrist": None},
        "depth_obs_keys": {"primary": None, "secondary": None, "wrist": None},
        "tactile_obs_keys": {"primary": "tactile_primary", "secondary": "tactile_secondary"},
        "state_obs_keys": ["state"],
        "state_encoding": StateEncoding.POS_EULER,  # xyz + rpy + gripper (7-D)
        "action_encoding": ActionEncoding.EEF_POS,  # delta xyz + delta rpy + gripper
    }
```


Standardization transform (`transforms.py`):

```python
def franka_tactile_transform(trajectory):
    # gripper action: -1 (open) ... 1 (close) --> clip to [0, 1], invert --> 1 = open, 0 = close
    gripper_action = invert_gripper_actions(tf.clip_by_value(trajectory["action"][:, -1:], 0, 1))
    trajectory["action"] = tf.concat([trajectory["action"][:, :6], gripper_action], axis=1)
    trajectory["observation"]["EEF_state"] = trajectory["observation"]["state"][:, :6]
    trajectory["observation"]["gripper_state"] = trajectory["observation"]["state"][:, -1:]
    return trajectory

for name in ["circle_m_peg_insert", "circle_l_peg_insert", "usb_cable_plug", "open_drawer"]:
    OXE_STANDARDIZATION_TRANSFORMS[name] = franka_tactile_transform
```

## Citation

```bibtex
@inbook{Morissette_2026,
  title     = {Tactile Modality Fusion for Vision-Language-Action Models},
  author    = {Morissette, Charlotte and Abyaneh, Amin and Chang, Wei-Di and Houssaini, Anas and Meger, David and Lin, Hsiu-Chin and Tremblay, Jonathan and Dudek, Gregory},
  booktitle = {Computer Vision -- ECCV 2026},
  series    = {Lecture Notes in Computer Science},
  publisher = {Springer Nature Switzerland},
  year      = {2026},
  pages     = {21--40},
  doi       = {10.1007/978-3-032-37092-1_2},
  isbn      = {9783032370921},
  issn      = {1611-3349}
}
```