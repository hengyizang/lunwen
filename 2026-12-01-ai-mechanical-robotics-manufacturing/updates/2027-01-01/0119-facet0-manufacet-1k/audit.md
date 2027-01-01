# FACET-0 / ManuFacet-1K — source-grounded candidate audit
Date: 2027-01-01 (Asia/Shanghai)

## Decision
High-priority public dataset + real-robot research candidate. Do not assign a new P/D identifier in this patch because the core index contains many concurrently open, unmerged PRs and identifier allocation must be reconciled after those merge. Do not mirror the corpus: current public release is large (HF page reports 417 GB) and the project page's live totals do not reconcile perfectly with the headline 1,000 h.

## Paper chronology and identity
- Deng et al., *Facet-0: A Robotic Foundation Model for Contact-Rich Precise Manipulation*.
- arXiv:2609.01596, v1 first submitted 2026-09-01; arXiv-issued DOI 10.48550/arXiv.2609.01596. No journal DOI verified in this audit.
- Dataset is ManuFacet-1K; do not conflate paper submission date with dataset's first-public date. The HF dataset page currently exposes 20 releases (Facet0-1 through Facet0-20), but a stable semantic version/date for the full dataset release was not established here.

## Dataset facts and unit reconciliation
- Project page describes a 1,000-hour force-synchronized precision-assembly corpus spanning three embodiments and multiple manufacturing cells.
- Its live status panel reports 641.911 h trainable, 25,153 curated episodes, and 90% QA pass rate; it lists CPU 239.724 h, RAM 140.548 h, Disk 150.280 h, GPU 111.360 h. These four task totals sum to 641.912 h (rounding difference 0.001 h).
- HF dataset page: `Pinelab/ManuFacet-1K`, CC BY 4.0, 20 ready releases, 75,459 viewer rows, 417 GB total file size. The viewer rows are not episodes. The project page's 25,153 episodes and 641.911 h must not be replaced by 75,459 rows or 417 GB.
- A separate Lance-format mirror page reports 25,153 episodes and 34,663,189 frames; treat this as a derivative format, not the publisher's canonical release, and do not use it to infer source release chronology.
- Collection hardware: UR7e primary fleet, xArm cross-embodiment platform, Franka research platform. Three RGB views, wrist depth, six-axis wrist F/T, robot state; 160 Hz state and 15 Hz vision stated on project page. The project page says one clock and force synchronization on every frame.
- License: HF dataset card explicitly reports CC BY 4.0. Respect third-party material exclusions if any; do not assume all embedded assets/materials are automatically covered absent file-level notices.

## AI method and experiments
- FACET-0 aligns causal wrist-wrench history with vision-language semantics and kinematic state. Flow matching jointly predicts Cartesian action chunks and expected future wrist-wrench profiles (the predicted wrench is auxiliary, not a commanded force).
- A distributional Action-Wrench Critic values action/contact outcomes from deployment rollouts; phase-aware rewards and contact-selective credit refine the policy. A bounded lightweight actor supports part-specific adaptation.
- Project page reports staged training gains: +45% success, -40% cycle time, +60% failure recovery; few-shot adaptation uses about 6.6% of weights and reports +30% adapted success. Treat these as author-reported project-page summaries, not universal gains.
- Paper-level controlled real-robot test: five sub-millimeter computer-assembly tasks, 0.10–0.30 mm clearances, randomized chassis pose, 20 trials per task without reruns; mean task success 82% vs 15% for strongest matched baseline (π0.5 + RECAP-style reimplementation). Task success requires completion without force violation. The five-task mean is unweighted. One difficult CPU-lever task remains at 50%.
- Stage sequence: 16% after semantic-contact alignment, 38% after value-guided refinement, 82% after local adaptation. This is a staged ablation, not proof of independent causal effects for each component.
- Important scope limit: training corpus spans three embodiments, but paper's controlled benchmark is wrist-sensed parallel-gripper computer assembly on a shared fixture; it does not establish benchmarked cross-embodiment generalization across all three platforms.

## Reproducibility and leakage cautions
- Project page links public model, dataset and code; GitHub repository provides setup/training guidance. Full-scale training also depends on external weights/data and robot controllers.
- HF release page currently lists a single `train` split and 75,459 rows. Do not interpret this as a conventional held-out test split.
- Paper's principal reported benchmark uses 20 trials per task and no reruns. The source page does not establish an episode-level public train/validation/test manifest for the full corpus. For independent replication, split by complete episode and group by task, part/chassis, collection session/site and embodiment; avoid frame/window leakage.
- Project live corpus stats (641.911 h trainable) differ from the rounded 1,000 h headline. Treat 1,000 h as corpus scope/label, not as verified currently downloadable trainable hours.
- The dataset is 417 GB per current HF listing; no payload was downloaded in this run, so no local extraction, cleanup, or SHA-256 is claimed.

## Primary links
- Project / author lab: https://pine-lab-ntu.github.io/facet-0/
- arXiv v1: https://arxiv.org/abs/2609.01596
- HF dataset: https://huggingface.co/datasets/Pinelab/ManuFacet-1K
- Code: https://github.com/PINE-Lab-NTU/FACET
- Current dataset page indicates CC BY 4.0.
