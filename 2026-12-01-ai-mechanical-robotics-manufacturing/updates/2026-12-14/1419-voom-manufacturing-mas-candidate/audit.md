# Candidate audit — Multi-agent LLM information access in a 3D-printing factory demonstrator

**Disposition: candidate/research note only; no P/D identifier assigned.**

## Paper
- Ngoc Bach Nguyen, Sam Brooks, Zhengyang Ling, “Evaluating the use of LLM-based multi-agent systems for internal information sharing and access within manufacturing”.
- Springer *The International Journal of Advanced Manufacturing Technology*.
- Published online: 2026-11-06.
- DOI: https://doi.org/10.1007/s00170-026-19467-7
- Open-access article; the paper is not a public release of the underlying demonstrator data.

## Actual AI experiment
- Three task classes (packing-list lookup, machine/part traceability, certification-date verification) across four data-quality conditions: clean, whitespace corruption, truncated identifiers, severed relational links.
- Nine human participants completed 90 tasks (10 each).
- Six LLMs were benchmarked: Claude Sonnet-4, Claude Haiku, DeepSeek Reasoner, DeepSeek Chat, o4-mini and GPT-4o mini. Architecture comparisons included deterministic, zero-shot, RAG, single-agent loop and multi-agent system.
- Claude Sonnet-4 reached 94.1% mean accuracy versus 62.2% for unassisted human participants in the reported comparison. Best humans still outperformed all models. MAS was robust to whitespace and severed links but vulnerable to truncated identifiers and verbose prompts.
- The controlled VOOM 3D-printing demonstrator is not a live production deployment. The paper itself calls for future validation with live industrial datasets and manufacturing operators.

## Data and reproducibility boundary
- The VOOM demonstrator dataset and related data are available from the corresponding author upon reasonable request, not via a public, versioned, licensed download.
- Therefore no public data release date, immutable data version, data licence, or public checksum can be recorded.
- The article's AI experiments are substantive, but the data-access/licensing requirement for the main dataset list is not met. Keep as a literature candidate only.

## Sources
- Publisher full text: https://link.springer.com/article/10.1007/s00170-026-19467-7
- DOI: https://doi.org/10.1007/s00170-026-19467-7
- Publisher data availability statement: VOOM demonstrator dataset available from corresponding author upon reasonable request.

No dataset files were downloaded or redistributed. No data identifier assigned.
