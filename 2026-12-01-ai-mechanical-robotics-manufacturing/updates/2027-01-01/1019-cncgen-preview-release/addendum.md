# CNCGEN preview release addendum — 2027-01-01 10:19 Asia/Shanghai

## Material update since the 09:19 audit

The author-maintained Hugging Face dataset page is now directly visible and exposes a concrete, small public preview release. This narrows the earlier statement that no public data entry point had been verified.

- Dataset: [jimmy-zhou/CNCGEN](https://huggingface.co/datasets/jimmy-zhou/CNCGEN)
- Current release: `preview-0.1`, packaged 2026-09-30.
- Data archive: `CNCGEN_synthetic_preview_v0.1.zip`, listed size 3.62 MB.
- Scope: 20 synthetic examples; 20 parts, 55 manufacturing objects, 55 operations, 55 toolpath records.
- Important: this is explicitly a schema/runnable preview, not the paper's full ~50k synthetic-flow benchmark and not the 800 held-out real CNC records. It is a fixed, non-random selection and is not assigned to the paper's train/validation/test split.
- Files include B-rep and STEP geometry, design/manufacturing/toolpath JSON, final voxel HDF5, point clouds, manifest, validation report, and per-file checksums. The preview reports 20/20 reference checks passed.
- Data licence: CC BY 4.0 for the synthetic preview and manifest; utilities have a separate MIT licence. Third-party notices must be retained. No rights to third-party trademarks, patents or software are granted.
- Units/coordinates: millimetres; WCS_TOP_ZPLUS. The status trace is not a dense per-step stock sequence; the preview has a final voxel grid only. Toolpaths are reference records, not model predictions.
- Reproducibility: Python 3.9+; author supplies `inspect_flow.py` and `export_toolpath.py`; no GPU or CAD software needed for preview inspection/export. These tools do not run the trained model or material-removal simulation.

## Consequence for the project index

Do **not** promote this preview to a full benchmark D/P entry yet. It makes a legally redistributable, small sample available, but does not supply the full paper-aligned benchmark, real CNC test records, or split manifest. The paper's AI results remain separate from this preview and must not be presented as results reproduced on these 20 samples.

The preview archive could be mirrored under CC BY 4.0 with attribution and notices, but no binary was downloaded or copied in this run. Therefore no local SHA-256 is claimed. A web-runtime access attempt to the archive URL failed, so actual extraction/cleaning/checksum work remains pending.

## Primary sources

1. [Author dataset card and preview README](https://huggingface.co/datasets/jimmy-zhou/CNCGEN)
2. [Author data licence](https://huggingface.co/datasets/jimmy-zhou/CNCGEN/blob/main/LICENSE-DATA.txt)
3. [Author file inventory](https://huggingface.co/datasets/jimmy-zhou/CNCGEN/tree/main)
4. [Paper, arXiv:2609.39738](https://arxiv.org/abs/2609.39738)
5. [Paper text and ablation details](https://www.alphaxiv.org/abs/2609.39738)

## Audit correction

The 09:19 audit's statement that the CNCGEN public raw-data access point was not verified is now superseded for the **20-example synthetic preview only**. It remains accurate for the full ~50k synthetic corpus and 800 real CNC records. No P/D identifier is assigned in this addendum.
