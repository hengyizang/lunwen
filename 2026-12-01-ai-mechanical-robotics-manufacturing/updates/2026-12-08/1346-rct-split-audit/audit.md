# RCT evaluation-protocol correction — 2026-12-08

## Scope
This is a substantive correction to existing records D156 / P150, not a new dataset or paper. Selection and technical claims are based on the authors' project page and arXiv full text, not on the repository's prior contents.

## Identity and release
- Paper: Jingbo He, Michael Färber, Roberto Calandra, “RCT: A Robot-Collected Touch–Vision–Language Dataset for Tactile Generalization”.
- arXiv: 2606.31694v1, first submitted 2026-06-30; DOI 10.48550/arXiv.2606.31694.
- Status on authors' page: preprint, under review at CoRL 2026.
- Dataset: Figshare shared link https://figshare.com/s/a5ed417ba6602ccad0f6 ; file_id 65037834; no formal dataset DOI or semantic version identified.
- Authors' page states CC BY 4.0.
- Scale: 29,279 DIGIT tactile frames; 1,832 robot-press contact sequences; 122 industrial reference materials; 7 categories; 3 DIGIT sensors; 0.10 mm indentation increments; 15–17 frames per press. Also one 2048×1536 photograph per material, per-frame force/depth, 54-term tactile vocabulary and metadata.
- Dataset snapshot checked 2026-12-08. This is an audit snapshot, not a claimed new data release.

## Newly verified benchmark evidence
The authors' expanded project page now reports more granular evaluation and an audit of the released TVL/HCT split:
- One representative seed-42 split: tactile→text Recall@1 falls from 80.0% under frame-random overlap to 62.3% when contact-sequence overlap is removed, a 17.7 percentage-point reduction with the encoder held fixed.
- Training directly with held-out sequences yields 62.44% R@1, so the protocol effect is not merely a weaker representation.
- When both sequence and material overlap are removed, the representative split is 20.4% R@1. Across three held-out-material draws, K=20 R@1 averages 25.1 ± 6.1%.
- Audit of the released TVL/HCT split: all 279/279 HCT test contact sequences also occur in training; median nearest same-sequence frame gap is one indentation step; training-free raw-pixel nearest-neighbour recovers the correct sequence at 98.3% top-1.
- Held-out DIGIT sensor instance d3: tactile→text R@1 21.51%, tactile→vision R@1 13.00%; held-out material K=20: 20.35% and 18.87%, respectively.
- Uniformly sampling five shallow-to-deep frames per press (7,055 frames) reaches 68.18% tactile→text and 78.29% tactile→vision R@1, versus full press sampling (22,576 frames) at 62.44% and 70.95%.
- On K=20 held-out materials, RCT encoder category probe is 49.8% (7 classes), versus released TVL encoder 34.2% and random initialization 37.8%. Hard/soft probe remains at or below the 59% majority baseline for every representation.

## Audit interpretation
1. The independent unit is a complete robot press/contact sequence, not an individual tactile frame. Adjacent frames differ by only 0.10 mm and are near duplicates.
2. The released TVL/HCT split is not sequence-disjoint: all 279 test sequences are also represented in training. Its reported test retrieval cannot be interpreted as unseen-contact generalization.
3. Even sequence-disjoint evaluation is not material-disjoint. The deployment-relevant primary split is held-out material; a single K=20 draw is noisy (±6.1 pp), so multiple draws and mean±SD are required.
4. Sensor-instance transfer is also difficult and must be reported separately; a held-out position is not equivalent to a held-out sensor or material.
5. Uniform5 sampling gives a better result with one third of the frames; dense adjacent frames may create near-duplicate false negatives in contrastive learning.
6. Material category information transfers better than hardness: hard/soft performance does not exceed the 59% majority baseline. Do not claim robust tactile hardness recognition.
7. The 1,832 sequences are physical presses, but still come from one robot collection setup and three DIGIT sensors; this is not multi-robot or multi-site replication.

## Reproducibility and limitations
The authors' page links split-generation tools for held-out material (K=2/5/20), category, contact sequence, position, sensor, and frame-random control, plus density filters (full/uniform5/deep5), evaluation scripts and experiment specifications. The project page reports Gemma-3-27B as the VLM descriptor source; two human annotators physically touched all 122 materials. The full data remains at the official Figshare link; this batch does not duplicate the already archived representative press. Dataset licence is CC BY 4.0; code licence is separate (Apache-2.0 per authors' code README), and code licence must not be substituted for dataset licence.

No new raw files were downloaded in this correction; no new local checksum is claimed. Existing D156 archive of one full representative press remains the only locally retained subset. No dataset release/version date is inferred from the website crawl date.

## Record changes
- D156: updated audit snapshot date, split-leakage findings, held-out sensor/material metrics and sampling ablation.
- P150: retained original 2026-06-30 arXiv v1 first-public date; clarified that released TVL/HCT split has sequence overlap and is unsuitable as evidence of sequence-disjoint generalization.
- Dataset/paper counts unchanged. No new D/P identifier assigned.
