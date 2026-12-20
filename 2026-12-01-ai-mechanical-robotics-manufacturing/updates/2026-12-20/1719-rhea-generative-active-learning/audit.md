# Candidate audit — generative active learning for refractory high-entropy alloys

Audit date: 2026-12-20 (Asia/Shanghai)  
Status: **paper candidate; no P/D identifier assigned**. Concurrent open PRs contain overlapping P/D allocations; assigning a number without reconciling those branches would risk collision. No core index was modified.

## Bibliographic identity and chronology

YuXiang Wu, Jie Wang, Kaiju Lu, Ran Duan, Jiamao Hao, Pengyu Lv, Xiubing Liang, “A generative active learning approach to accelerate discovery of refractory high-entropy alloys with high strength-ductility synergy,” *npj Computational Materials* (Article in Press), DOI [10.1038/s41524-026-02426-x](https://doi.org/10.1038/s41524-026-02426-x).

Publisher chronology: received 2026-05-20; accepted 2026-11-10; first published online 2026-12-09. The available publisher version is Article in Press and may be replaced by the Version of Record.

## Actual AI experiment

A closed-loop generative active-learning workflow combines:
- a six-element conditional diffusion composition generator for Nb–Mo–Hf–Ta–W–V;
- CALPHAD thermodynamic phase-stability filtering;
- a multi-physics surrogate suite, including random-forest regression for room-temperature compressive fracture strain, an empirical/physics-based high-temperature strength model, and crack-sensitivity descriptors;
- acquisition using farthest-point diversity, RF tree-disagreement uncertainty, and later performance-driven selection;
- four experimental synthesis/testing iterations, feeding new measured properties back into the generator and surrogate.

The initial literature-derived dataset contains 98 consolidated composition–property records. The room-temperature fracture-strain surrogate uses 98 records, randomly split 8:1:1 with a fixed seed. The selected RF used 221 trees, max depth 24, max_features 1.0, min_samples_split 6, min_samples_leaf 1; five-fold CV was used for model selection. Reported test R²=0.792 and normalized-space RMSE=0.41. Preprocessing was fitted on training data only.

Across four rounds, six candidate alloys were synthesized and tested. The highlighted Nb₅Mo₃Ta₆₄W₂₇V₁ reached 296 MPa compressive yield strength at 2273 K and 30.3% room-temperature compressive fracture strain. Earlier selected compositions included Nb₄₀Mo₅Ta₁₅W₄₀, Mo₂₀Ta₃₇W₂₅V₁₈, Nb₅Mo₁₀Ta₃₅W₅₀ (363 MPa UHT yield strength), and Nb₃₀Mo₁₈Ta₃W₄₉ (327 MPa, 14.3% RT strain).

## Data access, date, scale and rights

The publisher states that raw data and generated alloy compositions are included in the online Supplementary Materials: detailed data in Table S6; feature and processed data in Tables S2–S3. The primary tabular research data are therefore accessible through the publisher supplement, not a separately versioned repository dataset. No separate dataset DOI, independent data version, or standalone dataset licence is stated.

The article is CC BY-NC-ND 4.0. Do not mirror, transform, or redistribute extracted/adapted tables as a new dataset without confirming applicable rights. This audit records the official publisher/supplementary entry only; no raw data were downloaded or extracted and no checksum is claimed.

The historical literature data and six newly synthesized candidates are distinct data strata. The 98-record training corpus is not equivalent to the six newly validated alloys. The paper does not provide a separately dated release/version for the historical corpus.

## Reproducibility and limitations

- The authors state that generated/analysed code is not publicly available because the research modules remain under development/validation; code is available from corresponding authors on reasonable request.
- Supplementary Tables S2/S3/S6 provide raw/processed composition-property information and generated compositions, but the full software pipeline is not independently executable from public materials alone.
- The RF split is a random composition-record 8:1:1 split, not leave-one-source-paper-out or leave-one-alloy-family-out. Literature-source/protocol correlation may remain across splits.
- The RF test metric is a small-data retrospective surrogate result, not evidence of broad out-of-family generalization.
- Six experimental candidates over four rounds provide direct closed-loop validation, but the small number does not isolate the generator's contribution against a matched non-generative acquisition baseline.
- High-temperature labels are partly supplemented by the Maresca–Curtin physics model where direct measurements are sparse; imputed values are not independent experimental measurements.
- The 296 MPa / 30.3% result is one candidate's measured property combination, not a model test-set score.

## Disposition

Retain as a high-value **paper candidate** pending identifier reconciliation and any future public code/data release. Do not create a D record for supplement-only tables, do not claim full code reproducibility, and do not redistribute data.
