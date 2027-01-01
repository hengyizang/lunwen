# Sources — PhysFD candidate audit

1. arXiv record and full text: https://arxiv.org/abs/2612.24409
   - First submission date and abstract claims: arXiv metadata.
   - Method: physical bearing/gear signal equations, four physical condition axes, signal–formula contrastive alignment and masked time-series modelling.
   - Experiment setup: 10B synthetic time points, 1024-sample input, 32 patch length, 30% masking; 20 real-world datasets; K-shot few-shot evaluation; remaining samples as test; five seeds.
   - Results: mean F1 87.4±0.6 and accuracy 87.8±0.7; baseline comparison and ablations in Tables 1 and 3 / Appendix F.
   - Limits: source dataset inventory is described in Appendix E; the inspected record did not identify a public code/data repository or licence for the generated synthetic corpus.

2. Relevant exact evidence in the arXiv full text:
   - Method and signal-formula alignment: Sections 3 and equations (1)–(15).
   - Experimental protocol: Section 4, lines describing 20 datasets and K∈{1,3,5}.
   - Main results and ablations: Tables 1 and 3.
   - Scaling and fidelity: 0.5B–10B time points; 14/20 datasets with fidelity >0.70.
   - Limitations: authors state future expansion to motors/engines and continuous degradation is future work.

3. This is a paper-level candidate audit, not a claim that the third-party datasets or generated synthetic data are licensed for redistribution.
