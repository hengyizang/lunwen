# LangFabric audit — 2026-12-22

## Decision
Admit as **P266 / D477**: the study contains measurable AI experiments, a directly accessible original multimodal dataset, documented license, and explicit texture-disjoint evaluation. This is a textile-manufacturing quality-inspection resource (AI × smart manufacturing).

## Paper identity and dates
Ni et al., “LangFabric: A Language-Annotated Multimodal Fabric Dataset for Fabric Defect Detection,” Scientific Data, DOI: 10.1038/s41597-026-08651-9. Publisher states first online publication 2026-11-22; received 2026-04-10 and accepted 2026-10-23. Article is marked Article in Press; do not mistake the future/placeholder issue date in the PDF for first-publication date.

## AI experiments
- Dataset: 6,384 image/text pairs from an inline air-jet loom; 16 fabric texture categories, 12 defect types; 5,794 normal and 590 defective images.
- Each sample has a high-resolution JPG and structured TXT description; defective samples also have pixel-level PNG masks.
- Cross-texture protocol: EXP.1 trains textures 1–8 and tests 9–16; EXP.2 reverses the texture groups. UniNet (RGB) compared with ProLearn (RGB+text). ProLearn F1: 0.8853 / 0.9122 in the two directions; UniNet F1: 0.5622 / 0.5203. These are cross-texture results, not cross-factory or cross-machine results.
- AA-CLIP trained on LangFabric and evaluated externally: image-level AUROC 94.50% on AITEX and 87.51% on VisA; corresponding AP 95.98% and 83.43%.
- The dataset paper reports model experiments, but does not establish a prospective production-line acceptance trial.

## Dataset provenance, version, scale, license
- Original release: Figshare DOI 10.6084/m9.figshare.31878400.
- Dataset version: Figshare article record is the canonical release; a separately numbered semantic version was not confirmed in the accessible metadata during this audit.
- Scale: 6,384 paired samples; 5,794 normal / 590 defective; 16 textures / 12 defect categories. Do not count masks and text files as additional samples.
- License: CC BY 4.0, explicitly stated by the publisher's data-availability/usage section. Attribution and change notices required.
- Dataset collection: inline camera above moving fabric in real textile production, air-jet loom; images resized and manually annotated.
- Dataset files are accessible via the Figshare record. Exact archive byte size and Figshare upload timestamp were not independently verified in this run; paper's online date (2026-11-22) must not be silently substituted as the data's upload date.

## Reproducibility and leakage audit
- The paper describes texture-disjoint cross-texture splits, stronger than random image splitting for texture transfer.
- Public release README says predefined train/test splits; the article's two texture-group directions should be treated as the paper protocol. Do not infer that the split is also site-, loom-, operator-, or time-disjoint.
- 590 defective images are only 9.24% of 6,384; defect-type/texture combinations are sparse. Report per-class recall and confidence intervals; aggregate F1 can conceal rare defect failures.
- Structured text is template-based (texture, defect class, structural property, size, location), not free-form operator language. Language generalization should not be overstated.
- AA-CLIP external AITEX/VisA evaluation is useful transfer evidence, but not proof of unseen factory/loom robustness.
- Code is linked from the paper; exact environment lockfile, trained weights, and immutable code commit were not independently pinned in this audit.

## Redistribution
The dataset license is CC BY 4.0, so redistribution is permitted with attribution and change notices. No files were downloaded or mirrored in this batch; consequently no local extraction, cleaning, or SHA-256 is claimed. The official Figshare entry remains the authoritative download source.

## Primary links
- Publisher: https://www.nature.com/articles/s41597-026-08651-9
- DOI: https://doi.org/10.1038/s41597-026-08651-9
- Dataset DOI: https://doi.org/10.6084/m9.figshare.31878400
- Official dataset record: https://figshare.com/articles/dataset/31878400
- Code entry cited by article: https://github.com/yoyoulllll5/LangFabric
