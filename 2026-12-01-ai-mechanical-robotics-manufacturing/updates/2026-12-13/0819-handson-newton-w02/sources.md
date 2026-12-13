# Primary sources — HandsOn update

1. **Official Hugging Face dataset card** (dataset schema, MIT license statement, dated 2026-12-12 additions, file scope, split, provenance and checksum manifests): https://huggingface.co/datasets/Cyan666/HandsOn-Datasets
2. **Original paper, arXiv:2610.26765 v1** (first submitted 2026-10-19; benchmark design and model evaluations): https://arxiv.org/abs/2610.26765
3. **Author project/release documentation** (dated Newton/W02 and PhysX/Wuji1 state supplement announcements, replay/validation protocol): https://github.com/TsinghuaC3I/HandsOn

## Date/version separation
- Paper first public date: 2026-10-19 (arXiv v1).
- Newton + Wuji Hand 2 release: 2026-11-08.
- Newton + Sharpa Wave W02 and PhysX/Wuji1 privileged-state supplement: 2026-12-12.
- This is a dataset release increment to existing D225, not a new paper publication or a new D-number.

## Evidence limits
The 2026-12-12 data-card text states 10,000 raw trajectories, 5,439,036 steps at 30 Hz, 200 shortest recordings per Core task, 400 shards / 298.67 GB, and no assigned split. It does not provide a separate immutable version tag in the text captured for this audit. The paper's 29.1% trained-policy result and GPT-6 zero-shot baseline are paper results; the 110/660 GPT-6.3 Astra result is a later project update. No independent local download/hash was performed.
