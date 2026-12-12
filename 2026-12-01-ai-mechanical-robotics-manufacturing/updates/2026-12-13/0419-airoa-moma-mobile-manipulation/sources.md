# Primary sources — P269 / D480 AIRoA MoMa

Audit date: 2026-12-13 04:19 Asia/Shanghai

1. Paper, arXiv full text — Takanami et al., AIRoA MoMa: A Fleet-Scale Platform for Mobile-Manipulation Data Collection, Conversion, and VLA Pre-Training, arXiv:2611.40310 v1, first submitted 2026-11-30.
https://arxiv.org/abs/2611.40310
Evidence: paper identity/date, raw-pool vs internal CPT vs public core distinctions, data schema, dataset counts, model recipe, real-robot results, trial protocol and limitations.

2. Official dataset card — AIRoA MoMa 5k, Hugging Face dataset. Observed revision 2681f22, card labelled v3.0.
https://huggingface.co/datasets/airoa-org/airoa-moma-5k
Evidence: dataset identifier, counts, storage layout, custom license metadata, gated access fields, exact Japanese terms embedded in the card.

3. Official storage bucket — AIRoA MoMa 5k original per-episode layout.
https://huggingface.co/buckets/airoa-org/airoa-moma-5k
Evidence: companion v2.1 layout and large storage footprint. Not treated as a separate dataset.

4. AIRoA official release announcement, dated 2026-08-03; states public release occurred on 2026-07-31.
https://airoa.org/updates/20260803/487/
Evidence: official release date, approximately 5,000 h, 68 task types, released π0.5-derived model and training code entry points.

5. Japanese METI / GENIAC official project result — public data summary and access conditions.
https://geniac.meti.go.jp/selection_data_3/result/result_detail/index.html
Evidence: 1,184,259 successful episodes, approximately 5,025 h, HSR and access by agreeing to terms and completing the form.

6. Model checkpoint — AIRoA π0.5 HSR base.
https://huggingface.co/airoa-org/airoa-pi05-hsr-base
Included only as a separate reproducibility artifact; its license is not inferred from the dataset card.

7. Training source code — AiroPi.
https://github.com/airoa-org/airopi-share
Used only as a paper-linked reproducibility pointer, not as a research fact or license source.