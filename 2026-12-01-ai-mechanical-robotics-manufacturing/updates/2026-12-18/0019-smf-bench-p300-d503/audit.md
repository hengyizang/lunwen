# P300 / D503 — SMF-Bench v1.0 audit

**As-of:** 2026-12-18 (Asia/Shanghai)  
**Paper:** Zahra Sadeghi, Danish Tiro Galebotswe, Naichen Shi, Jian Cao, Ping Guo, “SMF-Bench: Measuring and Closing the Knowledge Gaps of Large Language Models in Sheet Metal Forming.”  
**First public release:** arXiv v1, 2026-12-15. **Identifier:** arXiv:2612.23759; arXiv-issued DOI 10.48550/arXiv.2612.23759. No journal DOI or peer-reviewed publication verified in this pass.  
**Dataset:** SMF-Bench v1.0 first released in the author repository on 2026-11-03 (initial dataset commit 89d887db24ed60f5a69f9e0c0f547d7aa56f42fe). The latest repository snapshot observed for this audit is commit dc16ecf2a9361a487e4798941c6c4196d53b2d1e (2026-12-14); the L1/L3a data files themselves were last committed in the initial v1.0 commit.

## Admission rationale
This qualifies as a domain-specific AI benchmark: ten proprietary/open-weight LLMs were actually tested, with closed-book, RAG, structured Open Knowledge Format (OKF), hybrid and contextual-reranked RAG (CR-RAG) conditions. The paper also evaluates ten complete sheet-metal process-planning cases across seven forming processes. This is not a physical sensor dataset; it is a source-grounded engineering-knowledge benchmark.

## Dataset scope and units
- 2,839 questions in v1.0, each linked to a page in a source; 546 technical sources yielded questions.
- The paper’s knowledge corpus contains 582 documents / 17,277 pages dated 1949–2026; 36 documents were used for RAG/OKF but did not yield questions. The source documents themselves are **not redistributed**.
- Levels: L1 595 multiple-choice; L2 605 multi-select; L3a 344 numerical; L3b 139 multi-step numerical; L4 1,156 open mechanism/process-choice questions. L1o is a 592-item no-options variant of L1, not an extra 592 unique base questions.
- Topic coverage: 12 categories; process tags cover 11 processes, with 1,026 questions general/not tied to one process.
- Ancillary knowledge assets: 18,815 RAG passages, 5,985 linked OKF concept pages (plus reference pages), 30,182 links; ten process-planning case studies; gap-filling workflow added 873 public references.

## Actual AI experiments and reported results
- Ten LLMs: six proprietary and four open-weight. Closed-book overall scores range from 66.3% (gpt-oss-120B) to 92.7% (GPT-6.1 Sol). Each model was run once per benchmark condition using default settings; all knowledge conditions used the same 2,000-word context.
- L4 open-ended questions were the hardest: 34.7% of answers contained at least one major technical error closed-book. CR-RAG reduced this to 17.3% and raised mean overall score from 81.9% to 89.3%.
- Ten process plans (four deep-drawn parts and one each for roll forming, flow forming, stretch forming, hydroforming, air bending, and blanking/piercing); each model answered each case three times per condition. Closed-book benchmark score correlated with mean case score at Spearman rho=0.93 (n=10 models; p<0.001). CR-RAG raised mean case score 76.7%→80.5% and lowered critical-error rate 23%→17%.
- Human spot-check: 500 questions checked against source pages; two reported samples had 97% and 99% correctness. For L4 judge validation, blind human/judge weighted kappa was 0.82 and 0.79 for key-point grades; major-error agreement was weaker/moderate (kappa 0.50 and 0.68).

## Split, leakage and validity audit
- There is **no train/validation/test split** for the 2,839-question benchmark: it is a fixed evaluation set. Do not randomly split questions and call that an independent held-out benchmark.
- The 582-source corpus spans 1949–2026. Models may have encountered some public source material during pretraining; the paper does not establish contamination-free model knowledge. The benchmark itself is newly curated, but question-level pretraining exposure cannot be ruled out.
- The paper reports one run per model per benchmark condition. API/model snapshots, decoding parameters and repeated-run variance are not sufficiently pinned for exact replication of proprietary systems.
- Open-ended L1o/L4 scoring uses Gemini 4 Argon as judge; the human audit is useful but agreement on major errors is materially weaker than agreement on key-point coverage.
- The rho=0.93 association is across only ten model points and ten process-planning cases, not a causal guarantee or broad independent industrial validation.
- The paper’s v1.0 ERRATA file explicitly lists three known ambiguous L2 items (R0137-Q2, R0094-Q2, R0045-Q2), discovered after freeze and deferred to v1.1. Exclude/flag these in strict comparative reruns.
- Source documents are not redistributed. The dataset repository is MIT-licensed, but the question-level evidence includes short source excerpts; retain attribution and do not bundle the underlying books/articles/manuals. Confirm third-party rights separately before commercial republication of excerpt-bearing subsets.

## Reproducibility
The author release includes question JSONL, answer keys, source list, OKF pages/build scripts, RAG/CR-RAG index-rebuild scripts, gap-filling reference list, ten case-study tasks, answer keys and scoring scripts. Some case scripts contain author-machine absolute paths and need adaptation. Model endpoints/API snapshots are not fully reproducible from the public package.

## Curated subset
A six-record representative JSONL subset (three L1 and three numerical L3a/L3b-style items) was extracted and normalized from the official v1.0 question files. It intentionally omits original source documents and retains compact evidence/provenance notes.  
- Records: 6; UTF-8 bytes: 4,528  
- SHA-256: ac60b760fbfa2f0330b1cdec2d817a61684d140664e43b6d0ffaa40bec512e6f  
- Upstream: official L1.jsonl and L3a.jsonl in pinned repository snapshot; see sources.md.  
- License: upstream dataset MIT; attribution retained. No source PDFs/manuals redistributed.

## Decision
**Admit P300 / D503**, with explicit caveats: knowledge benchmark rather than physical manufacturing data; no benchmark split; single-run model evaluations; potential pretraining exposure; three known L2 errata; no redistribution of the source-document corpus.
