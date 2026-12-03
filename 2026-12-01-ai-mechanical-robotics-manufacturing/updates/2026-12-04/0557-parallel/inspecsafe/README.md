# InspecSafe-V1 fixed release and representative sample

- Dataset: InspecSafe-V1 v1.0.1.
- Fixed Zenodo record: <https://doi.org/10.5281/zenodo.19885643>, published 2026-04-30, CC BY 4.0.
- Fixed Hugging Face mirror: revision `f3cb7d3e7827c1afc1c5bfd0524257984bba46ab`, last modified 2026-04-30T15:43:25Z.
- Zenodo files: `train.tar.gz` 17,886,855,594 bytes, MD5 `a2b84da421c32a67b025240ad4365048`; `test.tar` 6,199,326,720 bytes, MD5 `51890d4e6c5bac6d7e22d6f655265c83`.
- Paper: <https://doi.org/10.1038/s41597-026-07796-x>; arXiv v1 first appeared 2026-01-29 and the Version of Record appeared 2026-08-17.

`zenodo_19885643.json` and `hf_api_fixed.json` preserve the two official release inventories. Their archive byte totals differ because the fixed HF mirror recompresses `test.tar`; they are not presented as byte-identical mirrors.

`representative/` contains one complete abnormal JPG/LabelMe JSON/TXT sample extracted by HTTP Range from the official Zenodo `test.tar`. The cleaned JSON removes only the redundant Base64 `imageData`; attribution, modification disclosure, member path, sizes and SHA-256 values are in `representative/MANIFEST.md`.
