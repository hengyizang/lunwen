# E9 external validation — protocol (fixed 2026-11-04 ~08:10, BEFORE any data transcription or prediction)

Approved by the author ("go", 2026-11-04) after the search gate passed (`study2/revisions/E9_SEARCH_RESULT.md`).

## Alloys and tests (primary analysis)
| Alloy | Source | Tests used | Excluded (logged) |
|---|---|---|---|
| 42CrMo4 +QT | FABEST database, Zenodo 10.5281/zenodo.23603840, `FAB_v20261023.xlsm`, sheets FAB060/062/064/065/070/072/074/075 | every broken specimen: axial, torsion, proportional and 90-deg OOP (tau_a/sigma_a 0.577); stress control | run-outs / interrupted, grip or fretting failures |
| 18Ni300 maraging, LPBF as-built | Karolczuk et al. IJF 184 (2024) 108319, Mendeley 10.17632/jrz7jcfbr8.1, `MS1_Cases_1_6.xlsx` | all tests with a crack (zero mean): axial, torsion, IP and 90-deg OOP; stress control (nominal elastic stresses) | the 2025 mean-stress set |
| AM30 Mg extrusion | Roostaei PhD thesis (Waterloo 2017) Tables 3.2 (ED axial), 4.1 (torsion), 4.2 (axial-torsional) | ED axial, torsion, IP / 45 / 90 deg; strain control | Table 3.3 (TD axial: loading direction differs from the tube axis of the other tests) |
| AZ80 Mg, extruded + forged (condition E, LD) | Gryguc PhD thesis (Waterloo 2019) Appendix Tables 14 (axial), 15 (shear), 16 (biaxial); properties Table 8 | strain-controlled failures | load-controlled rows; rows the author marks invalid (e.g. TR1, Nf = 1) |
| 30CrNiMo8HH Q&T | Noban, Jahed, Ibrahim, Ince, IJF 37 (2012) 123, Table 2; properties Ibrahim MASc (Waterloo 2013) Table 3.3 | tension, torsion, sinusoidal IP / 30 / 45 / 60 / 90 deg, square (box) path; strain control | two-square and butterfly paths (geometry not reproducible exactly) |
Second 42CrMo4 heat (Anes/Reis) and the marginal alloys (Hastelloy X 649 C, AW2099-T83) are NOT in the primary analysis.

## Additions made during transcription (all BEFORE any prediction)
- 18Ni300: E 190 GPa from the EOS MS1 data sheet; the data-sheet Rp0.2 (2010 MPa) exceeds the UTS measured on
  these tubes (1999.9 MPa), so SY = 1999.9 x 2010/2100 = 1914.2 MPa (data-sheet Rp0.2/Rm ratio); nu 0.30.
- AM30: UTS 258 MPa digitised from thesis Fig. 3.5(a) (ED curve peak, +/- 3 MPa); nu 0.35 (handbook Mg).
- AZ80: nu 0.35 (E/2G - 1 = 0.40 implausible). 30CrNiMo8HH: nu 0.30 (E/2G - 1 = 0.36 implausible);
  properties from Ibrahim Table 3.3 (SY 895.345, TS 1027.860 MPa, E 195.382 GPa; Noban text gives SY 870).
- Secondary sensitivity (pre-set): AZ80 shear TR5/TR6 (gamma_a 2 %, Nf 8 and 6; 40x below the 1.4 % tests,
  not flagged by the author) are kept in the primary analysis and dropped in a sensitivity run.

## Data rules
- Transcription: data files read by script; PDF tables transcribed twice independently (A: me; B: a separate
  agent that does not see A) from rendered pages, then compared cell by cell; disagreements resolved on the
  rendered page and logged.
- Life: cycles to failure as defined by the source (reversals halved). Run-outs excluded (the 40 contain failures only).
- Paths: one cycle, 241 points, t = 2*pi*k/240 (k = 0..240), axial = A1 sin t, shear = A2 sin(t + phi)
  (the dataset convention, checked on its files); square path = box path with the dataset's square-path
  shape. Shear channel = engineering shear strain (strain control) or tau (stress control). Applied means zero.
- Properties: E, TS, SY from the source; nu from the source, else a handbook value stated per alloy
  (steels 0.29-0.30, Mg alloys 0.35). Missing TS/SY: same alloy's companion paper or datasheet, stated.
  Temperature: room temperature (is_hot = 0) for all five.
- Features and normalised sequences: the dataset's own `path_features` code (float64), unchanged.

## Models (the headline setting)
XGBoost, random forest, Ridge(physics) with the global v4 hyperparameters; hybrid-ens3 and CNN-BiGRU-ens3
(members 0-2, seeds 0/101/202, hp v4, GPU). All trained on the 1152 audited tests of the 40 materials;
the external tests are never in a training, validation or scaling set.

## Reported
Per alloy and pooled: RMSE, bias (mean of predicted - measured log life), % within factor 3, 90 % interval
coverage (the paper's interval method calibrated on the 1152 LOMO residuals, standard and distance-normalised),
nearest-neighbour distance in property space (E6 definition). Model ranking on the external set vs LOMO.
Classical zero-fatigue-data baseline (E3c) where its constants cover the alloy class.

## Decision rule (per model)
Statistic: mean of the 5 external per-alloy RMSEs. Reference: distribution of the mean of 5 per-material
LOMO RMSEs drawn without replacement from the model's 40 (100,000 draws, RandomState(0)).
- inside the 2.5-97.5 % range -> "external error is consistent with the LOMO estimate";
- above 97.5 % -> "LOMO is optimistic for genuinely new alloys";
- below 2.5 % -> "the external alloys were easier than a typical LOMO alloy".
Each alloy's percentile in the model's 40 LOMO RMSEs is reported. Expectation stated in advance: 18Ni300
(UTS ~2000 MPa, above every alloy of the 40, as-built surface) is the farthest in property space and, by E6,
the most likely to fall in the upper tail.
