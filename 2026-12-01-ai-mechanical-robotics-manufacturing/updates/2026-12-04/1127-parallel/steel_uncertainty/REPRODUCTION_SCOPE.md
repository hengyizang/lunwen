# Reproduction scope of this retained subset

The original `analysis/01_verify_records.py` was executed against all 109 per-image records in the complete official v1.1.0 archive. Its full console output is retained in `reproduction_verify_records.log`; the maximum absolute AP difference was `1.110223e-16`.

This delivery intentionally retains four complete `gt/pred` pairs rather than the entire 257 MB per-image directory. Consequently, the upstream script is reference code and will only run after the complete official `data/perimage` and `data/results` folders are restored from the fixed Zenodo archive. The selected records, split tables, derived values and verification log are sufficient to audit the reported scope, but they are not misrepresented as the full 109-run input set.
