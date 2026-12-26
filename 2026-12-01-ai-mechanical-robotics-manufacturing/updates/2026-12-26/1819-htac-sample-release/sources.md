# H-Tac / TTP — primary sources

Audit date: 2026-12-26 Asia/Shanghai

1. Author project page, chronology, method, dataset composition, and experiment tables:
   https://beingbeyond.com/research/ttp/
   - Project page labels the preprint 2026-07-02.
   - Reports H-Tac 160 h, 300+ tasks, 135k+ episodes; HOI-Tac 106 h, DeskTask-Tac 37.2 h, InternData-Tac 17.8 h.
   - Reports simulation and real-robot normalized progress comparisons used in audit.md.

2. arXiv v1:
   https://arxiv.org/abs/2607.01067
   - First submission: 2026-07-01 15:26:26 UTC.
   - DOI: 10.48550/arXiv.2607.01067.
   - Paper-level method and experiment description; not a journal DOI.

3. Author-linked H-Tac sample repository:
   https://huggingface.co/datasets/BeingBeyond/H-Tac_Sample
   - Inspected HF card and viewer on 2026-12-26.
   - Card viewer: 36.1k rows / 36,080 rows, total repository size 1.61 GB.
   - README explicitly enumerates 98 complete episodes, 35,982 frames, 98 top-view videos and four subsets.

4. Sample README / schema (within the same HF dataset card):
   https://huggingface.co/datasets/BeingBeyond/H-Tac_Sample
   - LeRobot v2.1-style episode layout, Parquet files, episode metadata, tasks, schema, episode records and MP4 paths.
   - 137-D TacGlove fields for DeskTaskTac; MANO tactile fields for InternDataTac.
   - No loader code included; no fixed evaluation split.

5. HF repository file history:
   https://huggingface.co/datasets/BeingBeyond/H-Tac_Sample/commits/main
   - Initial commit 738be75; later upload dfdf7ab, shown as Jul 6.
   - Audit uses dfdf7ab as the visible inspected snapshot.

6. Package LICENSE:
   https://huggingface.co/datasets/BeingBeyond/H-Tac_Sample/blob/main/LICENSE
   - 1.08 kB MIT License text, copyright 2026 H-Tac dataset authors.
   - Scope ambiguity for data/media and upstream-derived content is retained as an unresolved rights issue.

7. Package citation:
   https://huggingface.co/datasets/BeingBeyond/H-Tac_Sample/blob/main/CITATION.md
   - Requests citation of the TTP paper and the sample package.

8. Author code/model/data links are surfaced from the official project page; code is not used as a source of research facts or dataset eligibility:
   https://beingbeyond.com/research/ttp/
