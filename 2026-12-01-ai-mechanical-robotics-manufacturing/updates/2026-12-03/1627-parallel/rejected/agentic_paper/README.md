# Agentic Paper evidence audit — defer/reject from main list

## Decision

**Do not add this item to the main dataset/paper list yet.** The 2 December 2026 article reports a real controlled LLM experiment, but its cited permanent archive does not contain the raw 1,000-point benchmark dataset, the benchmark questions used in the paper/supplement, exact run prompts/configuration, run-level generations, judge outputs, or scoring artifacts. The archived benchmark materially differs from the published benchmark.

This is a substantive reproducibility correction, not a positive dataset addition.

## Paper and actual AI experiment

- Paper: *Agentic Paper: From Tacit Expertise to AI-Ready Scientific Data and Knowledge Corpora*.
- Publisher date / version of record: 2026-12-02.
- DOI: <https://doi.org/10.1007/s40192-026-00487-w>.
- Article license: CC BY 4.0.
- Model/task: GPT-5.6 Sol High answered a seven-question benchmark under three evidence-access conditions: manuscript-only PDF assistant, standard RAG, and a complete Agentic Paper package.
- Experimental unit: one fresh-session response generation. Ten generations per condition, 30 runs total. Web access was disabled.
- Evaluation: predefined ground truth; shared tasks scored by Compliance, Completeness, and Correctness (3C); extended-resource tasks classified as full completion, partial completion, appropriate abstention, or unsupported completion. A separate GPT-5.6 Sol High session acted as rubric judge.
- Reported results: shared-evidence 3C was 98.9 ± 2.3% for PDF and 100.0 ± 0.0% for RAG and Agentic Paper. On extended-resource tasks, PDF and RAG appropriately abstained in 100% of cases; Agentic Paper fully completed 75% and partially completed 25%; no unsupported completion was reported across 30 runs.
- Q006 generated all 1,000 Fig. 3 observations in all ten Agentic Paper runs, but did not match every frozen schema field name, hence partial rather than full completion.

## Data/version audit

The paper's Data Availability statement identifies Zenodo DOI <https://doi.org/10.5281/zenodo.21961688> as the permanent archive of “Agentic Paper v1.0.0.” The fixed record actually identifies:

- title: *PaperBot: Platform-Independent Scientific Publication Package Specification and Validator*;
- version: v1.0.0;
- publication date: 2026-08-16;
- resource type: software;
- archive-level license: MIT;
- one ZIP: 50,691 bytes; MD5 `8418db952fe7f3a4d7e7d7488a8f455b`; SHA-256 `e8cfae1376f9bf275fbd3c17f957c6a500afa42e21d048437a17efe610418803`.

The ZIP has 66 entries (44 files), 113,619 uncompressed file bytes. Its included minimal example is a four-row synthetic temperature/yield table (5 lines including header, 60 bytes), not the paper's 1,000-point Gaussian benchmark dataset. The validator confirms only that this toy package is structurally valid.

## Material mismatch

| Evidence | Q003/Q004 target | Figure label | Raw 1,000 values | Run artifacts |
|---|---|---|---:|---:|
| Published article | descriptive statistics / independent validation of Gaussian source data | Fig. 3 | claimed available to Agentic Paper condition | summary only |
| Publisher supplement | same Gaussian tasks, with frozen ground truth and 30 run classifications | Fig. 2 | absent | aggregate/per-run class table only |
| Zenodo v1.0.0 archive | highest value in a four-row synthetic temperature/yield table / recalculate max | Figure 1 | absent | absent |

The DOI archive therefore cannot reproduce the experiment described in the article. It also uses a generic four-condition protocol (including “general source-grounded assistant”), whereas the article evaluates three conditions.

## Split, leakage, and validity risks

- There is no train/validation/test split; this is a repeated prompting benchmark, not supervised model training. The relevant holdout is the frozen question/ground-truth set versus response-generation sessions.
- Runs are fresh sessions, but model decoding settings, seeds, full prompts, timestamps, exact model snapshot, and run outputs are not archived. Repetition with one underlying model is not independent model replication.
- The same model family is generator and judge. Separate sessions reduce context carryover, but do not remove correlated model bias. No independent human expert scoring is reported.
- The Zenodo benchmark was public on 2026-08-16, before the 2026-12-02 version of record. The experiment date and the model's training-data cutoff are not reported, so benchmark exposure/contamination cannot be ruled out even though web access was disabled during runs.
- Figure numbering is inconsistent (article Fig. 3; supplement Fig. 2), and the archived benchmark is a different toy task. These are direct provenance/linkage failures, not cosmetic metadata differences.

## Reproduction checks performed

- Retrieved the publisher supplement and fixed Zenodo record.
- Verified the ZIP SHA-256 and record MD5.
- Inspected all archive names for Gaussian data, Fig. 2/3 sources, frozen runs, outputs, and scoring artifacts; none were present.
- Ran the archived validator against the included minimal package: `valid=True`, no errors or warnings.
- Ran the toy maximum-yield script: maximum yield 84.2 at 80 °C.
- Final local core-index deduplication found no existing DOI/title/Zenodo match as of 2026-12-03 Shanghai time.

## Promotion condition

Reconsider only if the authors/publisher deposit a versioned archive containing the exact 1,000-point source data, the seven published questions and frozen ground truth, exact model/run configuration and prompts, all 30 generations, judge outputs/rubrics, and scoring code/results with an explicit license.
