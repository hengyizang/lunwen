# Sources and attribution

## Paper

- **Ghadi Nehme, Dahyun Nam, Akshay Govind Srinivasan, and Faez Ahmed**, “RoboBuilder: Agentic Robot Co-Design with Real-world Video Feedback in the Loop,” arXiv:2611.23855v1, submitted 2026-11-18 05:02:07 UTC.
- Abstract/version page: https://arxiv.org/abs/2611.23855
- Full text: https://arxiv.org/html/2611.23855
- Persistent identifier: https://doi.org/10.48550/arXiv.2611.23855
- Relevant evidence: Sections 3–4; Appendix D (physical builds and loop); Appendix F.5 (run-to-run variance); Appendix G (simulator learning); Appendix J.1 (dataset card and licence).

The arXiv DOI is an arXiv/DataCite identifier. No publisher DOI or journal publication was found in the verified official record.

## Official project page

- https://ghadinehme.com/robobuilder.github.io/
- Used for the task definition, current leaderboard, physical-build headline results, and declared release links.

## Official dataset

- Dataset page: https://huggingface.co/datasets/DeCoDELab/RoboBuilder
- Fixed tree: https://huggingface.co/datasets/DeCoDELab/RoboBuilder/tree/55b80cf4a125ba760c37f1a4894f7ce37fb64ce1
- Fixed API metadata: https://huggingface.co/api/datasets/DeCoDELab/RoboBuilder/revision/55b80cf4a125ba760c37f1a4894f7ce37fb64ce1
- Fixed dataset card: https://huggingface.co/datasets/DeCoDELab/RoboBuilder/blob/55b80cf4a125ba760c37f1a4894f7ce37fb64ce1/README.md
- Representative design: https://huggingface.co/datasets/DeCoDELab/RoboBuilder/resolve/55b80cf4a125ba760c37f1a4894f7ce37fb64ce1/loop/gpt-6-astra/bridge_L1/original_design.json

Dataset author/owner: **DeCoDE Lab / RoboBuilder authors**. Dataset licence: **Creative Commons Attribution 4.0 International (CC BY 4.0)**. Licence text: https://creativecommons.org/licenses/by/4.0/

Attribution for the redistributed representative design:

> RoboBuilder dataset, DeCoDE Lab; Ghadi Nehme, Dahyun Nam, Akshay Govind Srinivasan, and Faez Ahmed; revision `55b80cf4a125ba760c37f1a4894f7ce37fb64ce1`; CC BY 4.0.

## Extraction notes

- `hf_repository_metadata.json` is a compact projection of the fixed official HF API response. Large `siblings` file listings and volatile popularity counts are excluded from the audit fields, except that the observed download count remains in the snapshot as provenance.
- `dataset_card_counts.csv` reproduces the headline/API and contents-table count statements separately because they disagree by one `real_videos` row.
- `project_leaderboard.csv` transcribes the official project table. It is a factual tabular extraction; no prose or media is copied.
- `representative_design_gpt6_astra_bridge_L1.json` preserves the complete source JSON and all values. Whitespace was normalized; `jq -S` canonical comparison against the fixed-revision source produced no difference. The source response reported 6,218 bytes and ETag `f74c231a97260abbe182e2d4469b16365cd03191`.
