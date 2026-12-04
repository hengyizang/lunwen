# Bi3 survey consent-scope correction

## Finding

The official README and paper describe 285 survey responses and 78 comments from 57 consenting participants: 17 at UM and 40 at LAAS. The official ZIP central directory contains 37 survey CSV files. A file-level row-count audit gives 370 rows, exactly 74 participants × five controller conditions: 170 rows at UM and 200 at LAAS. The 85-row difference equals 17 additional UM participants × five conditions.

This is an unresolved consent-scope inconsistency. It does not establish that the publisher acted unlawfully, but it means redistribution of any participant-level survey row cannot be treated as cleared until the authors or institution identify which rows belong to the 57 consenting participants.

## Repository action

- Removed the previously extracted `um16_survey.csv` representative from the current main branch.
- Kept non-survey robot trajectory and ROS metadata representatives.
- Kept only aggregate file/row counts for the survey audit; this batch contains no survey row, participant response or free-text comment.
- Updated D88/P79 to warn against extraction, use or redistribution of the survey tables pending clarification.

The old blob may remain reachable through repository history. It should not be reused or propagated. If the authors confirm that the affected rows lack redistribution consent, a history-rewrite decision will require repository-owner coordination.

## Evidence

- Official dataset: <https://doi.org/10.5281/zenodo.24715011>
- Dataset paper: <https://arxiv.org/abs/2605.06863v1>
- Official README snapshot and ZIP64 inventory: `../../2026-12-03/1827-parallel/d88_bi3_correction/`

Audit date: 2026-12-04 (Shanghai).
