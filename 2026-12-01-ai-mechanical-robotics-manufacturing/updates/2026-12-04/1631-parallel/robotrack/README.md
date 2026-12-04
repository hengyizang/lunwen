---
pretty_name: RoboTrack-Bench
license: other
license_name: odc-by-annotations-source-terms-videos
task_categories:
- robotics
tags:
- point-tracking
- tracking-any-point
- benchmark
- video
- manipulation
size_categories:
- n<1K
configs:
- config_name: default
  data_files:
  - split: test
    path:
    - metadata.jsonl
    - "*/video.mp4"
    - "*/point_tracks_preview.mp4"
---

# RoboTrack-Bench

[Vincent Shao](https://vincentshao32.github.io/)<sup>1,2</sup>, [Max Argus](https://maxargus.com/)<sup>1</sup>, [Winson Han](https://www.winsonhan.com/)<sup>1</sup>, [Eli VanderBilt](https://www.elivanderbilt.com/)<sup>1</sup>, [Carissa Schoenick](https://www.linkedin.com/in/carissaschoenick/)<sup>1</sup>, [Ali Farhadi](https://homes.cs.washington.edu/~ali/)<sup>2</sup>, [Ranjay Krishna](https://www.ranjaykrishna.com/index.html)<sup>2</sup>, [Zhongzheng Ren](https://jason718.github.io/)<sup>1,3</sup>, [Jae Sung Park](https://jaesungpark96.github.io/)<sup>1</sup>

<sup>1</sup>Ai2 (Allen Institute for AI), <sup>2</sup>University of Washington, <sup>3</sup>University of North Carolina at Chapel Hill

RoboTrack-Bench is a benchmark for point tracking on real manipulation video. It has 307 clips of robots and people
handling objects, with 2,522 hand-annotated point tracks. Each track gives a point's position and visibility in every
frame. Clips average 223 frames, and 57% of the points are occluded at least once.

## Quick Links
- 💻 Code: [allenai/robotrack](https://github.com/allenai/robotrack)
- 🤖 Models: [RoboTracker](https://huggingface.co/allenai/RoboTracker), [RoboTracker-Warp](https://huggingface.co/allenai/RoboTracker-Warp) (non-commercial)
- 📂 Datasets: [RoboTrack-Bench](https://huggingface.co/datasets/allenai/RoboTrack-Bench) (evaluation), [RoboTrack-15M](https://huggingface.co/datasets/allenai/RoboTrack-15M) (training)
- 🌐 Project page: [robotrack.allen.ai](https://robotrack.allen.ai)
- 📃 Paper: [arXiv:2611.35306](https://arxiv.org/abs/2611.35306)
- 🎥 Blog: [allenai.org/blog/robotrack](https://allenai.org/blog/robotrack)

## Contents

| Source | Clips | Points | Who acts | Cameras |
|---|---|---|---|---|
| [DROID](https://droid-dataset.github.io) | 167 | 1,300 | Franka arm | 115 third-person, 52 wrist |
| [MolmoAct2](https://huggingface.co/allenai/MolmoAct2-BimanualYAM-Dataset) | 48 | 520 | bimanual YAM (24), SO-100 (24) | 37 third-person, 11 wrist |
| [EgoVerse](https://egoverse.ai/) | 50 | 506 | EVA robot (25), human hands (25) | 25 third-person, 25 head-mounted |
| [Ego-Exo4D](https://ego-exo4d-data.org) | 42 | 196 | human hands | 21 third-person, 21 head-mounted |
| **Total** | **307** | **2,522** | | |

**Ego-Exo4D videos.** With Ego-Exo4D access, get the videos of the 42 Ego-Exo4D clips with the script in the code
repository:

```bash
egoexo -o /path/to/egoexo4d --parts takes --uids $(cat robotrack/egoexo4d_take_uids.txt)
python -m robotrack.egoexo4d --egoexo-root /path/to/egoexo4d --out data/RoboTrack-Bench
```

## Results

AJ on each video source, with the number of clips in parentheses. Each score is the mean over that source's clips. The best score in each column is bold and the second best is underlined. Every model was evaluated by us with the protocol under [Evaluation](#evaluation). Under training data, 15k and 15M are real videos pseudo-labelled by CoTracker3 and BootsTAPNext, and mix is AllTracker's second-stage mix of point-tracking and optical-flow datasets.

| Model | Training data | DROID<br>Franka (167) | MolmoAct2<br>YAM (24) | MolmoAct2<br>SO-100 (24) | EgoVerse<br>EVA (25) | EgoVerse<br>human (25) | Ego-Exo4D<br>human (42) | All (307) |
|---|---|---|---|---|---|---|---|---|
| CoTracker3 (offline) | Kubric | 60.00 | 68.32 | 58.09 | 61.78 | 58.28 | 54.67 | 59.77 |
| CoTracker3 (offline) | Kubric+15k | 60.15 | 66.76 | 57.82 | 63.07 | 60.95 | 56.23 | 60.25 |
| CoTracker3 (online) | Kubric+15k | 61.76 | 68.30 | 59.15 | 64.49 | 62.66 | 57.77 | 61.82 |
| TAPNext | Kubric | 56.63 | 59.10 | 53.90 | 55.14 | 47.97 | 51.34 | 55.06 |
| BootsTAPNext | Kubric+15M | 62.32 | 64.00 | 59.03 | 59.36 | 50.94 | 55.96 | 60.15 |
| AllTracker | Kubric | 60.19 | 68.66 | 61.10 | 66.71 | <u>62.78</u> | 58.06 | 61.37 |
| AllTracker | Kubric+mix | 61.97 | 68.88 | 61.41 | 66.21 | **62.87** | 59.60 | 62.56 |
| CoWTracker | Kubric | <u>64.42</u> | 69.22 | <u>63.22</u> | 66.43 | 60.95 | 59.20 | <u>63.87</u> |
| RoboTracker | Kubric+mix+RoboTrack-15M | 63.16 | <u>69.75</u> | 61.20 | <u>67.39</u> | 62.37 | <u>60.26</u> | 63.40 |
| RoboTracker-Warp | Kubric+RoboTrack-15M | **66.82** | **71.25** | **64.20** | **69.37** | 62.41 | **60.75** | **65.98** |

## Evaluation

```bash
git clone https://github.com/allenai/robotrack.git && cd robotrack && pip install -e .
python -m robotrack.eval_alltracker --checkpoint robotracker --data-root data/RoboTrack-Bench --download \
    --out results/robotracker.json
```

**Protocol:**
- **Queries:** each point is queried at its first visible frame and scored on the frames after it (TAP-Vid "first"
  mode).
- **Metrics:** average Jaccard (AJ), position accuracy (<δavg) and occlusion accuracy (OA), with coordinates scaled to
  256×256. Scores are computed per clip and averaged over clips.

**Execution environment:**
- **Data:** the videos and annotations in this repository. The Ego-Exo4D clips are not redistributed: accept the
  Ego-Exo4D licence, download the source takes and rebuild the clips with the script under [Contents](#contents).
- **Evaluation code:** the scripts in the code repository. Use them instead of older upstream evaluation code, which
  can score a point against another point's query frame when a clip's points are not in start-frame order.
- **Model settings:** each tracker runs at its authors' inference resolution and settings: 384×512 for AllTracker and
  CoTracker3, 336×560 for CoWTracker and 256×256 for TAPNext.
- **Software:** Python and PyTorch with CUDA, plus each tracker's own dependencies.
- **Hardware:** one NVIDIA GPU. AllTracker-family models need about 16 GB of GPU memory and CoWTracker-family models
  up to about 49 GB on the longest clips.
- **Reproducibility:** on the hosted clips, scores reproduce to about 0.01 AJ. The rebuilt Ego-Exo4D clips are
  re-encoded and score slightly higher, which raises the overall score by about 0.1 AJ.

## Format

```
<clip>/video.mp4            RGB video
<clip>/point_tracks.npz     trajs_2d      float32 [T, N, 2]   x, y in video pixels
                            visibility    float32 [T, N]      1 = visible, 0 = occluded
                            query_frames  int32   [N]         each point's first visible frame
<clip>/point_tracks_preview.mp4   the video with its ground-truth tracks drawn (for browsing; not for Ego-Exo4D clips).
                            A point is drawn while it is visible; the labels hold no position while it is occluded
egoexo4d_clips.csv          the Ego-Exo4D clips: source take, camera and frame range
metadata.jsonl              one row per clip with a video, for the dataset viewer
```

## Uses

### Intended scope

RoboTrack-Bench measures 2D point tracking (Tracking Any Point) on real manipulation video: given a video and a query
point, predict the point's position in every later frame and whether it is visible. It targets the settings robot
pipelines meet: robot arms, grippers, human hands and the objects they handle, seen from third-person, wrist and
head-mounted cameras, with frequent occlusion by the manipulator. It covers four robot embodiments (Franka, bimanual
YAM, SO-100, EVA) and human hands.

### Out-of-scope uses

RoboTrack-Bench should not be used to judge tracking outside manipulation video: general video (use TAP-Vid DAVIS or
Kinetics), driving or outdoor scenes, or 3D tracking. Its scores can misrepresent a model in three cases:
- **Static and background points:** annotators labelled only points that move, so tracking of the static scene is not
  measured.
- **Underrepresented content:** deformable objects and tool use appear rarely, and 167 of the 240 robot clips show a
  Franka arm.
- **Long videos:** clips average 223 frames, so the scores say little about tracking over minutes.

### Misuse warnings

A high score shows accurate point tracking on these 307 indoor manipulation videos. It does not show that a tracker is
reliable on all real robot video, in other settings or on other robots, or that it is safe to use in robot control. It
does not show that a robot using the tracks will perform tasks better, and it says nothing about speed or real-time
use. Differences of a few tenths of AJ between models are within noise and should not be reported as one model being
better.

## How it was made

- **Data sources:** clips are short action segments cut from the four public datasets under [Contents](#contents),
  picked for diversity in scenes, actions, embodiments and camera viewpoints. For parts of DROID and Ego-Exo4D, the
  synchronized egocentric and exocentric recordings of the same interaction are both included (33 pairs). Source
  licences are under [License](#license).
- **Task formulation:** each test item is a video and a query point (its pixel position in its first visible frame),
  and the model outputs the point's 2D position and visibility in every later frame. This is the TAP-Vid "first"
  mode, so scores use the same task and metrics as existing point-tracking benchmarks. A clip has 8.2 points on
  average.
- **Annotation:** points were annotated by hand. Annotators labelled only moving points, mostly on the manipulator and
  the objects it handles, because third-person robot video is mostly static background. Visibility is labelled in
  every frame because the manipulator often hides the points it handles.
- **Review:** clips were reviewed against tracker predictions. Mislabelled points were fixed or removed, and a few clips
  were dropped.

## Considerations

### Bias and limitations

- **Embodiments:** the robot clips lean towards the Franka arm (167 of 240 robot clips, all from DROID). Other robots
  appear in fewer clips: YAM, SO-100 and EVA.
- **Scenes:** clips show indoor tabletop and household manipulation in labs, offices and homes. Outdoor, mobile and
  industrial settings are not covered, and some clips show the same scene from paired cameras.
- **Geography:** the videos come from research datasets recorded in a limited number of countries, so other home
  types, objects, lighting and regions are underrepresented. We did not analyze where each clip was recorded.
- **People:** the 67 human clips (Ego-Exo4D, EgoVerse) show hands and sometimes bodies. The annotations cover only
  points on hands and objects, and the benchmark has no labels for people. No demographic information was collected
  or analyzed, so tracking accuracy across skin tones, ages or body types is not measured.
- **Language:** the benchmark has no text, so it has no language coverage.
- **Occlusion:** 57% of points are occluded at least once, often by the manipulator itself, so occlusion handling
  weighs heavily in the scores.
- **Annotation precision:** labels were placed by hand, and point placement on textureless surfaces is uncertain by a
  few pixels.

### Data contamination risks

The videos are clips from public datasets, so a model trained on DROID, MolmoAct2, EgoVerse or Ego-Exo4D may have seen
the footage. The point tracks are new annotations. They are public and there is no hidden test set, so a later model
could train on them.

RoboTracker and RoboTracker-Warp add only simulated data (RoboTrack-15M and Kubric) to their base models. The base
models' training data is synthetic except for real driving video with optical-flow labels (HD1K, KITTI) in
AllTracker's mix, and none of it comes from the benchmark's sources. We have not checked overlap with other models'
training data: trackers trained on real video, for example with pseudo-labels on large video collections, may have
seen the source footage.

Anyone training on the source datasets should exclude the benchmark's clips. The Ego-Exo4D takes are listed in
`egoexo4d_clips.csv`.

### Saturation and validity limits

- **Saturation:** the benchmark is far from saturated. The best model we tested reaches 66.0 AJ, and gains between
  recent trackers are about 1 to 3 AJ.
- **Ways to game it:** training or tuning on the source videos or on the annotations; choosing checkpoints,
  visibility thresholds or other settings by benchmark score, which the small size (307 clips, one test split) makes
  easy to overfit; and trading visibility decisions, since calling uncertain points visible or occluded moves
  occlusion accuracy and AJ in opposite directions. Predicting no motion earns little, because only about 1.5% of
  points move less than one pixel.

## Benchmark Details

- **Developers and maintainers:** developed by Ai2 with the University of Washington (authors above). Maintained by
  Ai2.
- **Version and release date:** first public release, 23 November 2026. The labels were finalized on 22 November 2026
  and are the ones used in the paper.

## Attribution

This benchmark incorporates robotics manipulation videos from the following third-party sources:
- DROID provided by the HuggingFace team under the MIT license
- EgoVerse provided by the contributing institutions in the EgoVerse consortium under the CC BY-SA 4.0 license
- EgoExo4D provided by the Ego-Exo4D team under the Ego-Exo4D license. We provide the video name/ID and timestamps. To use the videos, please download them directly from the source

## License

- **Our annotations** (`point_tracks.npz`, `egoexo4d_clips.csv`): [ODC-BY](https://opendatacommons.org/licenses/by/1-0/).
- **Videos** keep the terms of their sources:
  - DROID: CC-BY-4.0.
  - MolmoAct2: Apache 2.0.
  - EgoVerse: CC-BY-SA-4.0.
  - Ego-Exo4D: the Ego-Exo4D licence.

The benchmark is intended for research and educational use in accordance with Ai2's
[Responsible Use Guidelines](https://allenai.org/responsible-use).

## Citation

```bibtex
@article{robotrack,
  title   = {RoboTrack: Point Tracking for Real-World Robotic Manipulation},
  author  = {Shao, Vincent and Argus, Max and Han, Winson and VanderBilt, Eli and Schoenick, Carissa and Farhadi, Ali and Krishna, Ranjay and Ren, Zhongzheng and Park, Jae Sung},
  journal = {arXiv preprint arXiv:2611.35306},
  year    = {2026}
}
```

Please also cite the source datasets you use.
