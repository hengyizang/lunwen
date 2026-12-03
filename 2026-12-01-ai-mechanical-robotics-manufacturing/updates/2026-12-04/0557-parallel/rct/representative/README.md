# RCT representative full press

This is one complete author-published RCT robot press for `material_0701420`,
position 1, DIGIT sensor 1: one no-contact rest frame, 16 consecutive contact
frames, the material photograph, and the per-frame robot-height / indentation /
force values embedded in the official project page.

- Official project/data description: <https://faerber-lab.github.io/RCT/>
- Full official data entry: <https://figshare.com/s/a5ed417ba6602ccad0f6>
- Paper: <https://arxiv.org/abs/2606.31694v1>
- Source asset root: <https://faerber-lab.github.io/RCT/static/data/material_0701420/>
- Dataset license stated by the authors and Figshare: CC BY 4.0.

`press_metadata.csv` preserves the author values. The project page labels the
force channel as `|f_z|` but does not expose a physical unit in the embedded
demo, so the column is deliberately named `force_fz_author_units`; it must not
be relabeled as newtons without evidence from the full release.

The subset is 1/1,832 contact sequences and is only a format/provenance sample,
not a statistically representative train/test subset. Do not split its frames:
one robot press is the independent experimental unit.
