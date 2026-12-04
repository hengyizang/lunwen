# RedPhys / REALM release audit

This package audits the public Zenodo record `10.5281/zenodo.23653093` without
redistributing source images, adversarial images, question text, options, or model responses.

Files:

- `zenodo_api_record_23653093.json`: exact official Zenodo API metadata response.
- `official_file_manifest.tsv`: official filenames, byte sizes, checksums, and download URLs.
- `evaluation_row_counts.tsv`: line counts for each clean/adversarial method-model result file.
- `missing_source_keys.tsv`: source keys absent relative to the complete 832-key PhysPatch set.
- `audit_summary.json`: archive hashes and recomputed totals.
- `build_audit.py`: reproducible builder; run with the official API JSON and `evaluation.zip`.

The audit distinguishes the paper's design count (9,984 adversarial cases and 129,792
attack-model evaluations) from the released archive's actual count (9,980 and 129,740).
The archive also contains 10,816 clean evaluations, giving 140,556 total calls.

License caution: the Zenodo record is tagged Apache-2.0, but its README says source and derived
images retain upstream licenses, including CC BY-NC-SA 4.0 for 62 AgiBot frames. No image is
included here.
