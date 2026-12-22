# AI × Mechatronics — servo drives and embedded condition monitoring

Date: 2026-12-22 (Shanghai)

## Outcome

This batch records three source-grounded candidates/corrections. **No new P/D identifier is assigned and no core index is changed**, because none of the newly surfaced paper–data pairs meets the project's complete main-list gate (auditable AI experiment on an accessible, versioned original dataset with clear reuse terms and reproducibility).

1. Matos-Carvalho et al. (December 2026), embedded LSTM autoencoder for BLDC production anomaly detection: a real STM32H563 deployment and 96.04% mean accuracy are reported, but the factory Normal/Abnormal dataset is not openly released. Do not pair this paper's BLDC factory data with the separate brushed-DC Mendeley dataset below.
2. Zhilevski et al., *Multi-Sensor Condition-Monitoring Dataset of a Brushed DC Servo Motor*, Mendeley Data v14 (2026-12-14; DOI 10.17632/g28trvywnx.14): genuinely open raw multi-sensor data under CC BY 4.0, but its linked Data in Brief article is a dataset descriptor, not a demonstrated AI benchmark. The dataset is a brushed PM DC servo, not the BLDC production dataset in item 1.
3. Soroush et al. (2026-10-01), experimentally validated multi-machine electric-drive digital twin: a real three-machine laboratory platform supports model calibration; the fault cases used for AI classification are model-injected, and the source says original contributions are included in the article / further inquiries to the author rather than exposing a downloadable raw-data package. The 98.61% result is therefore not a public physical-fault benchmark.

## Main-list decision

- Formal new papers: 0
- Formal new datasets: 0
- Raw-data mirrors or derived subsets: 0
- Local SHA-256 claims: none
- Core index: unchanged

See [audit.md](audit.md) and [sources.md](sources.md).
