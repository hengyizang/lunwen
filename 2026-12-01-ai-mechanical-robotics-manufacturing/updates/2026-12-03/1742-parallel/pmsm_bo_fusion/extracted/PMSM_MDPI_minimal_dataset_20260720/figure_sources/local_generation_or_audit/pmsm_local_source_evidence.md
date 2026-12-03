# PMSM Local Source Evidence Notes

This note records the source checks used for the final figure/table pass.

## Directly Re-read In This Pass

- `D:\Motor Detect\v2prime_pilot 4\logs\fair_ideal.log`
  - line 36: BO weights `alpha_R=0.393`, `alpha_psi=0.836`.
  - lines 43-47: ideal ID/mid/far/xtm/ext fusion, v15, and Attn-LSTM total MAE.
  - line 45: far per-channel fusion `R=0.0842`, `psi=0.0158`.
  - line 50: ideal five-bucket fusion summary.
- `D:\Motor Detect\v2prime_pilot 4\NON_SATURATION_BUNDLE_RESULTS_FOR_REMOTE_AGENT.md`
  - lines 80-83: residual range and LS error summary for the non-saturation realism bundle.
  - lines 96-101: ideal and full_mild_harmonic fusion/v15/Attn five-bucket totals.
  - lines 111-114: compact saturation/full structural boundary values.

## Previously Confirmed Project Sources Used

- `D:\Motor Detect\v2prime_pilot 4\SASEN Branch-Agnostic 收口实验.md`
  - lines 12-13: far/xtm v15+SASEN upper-bound totals.
  - lines 35-36: far-channel R/psi comparison for v15, SASEN, and v15+SASEN.
  - lines 50-54: ID/mid/far/xtm/ext upper-bound totals.
- `D:\Motor Detect\v2prime_pilot 4\R_identifiability_theory_v2.md`
  - lines 82-90: fine offset-bin R/psi MAE and R-gradient cosine data.
  - lines 190-194: CRLB floor table for ID/far/ext.
  - lines 233-239: far epsilon_R vs CRLB comparison across methods.
- `D:\Motor Detect\v2prime_pilot 4\R_channel_identifiability_limit.md`
  - lines 182-185: compact text source for condition-number and independent-energy/sin(theta) interpretation.
- User-supplied terminal rerun in this conversation:
  - `eval_perchannel_branches.py --bucket ID` and `--bucket mid` output supplied the real ID/mid per-channel v15, Attn, and fusion values used in Figure 4.

## Machine Checks Performed

- `pmsm_figures_tables_audit.md`: English tables 1-8 match expected values exactly; Chinese tables 1-8 match the same numeric signatures; embedded DOCX media hashes match the PNG sources; Figure 3-6 source script contains the expected numeric literals.
- `audit_docx_figure_layout.py`: both English and Chinese DOCX files contain 6 images, no placeholders, all inserted images are within the 6.5-inch text width, and each image is followed by its figure caption.
