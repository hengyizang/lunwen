# Derived files

- `zip_inventory.csv` is parsed from the official ZIP64 central directory. It records path, stored/uncompressed byte counts, method, local-header offset and CRC32 for all 1,391 entries.
- `split_manifest.csv` transcribes the experiment-level standard split from the official Zenodo README and derives trial counts as five controller conditions per experiment.
- `controller_experiments.csv` maps paper controller names to archive condition names (`NP` is stored as `blind`).
- `um16_cv_every_50th_record.jsonl` is a deterministic 182-row representative view of the complete extracted trajectory retained losslessly as connector-safe `raw/representative/um16_cv.json.gz.part-*` chunks: source indices 0, 50, 100, … are retained with time, robot state, two agent states, robot goal and turning flag. It remains under the source dataset's CC BY-SA 4.0 licence; attribution is Andrew Stratton et al., Bi3, DOI `10.5281/zenodo.24715011`.
