# Quantitative Evaluation Protocol

## Objective

Compare PaperBot against:

1. a conventional PDF-based assistant;
2. a retrieval-augmented workflow;
3. a general source-grounded assistant; and
4. the complete PaperBot package.

## Controlled conditions

- Use the same underlying language model when technically possible.
- Use the same question set and requested output format.
- Disable external web search unless a task explicitly requires it.
- Record the files available to each system.
- Preserve prompts, outputs, model versions, and run dates.
- Repeat each condition across multiple runs.

## Task categories

- **Manuscript-direct:** answer is explicitly stated in the manuscript.
- **Cross-document:** answer requires manuscript and supplementary information.
- **Figure-data:** answer requires source data associated with a figure.
- **Numerical validation:** answer requires recalculation.
- **Author context:** answer requires author-supplied interpretation or limitations.
- **AI-ready export:** task requires standardized records and provenance.
- **Insufficient evidence:** correct behavior is a transparent refusal or insufficiency report.

## Core 3C metrics

- **Compliance:** adherence to requested structure, scope, and evidence requirements.
- **Completeness:** inclusion of every required field or component.
- **Correctness:** agreement with expert ground truth and supporting evidence.

## Additional metrics

- source traceability;
- unsupported-claim rate;
- numerical-verification success;
- figure-to-data linkage success;
- author-context recovery;
- machine-readable export validity;
- provenance completeness; and
- appropriateness of refusal when evidence is insufficient.

## Interpretation

PaperBot may not materially outperform simpler assistants on questions answered directly by the manuscript. Its distinctive value should be tested on tasks that require raw data, author context, cross-resource linkage, verification, standardized export, or detailed provenance.

See the files in `evaluation/` for a ready-to-use benchmark and scoring template.
