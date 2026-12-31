# AIRoA-0 / YUBI A0 16k — primary sources

1. AIRoA official dataset release announcement, 2026-12-14: https://airoa.org/updates/20261214/925/
   - Announces public HF collection; 16,151 h; ~10.65M subtask segments; ~1.74B timesteps at 30 Hz; two wrist videos; LeRobot format; commercial and research use subject to terms.
2. AIRoA-0 official project and technical report page (November 2026): https://a-0.airoa.io/
   - System architecture, five data-share scaling experiment, ten-task Franka evaluation, 15 trials/task, baseline comparison, four-platform demonstrations and report citation.
3. arXiv v1 paper, first submitted 2026-11-02: https://arxiv.org/abs/2611.03815
   - Paper identity, model summary and 78% vs 27% headline.
4. Hugging Face collection: https://huggingface.co/collections/airoa-org/yubi-a0-16k
   - Five-part release catalogue.
5. Part 1 dataset card: https://huggingface.co/datasets/airoa-org/yubi-a0-16k-01-6k6
   - 3,089,390 episodes; 711,515,437 frames; 6,588.1 h; 5,377 tasks; LeRobot v3.0; access and terms.
6. Part 2 dataset card: https://huggingface.co/datasets/airoa-org/yubi-a0-16k-02-2k1
   - 1,672,464 episodes; 224,146,300 frames; 2,075.4 h; 921 tasks; LeRobot v3.0; access and terms.
7. Part 3 dataset card: https://huggingface.co/datasets/airoa-org/yubi-a0-16k-03-2k0
   - 961,059 episodes; 217,424,428 frames; 2,013.2 h; 805 tasks; current card snippet showed 74 features.
8. Part 3 feature harmonization discussion, merged: https://huggingface.co/datasets/airoa-org/yubi-a0-16k-03-2k0/discussions/2
   - Adds joint-state sin/cos fields to reach 78 features; existing episodes, frames and videos unchanged.
9. AIRoA official release news states data was collected with YUBI and is not robot teleoperation data: same source as item 1.
10. AIRoA terms embedded in the Part 2 dataset card: https://huggingface.co/datasets/airoa-org/yubi-a0-16k-02-2k1
    - D-01 v1 effective 2026-10-07; Philippines Data Sharing Provisions v1 effective 2026-12-11; redistribution requires prior written approval; commercial/non-commercial use permitted for the agreeing user/entity; derivative dataset redistribution also restricted.

Search and verification notes:
- Primary public facts were taken from AIRoA, arXiv and Hugging Face dataset cards/discussion, not from existing GitHub repository material.
- No separate Exa tool was available in this run; web search and direct official-source reading were used.
- No raw data bytes were downloaded or hashed.
