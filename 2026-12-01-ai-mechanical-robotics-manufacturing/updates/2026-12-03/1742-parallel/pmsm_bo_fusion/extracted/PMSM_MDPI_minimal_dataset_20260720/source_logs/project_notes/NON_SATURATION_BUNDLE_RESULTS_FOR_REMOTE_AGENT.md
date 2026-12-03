# Non-Saturation Realism Bundle Results for Remote Agent

## Decision: No Training Rerun Needed

No rerun is needed. The required simulation data, converted model-side data, fair-retrain logs, and verification logs already exist locally and match the expected paper-compression evidence.

The verification command was:

```bash
cd "/Users/jingkai/Downloads/v2prime_pilot 4"

export PROJ="/Users/jingkai/Downloads/v2prime_pilot 4"
export MATROOT="/Users/jingkai/Downloads/Claude_Matlab 3"

python3 verify_non_saturation_bundle.py \
  --proj "$PROJ" \
  --matroot "$MATROOT" | tee non_saturation_bundle_report.md
```

The script completed successfully. Therefore, do not rerun MATLAB generation, `.mat` to `.pt` conversion, or fair retraining unless these files are later deleted or changed.

## 1. File Verification

All required files and directories are present.

| Item | Status | Path |
| --- | --- | --- |
| Simulation `full_mild_harmonic` data | OK | `/Users/jingkai/Downloads/Claude_Matlab 3/matlab_data_v2_full_mild_harmonic` |
| Model-side converted data | OK | `/Users/jingkai/Downloads/v2prime_pilot 4/pt_kit/full_mild_harmonic` |
| Main fair-retrain log | OK | `/Users/jingkai/Downloads/v2prime_pilot 4/logs/fair_full_mild_harmonic.log` |
| Ideal fair-retrain log | OK | `/Users/jingkai/Downloads/v2prime_pilot 4/logs/fair_ideal.log` |
| Saturation-only fair-retrain log | OK | `/Users/jingkai/Downloads/v2prime_pilot 4/logs/fair_full_sat.log` |
| Full structural fair-retrain log | OK | `/Users/jingkai/Downloads/v2prime_pilot 4/logs/fair_full.log` |
| Enhanced-dir verification log | OK | `/Users/jingkai/Downloads/Claude_Matlab 3/matlab_data_v2_full_mild_harmonic/verify_log_enhanced_dir.txt` |
| Full-mild verification log | OK | `/Users/jingkai/Downloads/Claude_Matlab 3/matlab_data_v2_full_mild/verify_log_full_mild.txt` |
| Mild generation log | OK | `/Users/jingkai/Downloads/Claude_Matlab 3/matlab_data_v2_full_mild/gen_log_mild.txt` |

## 2. Dataset Construction Check

The construction is confirmed as a non-saturation realism bundle.

`main_v2_full('mild')` generated `matlab_data_v2_full_mild/` with:

```text
sat=[0.00 0.00] Ldq=4.00e-04 Rc=625.0
```

Then `enhance_dataset_v2('harmonic', 'matlab_data_v2_full_mild', 'matlab_data_v2_full_mild_harmonic')` added the signal-level realism factors:

- measurement noise
- ADC quantization
- inverter harmonics, 5/7/11/13 injected in abc and transformed to dq

Therefore:

```text
matlab_data_v2_full_mild_harmonic
= noise + quantization + inverter harmonics + cross-coupling + iron loss
  without magnetic saturation
```

Important wording rule:

> Do not call `full_mild_harmonic` "light saturation + harmonics."

Use:

> non-saturation realistic bundle

or:

> noise, quantization, harmonics, cross-coupling, and iron loss, without magnetic saturation.

## 3. Simulation-Side Robustness

From `verify_log_enhanced_dir.txt`:

| Metric | Observed |
| --- | --- |
| Ideal-form residual range | 1.792-1.905 V |
| Max parameter median error | 0.69% |
| Max parameter mean error | 0.87% |
| Max p90 error | 1.83% |
| Gate result | all params median and mean < 5% |

Interpretation:

> The combined non-saturation realism factors were injected, as shown by the elevated residual band around 1.8-1.9 V, but the multi-window integral-LS observer remains accurate. This supports using `full_mild_harmonic` as the compact robustness evidence for non-saturation realistic disturbances.

## 4. Compact Five-Bucket Model Results

All values are epsilon MAE, 3-seed mean.

| Variant | Method | ID | mid | far | xtm | ext | alpha_R / alpha_psi |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ideal | Fusion | 0.0210 | 0.0334 | 0.0500 | 0.0612 | 0.0799 | 0.393 / 0.836 |
| full_mild_harmonic | Fusion | 0.0227 | 0.0349 | 0.0524 | 0.0628 | 0.0795 | 0.393 / 0.836 |
| ideal | v15 physics | 0.0245 | 0.0387 | 0.0562 | 0.0690 | 0.0889 | 0.393 / 0.836 |
| full_mild_harmonic | v15 physics | 0.0261 | 0.0392 | 0.0594 | 0.0695 | 0.0862 | 0.393 / 0.836 |
| ideal | AttnLSTM | 0.0243 | 0.0375 | 0.0569 | 0.0710 | 0.0914 | 0.393 / 0.836 |
| full_mild_harmonic | AttnLSTM | 0.0269 | 0.0394 | 0.0571 | 0.0724 | 0.0917 | 0.393 / 0.836 |

Key interpretation:

> Compared with the clean ideal data, the non-saturation realism bundle only changes fusion far MAE from 0.0500 to 0.0524, while preserving the exact same BO trust split, alpha_R=0.393 and alpha_psi=0.836. The five-bucket trend is stable rather than far-only cherry-picking.

## 5. Saturation Boundary Mini-Table

| Variant | Meaning | Fusion far | v15 far | Residual indicator |
| --- | --- | --- | --- | --- |
| ideal | clean | 0.0500 | 0.0562 | about 0.85-0.99 V/index baseline |
| full_mild_harmonic | non-saturation realism bundle | 0.0524 | 0.0594 | 1.8-1.9 V; LS max mean 0.87% |
| full_sat | saturation only | 0.0613 | 0.0809 | about 13.4 V / 24.6 residual-index boundary |
| full | saturation + cross-coupling + iron loss | 0.0569 | 0.0763 | about 12.9 V / roughly 25 residual-index boundary |

Keep the residual-unit distinction clear:

- `full_mild_harmonic` residuals are voltage residuals in the 1.8-1.9 V band, with LS parameter mean still below 0.87%.
- `full_sat` and `full` are saturation-boundary cases with much larger physical mismatch indicators. These should be discussed separately as constant-parameter d-q model boundary cases.

## 6. Paper Claim

Suggested sentence:

> Compared with the clean dataset, the non-saturation realism bundle changes the deployable fusion far MAE only from 0.0500 to 0.0524 and preserves the same BO trust split (alpha_R=0.393, alpha_psi=0.836), indicating that noise, quantization, harmonics, cross-coupling, and iron loss do not materially damage the physics-data fusion under the tested intensities; saturation is treated separately as the model-boundary case.

## 7. Recommended Paper Narration

Use the compressed main-text comparison:

1. `ideal`: clean baseline.
2. `full_mild_harmonic`: non-saturation realism bundle.
3. `full_sat` / `full`: saturation-boundary limitation.

This supports the shorter paper narrative:

- Realistic disturbances that do not destroy the constant-parameter d-q assumption do not materially break the method.
- The BO trust split remains stable under the non-saturation bundle.
- Magnetic saturation is the separate boundary because it makes inductance state-dependent and violates the constant-parameter observer assumption.

## 8. Commands Only If Artifacts Are Missing Later

No rerun is needed now. If files become missing, use the minimum fair-retrain command:

```bash
cd "/Users/jingkai/Downloads/v2prime_pilot 4"
conda activate cs441

export PROJ="/Users/jingkai/Downloads/v2prime_pilot 4"

python3 fair_retrain_eval.py \
  --proj-root "$PROJ" \
  --data-dir "$PROJ/pt_kit/full_mild_harmonic" \
  --suffix "" \
  --variant-name full_mild_harmonic \
  --ckpt-out "$PROJ/matlab_eval/ckpt_kit_full_mild_harmonic" \
  --seeds 42 43 44 \
  --epochs 120 \
  --lam 20
```

Do not change the seed set, `lambda_phys=20`, or the warm-up schedule if the goal is paper consistency.

