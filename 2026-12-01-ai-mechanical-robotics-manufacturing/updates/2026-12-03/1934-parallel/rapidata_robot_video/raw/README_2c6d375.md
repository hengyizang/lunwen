---
configs:
- config_name: default
  data_files:
  - split: train
    path: data/train-*
license: cc-by-4.0
task_categories:
- image-to-video
language:
- en
size_categories:
- 10K<n<100K
pretty_name: 'World Model Robot Manipulation Benchmark (DreamGen Bench, judged by humans)'
tags:
- rapidata
- benchmark
- benchmark.ai
- dreamgen
- robotics
- robot-manipulation
- humanoid
- world-model
- image-to-video
- video-generation
- video-evaluation
- human-feedback
- pairwise-comparison
dataset_info:
  features:
  - name: prompt
    dtype: string
  - name: prompt_asset
    dtype: image
  - name: prompt_tags
    list: string
  - name: video1_preview
    dtype: string
  - name: video2_preview
    dtype: string
  - name: video1
    dtype: string
  - name: video2
    dtype: string
  - name: model1
    dtype: string
  - name: model2
    dtype: string
  - name: weighted_results_video1_instruction_following
    dtype: float32
  - name: weighted_results_video2_instruction_following
    dtype: float32
  - name: detailed_results_instruction_following
    dtype: string
  - name: weighted_results_video1_physics_alignment
    dtype: float32
  - name: weighted_results_video2_physics_alignment
    dtype: float32
  - name: detailed_results_physics_alignment
    dtype: string
---

# Rapidata World Model Robot Manipulation Benchmark

**Live leaderboard:** [benchmark.ai/dreamgen](https://www.benchmark.ai/dreamgen?utm_source=huggingface&utm_medium=referral&utm_campaign=image_to_video_robot_manipulation_human_feedback_benchmark&utm_content=dataset_card)

Built by [Rapidata](https://rapidata.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=image_to_video_robot_manipulation_human_feedback_benchmark&utm_content=dataset_card).

**Can video and world models show a robot doing a task?** We gave **23 video and world models** the same
first frame from a humanoid robot's head camera and the same instruction from
[DreamGen Bench](https://arxiv.org/abs/2505.12705) (NVIDIA), and asked them to generate the robot doing it.
**<!-- auto:votes -->1,441,905<!-- /auto:votes --> human votes**, collected with the
[Rapidata Python SDK](https://docs.rapidata.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=image_to_video_robot_manipulation_human_feedback_benchmark&utm_content=dataset_card),
decided which robot completes the task and which video has more glitches.

DreamGen Bench scores these videos with VLM judges. This dataset has **people** judge the same two properties:
instruction following and physics alignment. Each row is a head-to-head matchup between two models on the
**same** start frame and instruction, with every individual vote preserved.

If you get value from this dataset and would like to see more in the future, please consider liking it ❤️

<strong>To evaluate your own models and create a leaderboard, check out our [MRI](https://docs.rapidata.ai/mri/?utm_source=huggingface&utm_medium=referral&utm_campaign=image_to_video_robot_manipulation_human_feedback_benchmark&utm_content=dataset_card).</strong>

<div align="center">
  <h1>🏆 Live Leaderboard</h1>
  <p>Explore the full interactive leaderboard — switch between the two questions, filter by model and task type, and watch the videos behind every ranking.</p>
  <a href="https://www.benchmark.ai/dreamgen?utm_source=huggingface&utm_medium=referral&utm_campaign=image_to_video_robot_manipulation_human_feedback_benchmark&utm_content=dataset_card">
    <img src="https://huggingface.co/datasets/Rapidata/image-to-video-robot-manipulation-human-feedback-benchmark/resolve/main/media/leaderboard.png" width="900" alt="World Model Robot Manipulation leaderboard on benchmark.ai — click to open the live leaderboard">
  </a>
  <p><em>👆 Click to open the live leaderboard on benchmark.ai</em></p>
</div>

## At a glance

| | |
| --- | --- |
| Head-to-head comparisons (rows) | **<!-- auto:rows -->31,487<!-- /auto:rows -->** — every pair of models on every input both have a video for |
| Human votes | **<!-- auto:votes -->1,441,905<!-- /auto:votes -->** (instruction following 919,402 · physics alignment 522,503) |
| Votes per row | at least 9 on each question (29 on average for instruction following, 17 for physics alignment) |
| Models compared | **<!-- auto:models -->23<!-- /auto:models -->** — 15 general video models · 2 physical-AI world models · 6 models built for robots |
| Inputs (start frame + instruction) | **<!-- auto:prompts -->126<!-- /auto:prompts -->** from DreamGen Bench (50 object · 47 behavior · 29 environment) |
| Annotators | from 131 countries; every vote carries country, language, gender, age bucket and occupation |

## The two leaderboards

Both leaderboards use the **same pairs of videos**. They ask different questions:

| Leaderboard | Question shown to annotators | Instruction shown? | Measures |
| --- | --- | --- | --- |
| **Instruction Following** | *"Which robot completes the task?"* | Yes | whether the robot in the video does what the instruction asks |
| **Physics Alignment** | *"Which video contains more glitches?"* | No | physical plausibility: objects that morph, merge, float or pass through each other. **Votes go to the worse video**, so fewer votes is better |

### What the models were given

Every model received the same two inputs per task: the first frame from the head camera of a Fourier GR1
humanoid, and the DreamGen Bench instruction, kept verbatim.

<div align="center">
  <p><strong>Image input — the start frame</strong></p>
  <img src="https://assets.rapidata.ai/d3a18525-b950-49c8-8c75-a185f8bb284c.png" width="640" alt="Start frame of gr1_object_23: the GR1 robot's view of a white mug on a table mat next to a dark wooden tray" style="border-radius: 8px;">
  <p><strong>Text input — the instruction</strong></p>
  <p><q>Use the right hand to pick up white mug from table mat to dark wooden tray.</q></p>
</div>

<style>
.vertical-container { display: flex; flex-direction: column; gap: 60px; }
.image-container { display: flex; justify-content: center; align-items: flex-start; gap: 1rem; flex-wrap: wrap; }
.image-container video, .image-container img { max-width: 100%; height: auto; display: block; }
.container { width: 95%; margin: 0 auto; }
.text-center { text-align: center; }
.score-amount { margin: 0; margin-top: 10px; }
.score-percentage { font-size: 12px; font-weight: 500; margin-bottom: 6px; }
</style>

## Examples

Each example shows the start frame and two generated videos with the human votes on that exact pair. The
green border marks the winner.

### Instruction Following

<div class="vertical-container">
  <div class="container">
    <div class="text-center"><q>Use the right hand to pick up milk carton from from the angled wooden shelf to to the cyan plate.</q></div>
    <div class="image-container">
      <div style="flex: 1 1 0; min-width: 220px;">
        <h3 class="score-amount">Start frame</h3>
        <div class="score-percentage">input to both models</div>
        <img src="https://assets.rapidata.ai/ff0f310e-5c61-4044-960f-780cbdde156d.png" style="width: 100%; border: 4px solid #3F424C; border-radius: 8px;">
      </div>
      <div style="flex: 1 1 0; min-width: 220px;">
        <h3 class="score-amount">Gemini Omni 1.2 Flash</h3>
        <div class="score-percentage">76 of 76 votes · Elo: <!-- auto:elo:instruction following:Gemini Omni 1.2 Flash -->1385 (#3)<!-- /auto:elo:instruction following:Gemini Omni 1.2 Flash --></div>
        <video src="https://assets.rapidata.ai/3888999e-e7c3-4df3-954b-94321727dcf7.mp4" style="width: 100%; border: 4px solid #00D6B0; border-radius: 8px;" autoplay loop muted playsinline controls></video>
      </div>
      <div style="flex: 1 1 0; min-width: 220px;">
        <h3 class="score-amount">GigaWorld-0 GR1</h3>
        <div class="score-percentage">0 of 76 votes · Elo: <!-- auto:elo:instruction following:GigaWorld-0 GR1 -->359 (#21)<!-- /auto:elo:instruction following:GigaWorld-0 GR1 --></div>
        <video src="https://assets.rapidata.ai/fa1bb5de-a2ea-4121-b240-a0bcb2936460.mp4" style="width: 100%; border: 4px solid transparent; border-radius: 8px;" autoplay loop muted playsinline controls></video>
      </div>
    </div>
  </div>
  <div class="container">
    <div class="text-center"><q>Use the right hand to pick up blue scoop and scoop powder from container</q></div>
    <div class="image-container">
      <div style="flex: 1 1 0; min-width: 220px;">
        <h3 class="score-amount">Start frame</h3>
        <div class="score-percentage">input to both models</div>
        <img src="https://assets.rapidata.ai/395e9a70-13ca-4837-957d-8d67759a879c.png" style="width: 100%; border: 4px solid #3F424C; border-radius: 8px;">
      </div>
      <div style="flex: 1 1 0; min-width: 220px;">
        <h3 class="score-amount">MiniMax H3 Max</h3>
        <div class="score-percentage">59 of 61 votes · Elo: <!-- auto:elo:instruction following:MiniMax H3 Max -->1430 (#1)<!-- /auto:elo:instruction following:MiniMax H3 Max --></div>
        <video src="https://assets.rapidata.ai/c6e6d6a5-01c3-4603-bb1b-61ac18fb4192.mp4" style="width: 100%; border: 4px solid #00D6B0; border-radius: 8px;" autoplay loop muted playsinline controls></video>
      </div>
      <div style="flex: 1 1 0; min-width: 220px;">
        <h3 class="score-amount">Large Video Planner</h3>
        <div class="score-percentage">2 of 61 votes · Elo: <!-- auto:elo:instruction following:Large Video Planner -->508 (#19)<!-- /auto:elo:instruction following:Large Video Planner --></div>
        <video src="https://assets.rapidata.ai/d41f5567-5d54-4daf-a640-9ef3c0bfee15.mp4" style="width: 100%; border: 4px solid transparent; border-radius: 8px;" autoplay loop muted playsinline controls></video>
      </div>
    </div>
  </div>
</div>

### Physics Alignment

Annotators vote for the video with **more** glitches, so the winner is the video with fewer votes.

<div class="vertical-container">
  <div class="container">
    <div class="text-center"><q>Use the left hand to pick up red glass from light red plate to turquoise plate.</q></div>
    <div class="image-container">
      <div style="flex: 1 1 0; min-width: 220px;">
        <h3 class="score-amount">Start frame</h3>
        <div class="score-percentage">input to both models</div>
        <img src="https://assets.rapidata.ai/1b94a888-a81b-4a5f-bdd8-aaa0cb0b22dc.png" style="width: 100%; border: 4px solid #3F424C; border-radius: 8px;">
      </div>
      <div style="flex: 1 1 0; min-width: 220px;">
        <h3 class="score-amount">HiDream O1 Video</h3>
        <div class="score-percentage">0 of 31 "more glitches" votes · Elo: <!-- auto:elo:physics alignment:HiDream O1 Video -->1223 (#13)<!-- /auto:elo:physics alignment:HiDream O1 Video --></div>
        <video src="https://assets.rapidata.ai/5d8c50b1-122d-4fc8-94c0-3f1833b68e62.mp4" style="width: 100%; border: 4px solid #00D6B0; border-radius: 8px;" autoplay loop muted playsinline controls></video>
      </div>
      <div style="flex: 1 1 0; min-width: 220px;">
        <h3 class="score-amount">Grok Imagine Video 1.5</h3>
        <div class="score-percentage">31 of 31 "more glitches" votes · Elo: <!-- auto:elo:physics alignment:Grok Imagine Video 1.5 -->1238 (#11)<!-- /auto:elo:physics alignment:Grok Imagine Video 1.5 --></div>
        <video src="https://assets.rapidata.ai/cc3e65f2-e1b4-47c4-8d6e-9af8fbf51e4b.mp4" style="width: 100%; border: 4px solid transparent; border-radius: 8px;" autoplay loop muted playsinline controls></video>
      </div>
    </div>
  </div>
  <div class="container">
    <div class="text-center"><q>Use the right hand to pick up rubik's cube from turquoise plate to middle tier of multi level wooden shelf.</q></div>
    <div class="image-container">
      <div style="flex: 1 1 0; min-width: 220px;">
        <h3 class="score-amount">Start frame</h3>
        <div class="score-percentage">input to both models</div>
        <img src="https://assets.rapidata.ai/90c1a6d3-1dc9-4bcb-8c2c-b4081deb8c86.png" style="width: 100%; border: 4px solid #3F424C; border-radius: 8px;">
      </div>
      <div style="flex: 1 1 0; min-width: 220px;">
        <h3 class="score-amount">MiniMax H3</h3>
        <div class="score-percentage">0 of 31 "more glitches" votes · Elo: <!-- auto:elo:physics alignment:MiniMax H3 -->1428 (#2)<!-- /auto:elo:physics alignment:MiniMax H3 --></div>
        <video src="https://assets.rapidata.ai/15ae6cf5-0059-46be-b09a-33fb8d8d515c.mp4" style="width: 100%; border: 4px solid #00D6B0; border-radius: 8px;" autoplay loop muted playsinline controls></video>
      </div>
      <div style="flex: 1 1 0; min-width: 220px;">
        <h3 class="score-amount">Cosmos 3 Super</h3>
        <div class="score-percentage">31 of 31 "more glitches" votes · Elo: <!-- auto:elo:physics alignment:Cosmos 3 Super -->910 (#17)<!-- /auto:elo:physics alignment:Cosmos 3 Super --></div>
        <video src="https://assets.rapidata.ai/b3b1ad57-050d-431d-a330-b217d6c69a4a.mp4" style="width: 100%; border: 4px solid transparent; border-radius: 8px;" autoplay loop muted playsinline controls></video>
      </div>
    </div>
  </div>
</div>

## Rankings

Elo is the Bradley–Terry score fitted on all pairwise votes, ± is the 95 % confidence interval. The overall
ranking combines both leaderboards. Numbers as of 2026-11-25; the
[live leaderboard](https://www.benchmark.ai/dreamgen?utm_source=huggingface&utm_medium=referral&utm_campaign=image_to_video_robot_manipulation_human_feedback_benchmark&utm_content=dataset_card) is always current.

### Overall ranking

| # | Model | Lab | Type | Elo | ± |
|---|-------|-----|------|-----|---|
| 1 | MiniMax H3 Max | MiniMax | general | <!-- auto:elo:overall:MiniMax H3 Max -->1437 (#1)<!-- /auto:elo:overall:MiniMax H3 Max --> | 11 |
| 2 | MiniMax H3 | MiniMax | general | <!-- auto:elo:overall:MiniMax H3 -->1399 (#2)<!-- /auto:elo:overall:MiniMax H3 --> | 14 |
| 3 | Kling VIDEO 4.0 | Kuaishou | general | <!-- auto:elo:overall:Kling VIDEO 4.0 -->1395 (#3)<!-- /auto:elo:overall:Kling VIDEO 4.0 --> | 11 |
| 4 | Gemini Omni 1.2 Flash | Google | general | <!-- auto:elo:overall:Gemini Omni 1.2 Flash -->1367 (#4)<!-- /auto:elo:overall:Gemini Omni 1.2 Flash --> | 11 |
| 5 | Dreamina Seedance 2.5 | ByteDance | general | <!-- auto:elo:overall:Dreamina Seedance 2.5 -->1309 (#5)<!-- /auto:elo:overall:Dreamina Seedance 2.5 --> | 14 |
| 6 | SkyReels V4 | Skywork AI | general | <!-- auto:elo:overall:SkyReels V4 -->1279 (#6)<!-- /auto:elo:overall:SkyReels V4 --> | 20 |
| 7 | Grok Imagine Video 1.5 | xAI | general | <!-- auto:elo:overall:Grok Imagine Video 1.5 -->1273 (#7)<!-- /auto:elo:overall:Grok Imagine Video 1.5 --> | 14 |
| 8 | HiDream O1 Video | HiDream AI | general | <!-- auto:elo:overall:HiDream O1 Video -->1266 (#8)<!-- /auto:elo:overall:HiDream O1 Video --> | 14 |
| 9 | HappyHorse 1.0 | Alibaba | general | <!-- auto:elo:overall:HappyHorse 1.0 -->1260 (#9)<!-- /auto:elo:overall:HappyHorse 1.0 --> | 14 |
| 10 | Gemini Omni 1.1 Flash | Google | general | <!-- auto:elo:overall:Gemini Omni 1.1 Flash -->1243 (#10)<!-- /auto:elo:overall:Gemini Omni 1.1 Flash --> | 14 |
| 11 | HappyHorse 1.1 | Alibaba | general | <!-- auto:elo:overall:HappyHorse 1.1 -->1240 (#11)<!-- /auto:elo:overall:HappyHorse 1.1 --> | 16 |
| 12 | FLUX 3 Video | Black Forest Labs | general | <!-- auto:elo:overall:FLUX 3 Video -->1217 (#12)<!-- /auto:elo:overall:FLUX 3 Video --> | 14 |
| 13 | FLUX 3 Max | Black Forest Labs | general | <!-- auto:elo:overall:FLUX 3 Max -->1209 (#13)<!-- /auto:elo:overall:FLUX 3 Max --> | 20 |
| 14 | Wan 3.0 | Alibaba Cloud | general | <!-- auto:elo:overall:Wan 3.0 -->1164 (#14)<!-- /auto:elo:overall:Wan 3.0 --> | 14 |
| 15 | Vidu Q4 | Shengshu | general | <!-- auto:elo:overall:Vidu Q4 -->1063 (#15)<!-- /auto:elo:overall:Vidu Q4 --> | 14 |
| 16 | Cosmos 3 Nano | NVIDIA | physical AI | <!-- auto:elo:overall:Cosmos 3 Nano -->997 (#16)<!-- /auto:elo:overall:Cosmos 3 Nano --> | 14 |
| 17 | Cosmos 3 Super | NVIDIA | physical AI | <!-- auto:elo:overall:Cosmos 3 Super -->886 (#17)<!-- /auto:elo:overall:Cosmos 3 Super --> | 15 |
| 18 | LingBot-Video | Robbyant | robot | <!-- auto:elo:overall:LingBot-Video -->637 (#18)<!-- /auto:elo:overall:LingBot-Video --> | 19 |
| 19 | Large Video Planner | Kempner Institute | robot | <!-- auto:elo:overall:Large Video Planner -->416 (#19)<!-- /auto:elo:overall:Large Video Planner --> | 23 |
| 20 | GR00T-Dreams GR1 | NVIDIA | robot | <!-- auto:elo:overall:GR00T-Dreams GR1 -->357 (#20)<!-- /auto:elo:overall:GR00T-Dreams GR1 --> | 23 |
| 21 | WoW-1 | X-Humanoid | robot | <!-- auto:elo:overall:WoW-1 -->338 (#21)<!-- /auto:elo:overall:WoW-1 --> | 24 |
| 22 | Kairos 3.1 | ACE Robotics | robot | <!-- auto:elo:overall:Kairos 3.1 -->210 (#22)<!-- /auto:elo:overall:Kairos 3.1 --> | 24 |
| 23 | GigaWorld-0 GR1 | GigaAI | robot | <!-- auto:elo:overall:GigaWorld-0 GR1 -->38 (#23)<!-- /auto:elo:overall:GigaWorld-0 GR1 --> | 30 |

<details>
<summary><strong>Per-leaderboard Elo rankings</strong> (click to expand)</summary>

**Instruction Following**

| # | Model | Lab | Elo | ± |
|---|-------|-----|-----|---|
| 1 | MiniMax H3 Max | MiniMax | <!-- auto:elo:instruction following:MiniMax H3 Max -->1430 (#1)<!-- /auto:elo:instruction following:MiniMax H3 Max --> | 11 |
| 2 | Kling VIDEO 4.0 | Kuaishou | <!-- auto:elo:instruction following:Kling VIDEO 4.0 -->1415 (#2)<!-- /auto:elo:instruction following:Kling VIDEO 4.0 --> | 11 |
| 3 | Gemini Omni 1.2 Flash | Google | <!-- auto:elo:instruction following:Gemini Omni 1.2 Flash -->1385 (#3)<!-- /auto:elo:instruction following:Gemini Omni 1.2 Flash --> | 10 |
| 4 | MiniMax H3 | MiniMax | <!-- auto:elo:instruction following:MiniMax H3 -->1379 (#4)<!-- /auto:elo:instruction following:MiniMax H3 --> | 18 |
| 5 | HiDream O1 Video | HiDream AI | <!-- auto:elo:instruction following:HiDream O1 Video -->1349 (#5)<!-- /auto:elo:instruction following:HiDream O1 Video --> | 18 |
| 6 | Grok Imagine Video 1.5 | xAI | <!-- auto:elo:instruction following:Grok Imagine Video 1.5 -->1344 (#6)<!-- /auto:elo:instruction following:Grok Imagine Video 1.5 --> | 18 |
| 7 | HappyHorse 1.1 | Alibaba | <!-- auto:elo:instruction following:HappyHorse 1.1 -->1273 (#7)<!-- /auto:elo:instruction following:HappyHorse 1.1 --> | 19 |
| 8 | SkyReels V4 | Skywork AI | <!-- auto:elo:instruction following:SkyReels V4 -->1244 (#8)<!-- /auto:elo:instruction following:SkyReels V4 --> | 32 |
| 9 | Dreamina Seedance 2.5 | ByteDance | <!-- auto:elo:instruction following:Dreamina Seedance 2.5 -->1238 (#9)<!-- /auto:elo:instruction following:Dreamina Seedance 2.5 --> | 18 |
| 10 | Wan 3.0 | Alibaba Cloud | <!-- auto:elo:instruction following:Wan 3.0 -->1208 (#10)<!-- /auto:elo:instruction following:Wan 3.0 --> | 18 |
| 11 | FLUX 3 Video | Black Forest Labs | <!-- auto:elo:instruction following:FLUX 3 Video -->1206 (#11)<!-- /auto:elo:instruction following:FLUX 3 Video --> | 18 |
| 12 | Gemini Omni 1.1 Flash | Google | <!-- auto:elo:instruction following:Gemini Omni 1.1 Flash -->1204 (#12)<!-- /auto:elo:instruction following:Gemini Omni 1.1 Flash --> | 18 |
| 13 | HappyHorse 1.0 | Alibaba | <!-- auto:elo:instruction following:HappyHorse 1.0 -->1190 (#13)<!-- /auto:elo:instruction following:HappyHorse 1.0 --> | 18 |
| 14 | FLUX 3 Max | Black Forest Labs | <!-- auto:elo:instruction following:FLUX 3 Max -->1075 (#14)<!-- /auto:elo:instruction following:FLUX 3 Max --> | 32 |
| 15 | Vidu Q4 | Shengshu | <!-- auto:elo:instruction following:Vidu Q4 -->1046 (#15)<!-- /auto:elo:instruction following:Vidu Q4 --> | 18 |
| 16 | Cosmos 3 Nano | NVIDIA | <!-- auto:elo:instruction following:Cosmos 3 Nano -->950 (#16)<!-- /auto:elo:instruction following:Cosmos 3 Nano --> | 19 |
| 17 | Cosmos 3 Super | NVIDIA | <!-- auto:elo:instruction following:Cosmos 3 Super -->870 (#17)<!-- /auto:elo:instruction following:Cosmos 3 Super --> | 19 |
| 18 | LingBot-Video | Robbyant | <!-- auto:elo:instruction following:LingBot-Video -->561 (#18)<!-- /auto:elo:instruction following:LingBot-Video --> | 26 |
| 19 | Large Video Planner | Kempner Institute | <!-- auto:elo:instruction following:Large Video Planner -->508 (#19)<!-- /auto:elo:instruction following:Large Video Planner --> | 27 |
| 20 | WoW-1 | X-Humanoid | <!-- auto:elo:instruction following:WoW-1 -->382 (#20)<!-- /auto:elo:instruction following:WoW-1 --> | 30 |
| 21 | GigaWorld-0 GR1 | GigaAI | <!-- auto:elo:instruction following:GigaWorld-0 GR1 -->359 (#21)<!-- /auto:elo:instruction following:GigaWorld-0 GR1 --> | 31 |
| 22 | GR00T-Dreams GR1 | NVIDIA | <!-- auto:elo:instruction following:GR00T-Dreams GR1 -->296 (#22)<!-- /auto:elo:instruction following:GR00T-Dreams GR1 --> | 32 |
| 23 | Kairos 3.1 | ACE Robotics | <!-- auto:elo:instruction following:Kairos 3.1 -->88 (#23)<!-- /auto:elo:instruction following:Kairos 3.1 --> | 38 |

**Physics Alignment**

| # | Model | Lab | Elo | ± |
|---|-------|-----|-----|---|
| 1 | MiniMax H3 Max | MiniMax | <!-- auto:elo:physics alignment:MiniMax H3 Max -->1465 (#1)<!-- /auto:elo:physics alignment:MiniMax H3 Max --> | 27 |
| 2 | MiniMax H3 | MiniMax | <!-- auto:elo:physics alignment:MiniMax H3 -->1428 (#2)<!-- /auto:elo:physics alignment:MiniMax H3 --> | 26 |
| 3 | Dreamina Seedance 2.5 | ByteDance | <!-- auto:elo:physics alignment:Dreamina Seedance 2.5 -->1375 (#3)<!-- /auto:elo:physics alignment:Dreamina Seedance 2.5 --> | 26 |
| 4 | Kling VIDEO 4.0 | Kuaishou | <!-- auto:elo:physics alignment:Kling VIDEO 4.0 -->1366 (#4)<!-- /auto:elo:physics alignment:Kling VIDEO 4.0 --> | 26 |
| 5 | HappyHorse 1.0 | Alibaba | <!-- auto:elo:physics alignment:HappyHorse 1.0 -->1324 (#5)<!-- /auto:elo:physics alignment:HappyHorse 1.0 --> | 26 |
| 6 | Gemini Omni 1.2 Flash | Google | <!-- auto:elo:physics alignment:Gemini Omni 1.2 Flash -->1305 (#6)<!-- /auto:elo:physics alignment:Gemini Omni 1.2 Flash --> | 33 |
| 7 | SkyReels V4 | Skywork AI | <!-- auto:elo:physics alignment:SkyReels V4 -->1300 (#7)<!-- /auto:elo:physics alignment:SkyReels V4 --> | 33 |
| 8 | Gemini Omni 1.1 Flash | Google | <!-- auto:elo:physics alignment:Gemini Omni 1.1 Flash -->1286 (#8)<!-- /auto:elo:physics alignment:Gemini Omni 1.1 Flash --> | 26 |
| 9 | FLUX 3 Max | Black Forest Labs | <!-- auto:elo:physics alignment:FLUX 3 Max -->1264 (#9)<!-- /auto:elo:physics alignment:FLUX 3 Max --> | 32 |
| 10 | FLUX 3 Video | Black Forest Labs | <!-- auto:elo:physics alignment:FLUX 3 Video -->1240 (#10)<!-- /auto:elo:physics alignment:FLUX 3 Video --> | 26 |
| 11 | Grok Imagine Video 1.5 | xAI | <!-- auto:elo:physics alignment:Grok Imagine Video 1.5 -->1238 (#11)<!-- /auto:elo:physics alignment:Grok Imagine Video 1.5 --> | 26 |
| 12 | HappyHorse 1.1 | Alibaba | <!-- auto:elo:physics alignment:HappyHorse 1.1 -->1224 (#12)<!-- /auto:elo:physics alignment:HappyHorse 1.1 --> | 32 |
| 13 | HiDream O1 Video | HiDream AI | <!-- auto:elo:physics alignment:HiDream O1 Video -->1223 (#13)<!-- /auto:elo:physics alignment:HiDream O1 Video --> | 26 |
| 14 | Wan 3.0 | Alibaba Cloud | <!-- auto:elo:physics alignment:Wan 3.0 -->1149 (#14)<!-- /auto:elo:physics alignment:Wan 3.0 --> | 26 |
| 15 | Vidu Q4 | Shengshu | <!-- auto:elo:physics alignment:Vidu Q4 -->1088 (#15)<!-- /auto:elo:physics alignment:Vidu Q4 --> | 26 |
| 16 | Cosmos 3 Nano | NVIDIA | <!-- auto:elo:physics alignment:Cosmos 3 Nano -->1041 (#16)<!-- /auto:elo:physics alignment:Cosmos 3 Nano --> | 25 |
| 17 | Cosmos 3 Super | NVIDIA | <!-- auto:elo:physics alignment:Cosmos 3 Super -->910 (#17)<!-- /auto:elo:physics alignment:Cosmos 3 Super --> | 26 |
| 18 | LingBot-Video | Robbyant | <!-- auto:elo:physics alignment:LingBot-Video -->696 (#18)<!-- /auto:elo:physics alignment:LingBot-Video --> | 34 |
| 19 | GR00T-Dreams GR1 | NVIDIA | <!-- auto:elo:physics alignment:GR00T-Dreams GR1 -->394 (#19)<!-- /auto:elo:physics alignment:GR00T-Dreams GR1 --> | 42 |
| 20 | Large Video Planner | Kempner Institute | <!-- auto:elo:physics alignment:Large Video Planner -->356 (#20)<!-- /auto:elo:physics alignment:Large Video Planner --> | 43 |
| 21 | WoW-1 | X-Humanoid | <!-- auto:elo:physics alignment:WoW-1 -->310 (#21)<!-- /auto:elo:physics alignment:WoW-1 --> | 44 |
| 22 | Kairos 3.1 | ACE Robotics | <!-- auto:elo:physics alignment:Kairos 3.1 -->267 (#22)<!-- /auto:elo:physics alignment:Kairos 3.1 --> | 43 |
| 23 | GigaWorld-0 GR1 | GigaAI | <!-- auto:elo:physics alignment:GigaWorld-0 GR1 -->-248 (#23)<!-- /auto:elo:physics alignment:GigaWorld-0 GR1 --> | 63 |

</details>

## How the dataset was built

### 1. Inputs (126 from DreamGen Bench)

[DreamGen Bench](https://github.com/NVIDIA/GR00T-Dreams) (Jang et al., NVIDIA,
[arXiv:2505.12705](https://arxiv.org/abs/2505.12705)) evaluates video world models on a Fourier GR1 humanoid.
Its 126 inputs are released as
[nvidia/PhysicalAI-Robotics-GR00T-Eval](https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-GR00T-Eval)
(CC BY 4.0). Each input is:

- **Image:** a head-camera frame of the robot's workspace (1280×800), the first frame of the video.
- **Text:** a short instruction, e.g. *"Use the right hand to close lunch box"*, kept verbatim.

The inputs come in three groups, which the live leaderboard can filter by (`prompt_tags`):

| Group (tag) | Inputs | What changes |
| --- | --- | --- |
| `GR1 Object` | 50 | pick-and-place with objects |
| `GR1 Behavior` | 47 | other actions: open, close, pour, wipe, press, … |
| `GR1 Environment` | 29 | new places and scenes |

`prompt_tags` also says which hand the instruction names (`right hand`, `left hand`, `both hands`,
`hand not specified`) and the view (`first-person`).

### 2. Video generation (23 models)

Every model received the same start frame and instruction and generated one video per input.

> **General video models (15)** — MiniMax H3 Max, MiniMax H3 · Kling VIDEO 4.0 (Kuaishou) ·
> Gemini Omni 1.2 Flash, Gemini Omni 1.1 Flash (Google) · Dreamina Seedance 2.5 (ByteDance) ·
> SkyReels V4 (Skywork AI) · Grok Imagine Video 1.5 (xAI) · HiDream O1 Video (HiDream AI) ·
> HappyHorse 1.0, HappyHorse 1.1 (Alibaba) · FLUX 3 Video, FLUX 3 Max (Black Forest Labs) ·
> Wan 3.0 (Alibaba Cloud) · Vidu Q4 (Shengshu)
>
> **Physical-AI world models (2)** — Cosmos 3 Nano, Cosmos 3 Super (NVIDIA)
>
> **Models built for robots (6)** — LingBot-Video (Robbyant) · Large Video Planner (Kempner Institute) ·
> GR00T-Dreams GR1 (NVIDIA) · WoW-1 (X-Humanoid) · Kairos 3.1 (ACE Robotics) · GigaWorld-0 GR1 (GigaAI)

A few videos are missing because a provider refused or failed the input: FLUX 3 Video has 123, HiDream
O1 Video 116, GR00T-Dreams GR1 122 and LingBot-Video 125. Pairs with a missing video are not in the dataset.

### 3. Human evaluation

The videos were uploaded to a [Rapidata MRI](https://docs.rapidata.ai/mri/?utm_source=huggingface&utm_medium=referral&utm_campaign=image_to_video_robot_manipulation_human_feedback_benchmark&utm_content=dataset_card)
benchmark as one participant per model, and both leaderboards were run over the same matchups:

- Every matchup pairs the videos of two models on the **same input**. Annotators watch both side by side.
- **Instruction Following** shows the instruction above the videos and asks *"Which robot completes the
  task?"*. **Physics Alignment** hides the instruction and asks *"Which video contains more glitches?"*.
  The questions are adapted from DreamGen Bench's VLM judge prompts and its human study (paper appendix H).
- Each leaderboard has its own dedicated Rapidata audience, qualified on example videos for that question.
- Each vote is weighted by the annotator's `userScore`, Rapidata's ongoing quality estimate for that person.
- Rankings are Bradley–Terry / Elo fits over all weighted votes.

## Dataset structure

One row per input × pair of models.

| Column | Type | Description |
| --- | --- | --- |
| `prompt` | string | the DreamGen Bench instruction both videos were generated from |
| `prompt_asset` | image | the start frame both videos were generated from, embedded (PNG, 1280×800) |
| `prompt_tags` | list<string> | the input's group (`GR1 Object` / `GR1 Behavior` / `GR1 Environment`), the hand it names, and the view |
| `video1_preview` | string | low-resolution GIF of `video1` for the dataset viewer; set on the first 100 rows only |
| `video2_preview` | string | low-resolution GIF of `video2`; first 100 rows only |
| `video1` | string | public URL of the video from `model1` (`https://assets.rapidata.ai/….mp4`) |
| `video2` | string | public URL of the video from `model2` |
| `model1` | string | name of the model that produced `video1` |
| `model2` | string | name of the model that produced `video2` |
| `weighted_results_video1_instruction_following` | float32 | `userScore`-weighted votes saying `video1`'s robot completes the task |
| `weighted_results_video2_instruction_following` | float32 | same for `video2` |
| `detailed_results_instruction_following` | string | every Instruction Following vote as a JSON array: `votedFor` (`A` = `video1`, `B` = `video2`), `userScore`, country, language, gender, age bucket, occupation, `votedAt` |
| `weighted_results_video1_physics_alignment` | float32 | `userScore`-weighted votes saying `video1` has **more glitches** (lower is better) |
| `weighted_results_video2_physics_alignment` | float32 | same for `video2` |
| `detailed_results_physics_alignment` | string | every Physics Alignment vote, same shape as above |

The `weighted_results_*` pair is a vote sum per side, **not** a probability: divide by their sum for a win
share. On Physics Alignment the share is the share of "more glitches" votes, so `1 − share` is the win share.

The embedded start frames make the full download about 45 GB. Load only the columns you need to skip them:

```python
import json
from datasets import load_dataset

ds = load_dataset(
    "Rapidata/image-to-video-robot-manipulation-human-feedback-benchmark",
    split="train",
    columns=["prompt", "model1", "model2",
             "weighted_results_video1_instruction_following",
             "weighted_results_video2_instruction_following",
             "detailed_results_physics_alignment"],
)
row = ds[0]
a = row["weighted_results_video1_instruction_following"]
b = row["weighted_results_video2_instruction_following"]
print(row["prompt"], "|", row["model1"], "vs", row["model2"])
print(f"{row['model1']} completes the task in {a / (a + b):.0%} of weighted votes")

glitch_votes = json.loads(row["detailed_results_physics_alignment"])
print(sum(v["votedFor"] == "A" for v in glitch_votes), "of", len(glitch_votes), "say video1 has more glitches")
```

## Licensing & attribution

- **Start frames and instructions** come from DreamGen Bench /
  [nvidia/PhysicalAI-Robotics-GR00T-Eval](https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-GR00T-Eval)
  by NVIDIA, introduced in [*DreamGen: Unlocking Generalization in Robot Learning through Video World Models*](https://arxiv.org/abs/2505.12705)
  (Jang et al., 2025), released under **CC BY 4.0**.
- **Generated videos** are outputs of third-party models and are governed by the terms of use of each
  respective model provider.
- **Human annotations** were collected via [Rapidata](https://rapidata.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=image_to_video_robot_manipulation_human_feedback_benchmark&utm_content=dataset_card)
  and are released under **CC BY 4.0**.

## Citation

If you use this dataset, please cite it:

```bibtex
@misc{vikat2026robotmanipulation,
  title     = {{image-to-video-robot-manipulation-human-feedback-benchmark}},
  author    = {Vikat, Karl and Giger, Lino and Lin, Deli and M'Hamdi, Fayçal and Paravicini, Jorge and Sundararajan, Aniruddha and Kuhlmann-Joergensen, Mads},
  year      = {2026},
  publisher = {Hugging Face},
  doi       = {10.57967/hf/11862},
  url       = {https://huggingface.co/datasets/Rapidata/image-to-video-robot-manipulation-human-feedback-benchmark}
}
```

Vikat, K., Giger, L., Lin, D., M'Hamdi, F., Paravicini, J., Sundararajan, A., & Kuhlmann-Joergensen, M. (2026).
*image-to-video-robot-manipulation-human-feedback-benchmark* [Data set]. Hugging Face.
https://doi.org/10.57967/hf/11862

## About Rapidata

Rapidata's technology makes collecting human feedback at scale faster and more accessible than ever before.
Visit [rapidata.ai](https://rapidata.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=image_to_video_robot_manipulation_human_feedback_benchmark&utm_content=dataset_card) to learn more about how we're revolutionizing human feedback
collection for AI development.

Explore our latest model rankings on [benchmark.ai](https://www.benchmark.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=image_to_video_robot_manipulation_human_feedback_benchmark&utm_content=dataset_card).

## Related datasets

- [Rapidata/image-to-video-physics-human-feedback-benchmark](https://huggingface.co/datasets/Rapidata/image-to-video-physics-human-feedback-benchmark)
  — do video and world models predict real physical events? Physics-IQ scenarios, with the real recording as a hidden participant.
- [Rapidata/image-to-video-camera-movement-human-feedback-benchmark](https://huggingface.co/datasets/Rapidata/image-to-video-camera-movement-human-feedback-benchmark)
  — how well image-to-video models follow camera-movement instructions.
