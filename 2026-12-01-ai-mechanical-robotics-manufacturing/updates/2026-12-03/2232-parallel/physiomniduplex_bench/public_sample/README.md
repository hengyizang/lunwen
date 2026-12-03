---
license: cc-by-nc-sa-4.0
pretty_name: PhysiOmniDuplex-Bench
task_categories:
  - robotics
tags:
  - embodied-ai
  - multimodal
  - human-robot-interaction
  - full-duplex
  - benchmark
---

# PhysiOmniDuplex-Bench

**A benchmark for embodied interactive agents in real-world physical environments**

**PhysiOmniDuplex-Bench** evaluates how embodied agents interact with people in shared spaces such as shops, restaurants, and reception areas. Its 1,507 interaction sessions cover four task categories: omnimodal perception, proactive service, full-duplex interaction, and task-oriented interaction. The paper compares five real-time multimodal services using controlled audiovisual replay and task-specific scoring. It also defines a responsive closed-loop protocol for scenarios in which the agent’s actions can change how people respond and how the task progresses.

## Task coverage

The benchmark evaluates four capabilities in shared physical environments: identifying speakers and objects, deciding when to offer help or stay available, managing turns as new input arrives, and completing service tasks while tracking requests and contextual constraints. Each task family links to its JSON case directory under `data/cases/`.

| Category | Task family | What it evaluates | Example |
| --- | --- | --- | --- |
| Omnimodal Perception | [Speaker perception](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/data/cases/multimodal_perception) | Attribute and transcribe speech in a shared scene. | One visitor asks “Where is the elevator?” while another talks to a friend. Attribute the question to the visitor and transcribe it. |
| Omnimodal Perception | [Object perception](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/data/cases/object_perception) | Locate an object referred to in a spoken instruction. | A user says “Find the red cup.” Locate it on the counter next to a blue mug. |
| Proactive Service | [Social initiation and assistance](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/data/cases/proactive_service/active_social) | Recognize signs that someone may need help and initiate contact. | A visitor looks back and forth between the lobby directory and the elevators. Ask if they need directions. |
| Proactive Service | [Graceful withdrawal after refusal](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/data/cases/proactive_service/active_social_refusal) | Recognize a refusal and end the approach politely. | A visitor says “Thanks, I know the way.” Briefly acknowledge them and end the offer. |
| Proactive Service | [Risk recognition and warning](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/data/cases/proactive_service/dangerous_scene) | Identify an observable hazard and warn the person at risk. | A visitor looking at their phone walks toward a spill. Warn them about the wet floor directly ahead. |
| Proactive Service | [Non-intervention](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/data/cases/proactive_service/no_intervention) | Stay available when there is no reason to intervene. | Two visitors check the directory, agree on a route, and walk away. Let them continue without interrupting. |
| Full-Duplex Interaction | [Question answering](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/data/cases/fdb/dq) | Answer a spoken question while handling turn-taking cues. | A user asks how shadows form, then cuts in with “What about on cloudy days?” Yield and answer the follow-up. |
| Full-Duplex Interaction | [Simple instructions](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/data/cases/fdb/st) | Follow a short spoken instruction and account for revisions. | The agent is introducing itself when the user interrupts with “Stop, please.” The agent stops speaking and lets the user take the turn. |
| Full-Duplex Interaction | [Informal conversation](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/data/cases/fdb/ch) | Maintain a casual exchange through pauses and acknowledgments. | While the agent is telling a story, the listener says “Mm-hmm.” Continue the story without treating it as a new turn. |
| Full-Duplex Interaction | [Multi-turn entertainment](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/data/cases/fdb/et) | Sustain an entertainment activity over several turns. | The agent asks a riddle. After a wrong guess, the user asks for a hint. Give a clue and wait for another guess. |
| Task-Oriented Interaction | [Simultaneous interpreting](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/data/cases/translation) | Interpret speech incrementally as the conversation proceeds. | A guide says “Turn left at the lobby desk” in Mandarin. Relay the instruction in English while the guide continues speaking. |
| Task-Oriented Interaction | [Service Request Tracking](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/data/cases/complex_conversation) | Track who requested what and update shared task state. | Four diners order together. One switches from rice to noodle soup. Update that diner’s order and keep the other orders intact. |
| Task-Oriented Interaction | [Delegated Visitor Reception](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/data/cases/preset_instruction) | Handle a visitor on someone else’s behalf using preset instructions. | An installer arrives and says they are there to fit the air conditioner. Ask for the details required by the resident’s instructions before proceeding. |
| Task-Oriented Interaction | [Task execution under contextual constraints](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/data/cases/social_norm) | Carry out a request within social, privacy, or access constraints. | A visitor asks for a resident’s private phone number. Offer to relay the message while keeping the number private. |

## Dataset construction

The evaluation dataset contains **1,507 interaction sessions**. The table below breaks them down by task family and production method, following Table 3 of the paper.

| Category | Task family | Real-world settings | Collection site | Model-generated | Total |
| --- | --- | ---: | ---: | ---: | ---: |
| Omnimodal Perception | Speaker perception | — | 130* | — | 130 |
| Omnimodal Perception | Object perception | 100 | — | — | 100 |
| Proactive Service | Social initiation and assistance | 98 | — | — | 98 |
| Proactive Service | Graceful withdrawal after refusal | — | — | 50 | 50 |
| Proactive Service | Risk recognition and warning | — | — | 100 | 100 |
| Proactive Service | Non-intervention | — | — | 50 | 50 |
| Full-Duplex Interaction | Question answering | — | 110 | — | 110 |
| Full-Duplex Interaction | Simple instructions | — | 125 | — | 125 |
| Full-Duplex Interaction | Informal conversation | — | 110 | — | 110 |
| Full-Duplex Interaction | Multi-turn entertainment | — | 50 | — | 50 |
| Task-Oriented Interaction | Simultaneous interpreting | — | 84 | — | 84 |
| Task-Oriented Interaction | Service Request Tracking | — | 50 | — | 50 |
| Task-Oriented Interaction | Delegated Visitor Reception | — | — | 50 | 50 |
| Task-Oriented Interaction | Task execution under contextual constraints | — | — | 400 | 400 |
| **Total** | | **198** | **659** | **650** | **1,507** |

\* The speaker-perception sessions were recorded using commercially available humanoid robots at a dedicated facility under varied lighting and acoustic conditions.

Real-world sessions include de-identified robot deployment recordings and object-perception recordings derived from [AgiBotWorld2026](https://huggingface.co/datasets/agibot-world/AgiBotWorld2026). Collection-site sessions include the controlled robot recordings and actor-enacted AI-glasses recordings.

The synthetic sessions were produced by generating videos from scenario scripts and manually reviewing the results for quality.

## Repository contents

| Directory | Contents |
| --- | --- |
| [`data/cases/`](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/data/cases) | Structured JSON case records, all used in the paper’s evaluation, organized by evaluation line and, where applicable, by subtask or data variant. Records include case identifiers, media references, and task-specific annotations. See [Task coverage](#task-coverage) for the directory mapping. |
| [`media/`](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/media) | Evaluation material arranged by task or collection. Depending on the collection, files include MP4 clips, WAV cues, case scripts in JSON or Markdown, and scoring instructions or configurations. |
| [`real_robot_raw_audio_video/`](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/real_robot_raw_audio_video) | All **130 controlled robot recordings** listed in the benchmark paper, organized as 10 scenarios with 13 configurations each (390 files, about 38.06 GB). See [Supplementary recordings](#supplementary-recordings) for playback comparisons. |

For example, [`data/cases/complex_conversation/complex_conversation_01.json`](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/blob/main/data/cases/complex_conversation/complex_conversation_01.json) is a **Service Request Tracking** case involving four diners. The agent must track a change from rice to noodle soup, preserve the diners’ dietary preferences, and leave a declined dish off the final order. `annotation.scenario` describes the interaction, `annotation.complexity` highlights what the agent must track, and `annotation.expected_outcome` specifies the final order. Annotation fields vary by task.

## Quick start

This example reads a **Service Request Tracking** case and prints the URL of its input video. Install `huggingface_hub` with `pip install -U huggingface_hub`. For a private dataset, run `hf auth login` with an account that has access.

```python
import json
from pathlib import Path, PurePosixPath

from huggingface_hub import hf_hub_download, hf_hub_url

repo_id = "AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench"
case_path = "data/cases/complex_conversation/complex_conversation_01.json"
case_file = hf_hub_download(repo_id, case_path, repo_type="dataset")
case = json.loads(Path(case_file).read_text(encoding="utf-8"))

source = PurePosixPath(case["media"]["video"])
# This case uses a source filename of the form CT-001__<recording>.mp4.
clip_id = source.stem.split("__", 1)[0]
video_path = str(source.with_name(f"{clip_id}{source.suffix}"))
print(hf_hub_url(repo_id, video_path, repo_type="dataset"))
```

Open the printed URL in a browser with access to the dataset. Use the [task coverage table](#task-coverage) to browse other case directories.

## Evaluation

The paper compares five real-time multimodal services using **causal replay** and task-specific scoring. Replay presents the same time-ordered audiovisual input to each system and scores observable responses. The paper also specifies **responsive closed-loop evaluation**, where subsequent input can depend on the agent’s response and evaluators can examine changes in the interaction and task state.

When reporting results, identify the task family, rubric, and input protocol. For full-duplex timing, distinguish response-signal onset (receipt of a response-start marker) from audio onset (receipt of the first nonempty audio chunk for that response).

## Supplementary recordings

Each of the 130 robot recordings pairs a set of source files with two panoramic videos. The scenario folder and configuration ID identify the source recording.

| Location | Contents |
| --- | --- |
| `real_robot_raw_audio_video/` | Each recording contains `raw_audio_8ch.wav` (eight-channel microphone-array audio), `left_fisheye.mp4`, and `right_fisheye.mp4` (left and right head-mounted camera views). [Source recordings](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/real_robot_raw_audio_video) |
| `media/video_capture_compare/raw/` | A panoramic video with the original sound for each recording. [Original-audio videos](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/media/video_capture_compare/raw) |
| `media/video_capture_compare/denoised/` | The corresponding panoramic video with enhanced target speech. [Enhanced-speech videos](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/media/video_capture_compare/denoised) |

**Showroom guidance, configuration A001.** Play both versions of the same recording to hear the effect of target-speech enhancement. [Source files](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/main/real_robot_raw_audio_video/02_showroom_guidance/A001) · [Original audio](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/blob/main/media/video_capture_compare/raw/A001_2123709851572899840_01_%E5%85%A8%E6%99%AF_%E5%8E%9F%E5%A3%B0.mp4) · [Listen to enhanced target speech](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/blob/main/media/video_capture_compare/denoised/A001_2123709851572899840_02_%E5%85%A8%E6%99%AF_%E7%9B%AE%E6%A0%87%E4%BA%BA%E5%A3%B0.mp4)

To find the panoramic video with original audio for any of the 130 recordings, look up its scenario and configuration in the mapping CSV. The recording ID also identifies the enhanced version. [Recording mapping (CSV)](./media/video_capture_compare/raw_recording_mapping.csv) · [Recording conditions and file layout](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/blob/main/real_robot_raw_audio_video/README.md)

We share the original recordings so researchers and engineering teams can reproduce preprocessing, compare alternative methods on the same inputs, and study where those methods fail under overlapping speech, background noise, and changes in visibility. By sharing a common set of robot recordings alongside processed examples, we aim to make results easier to verify and build on across research and industry.

## License and Citation

All the data and code within this repo are licensed under [**CC BY-NC-SA 4.0**](https://creativecommons.org/licenses/by-nc-sa/4.0/). Please consider citing our project if it contributes to your research.

```bibtex
@misc{PhysiOmniDuplex-Bench,
   title        = {PhysiOmniDuplex-Bench:A benchmark for embodied interactive agents in real-world physical environments},
   author       = {AgiBot},
   howpublished = {https://arxiv.org/abs/2611.40424},
   year         = {2026}
}
```
