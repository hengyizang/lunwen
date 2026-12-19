# P309 — primary-source register

Audit date: 2026-12-20 (Asia/Shanghai)

1. arXiv v1 full text and submission timestamp: https://arxiv.org/abs/2612.10060
   - First submitted 2026-12-06 22:23:11 UTC.
   - Paper reports the method, public 29-task benchmark, 4-seed results and physical robot validation.

2. Official project page for the previously published NeuralActuator benchmark and NAD:
   https://people.csail.mit.edu/frankzydou/projects/NeuralActuator/index.html
   - Describes NAD acquisition, robot platforms, force/torque labels and model evaluation.
   - RSS 2026 paper DOI: https://doi.org/10.15607/RSS.2026.XXII.159

3. Official Hugging Face dataset card, current main:
   https://huggingface.co/datasets/frankzydou/NAD/blob/main/README.md
   - MIT dataset card.
   - Current visible commit prefix 88838bc.
   - 485 trajectory assignments: 350 OMX, 100 SO-101, 35 Franka; 465 distinct trajectories after 20 reused nominal OMX trajectories.
   - Split definitions and sensor/label caveats documented in the card.

4. Earlier official HF snapshot, used only to compare historical dataset-card scope:
   https://huggingface.co/datasets/frankzydou/NAD/blob/ac4e634128c8e1d92ddaf023339c374d4e5863f9/README.md
   - Described 450 OMX/SO-101 assignments before Franka was added to the visible card.

No GitHub repository was used to select the paper or establish its scientific claims. The authors' code link is recorded only as a reproduction aid; scientific facts above come from arXiv and the official project/dataset pages.
