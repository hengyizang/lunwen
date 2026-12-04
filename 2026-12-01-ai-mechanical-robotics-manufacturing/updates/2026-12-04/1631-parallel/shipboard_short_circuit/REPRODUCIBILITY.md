# Reproducing the shipboard short-circuit checks

1. Download the publisher supplement from `https://mdpi-res.com/d_attachment/applsci/applsci-16-12000/article_deploy/applsci-16-12000-s001.zip`.
2. Verify the outer ZIP SHA-256 is `8ac32ab7fc0f0822b7959f04e2e0312acc6a5c0d902a1f17ed09f4e0c7c8eb04`.
3. Extract the nested reproduction archive and verify its SHA-256 is `45d13d4537d8c139f7318fcc61dc7f07ba81914233386c0b0dcb582017ba7377` before extracting it.
4. In an environment with Python, NumPy, pandas and scikit-learn, run the package's `code/recompute_revision.py` from the fully extracted archive. The included `recompute_revision.py` is that publisher-supplied script retained for inspection.
5. Compare the generated `recomputed_revision_results.json` with the copy in this directory. The batch validator checks the reported headline values and input inventory.

The full supplement contains 2,287 files and is intentionally not mirrored here. This directory retains all 2,200 fresh-record metadata rows and one raw NPZ solely as a representative original. Those retained files are not sufficient to recompute the original, noise, grid, aligned-control and fresh-cohort metrics together.
