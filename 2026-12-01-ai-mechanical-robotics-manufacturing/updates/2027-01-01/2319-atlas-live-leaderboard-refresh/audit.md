# ATLAS-Mechanical Engineering — live leaderboard recheck

**Checked:** 2027-01-01 23:19 Asia/Shanghai  
**Status:** existing candidate; update to published evaluation snapshot only. No new P/D identifiers.

## Current leaderboard snapshot

The current maintainer page shows ATLAS-Mechanical Engineering v1.0.0, a 50-task benchmark with three runs per task and 16 evaluated model configurations. Its headline leaderboard currently places Gemini 4 Neon Xhigh at 60.6%, GPT-6.3 Astra Max at 60.3%, and Claude Opus 5.6 Max at 59.3%. The workflow table elsewhere on the same page rounds scores to whole numbers; do not infer unrounded per-task scores from that table.

The page reports design-stage leader Gemini 4 Neon at 75.2%; simulation/analysis leader Claude Fable 5.2 at 51.8% (no agent averages above 52%); and manufacturing leader GPT-6.3 Astra at 67.4%. Engineering-judgment errors account for 60% of attributed mistakes. In a separate expert review of Gemini 4 Neon outputs, only 6/50 outputs (12%) were judged good enough to send without revision; among 11 outputs scoring at least 75% on the rubric, only 2 (18%) were judged safe to share as-is. These are maintainer-reported results, not independent replication.

## Dataset and release boundary

The official Hugging Face dataset card exposes v1.0.0 task metadata and a public train split with 10 rows. It contains ten public task packs, one for each workflow family. The full benchmark contains 50 tasks; 40 remain private. The ten public packs total 44.6 MiB in the task-pack table; the dataset card reports 47.5 MB repository size. The release manifest is stated to include SHA-256 and byte size for each public file. No local download or checksum recomputation was performed.

The dataset card declares CC BY 4.0 for task data. This does not override independent licences of third-party CAD/FEA/CFD software installed in task environments. Reference solutions are included for environment verification and explicitly must not be used for training. Canary markers are embedded across task assets and metadata; the maintainer states benchmark data must not appear in training corpora.

## Evaluation protocol and caveats

Each of the 50 tasks is run three times for the leaderboard mean. Task-specific expert-weighted rubrics are scored by the Gandalf the Grader verifier. Only 10 tasks are downloadable; 40 remain private to reduce tuning contamination. Agents run in a no-network environment with standard engineering tools. Model families were run in different harnesses (Codex, Claude Code, OpenCode), so this is not a pure model-only comparison.

This is an end-to-end engineering workflow benchmark spanning CAD design, FEA/CFD analysis and manufacturing deliverables. It is not a physical robot benchmark and must not be described as measured shop-floor production success. The expert-review finding that only 12% of outputs were shareable without revision warns that rubric scores overstate professional readiness.

## Registry decision

ATLAS was already tracked in prior candidate audits, including PR #392 and #432. This is a dated live-leaderboard recheck only. No duplicate candidate identity, no P/D identifiers, no main-index edit, and no third-party data mirrored. Append this update to the prior candidate record rather than opening a new dataset identity.
