# STS2R: A Synthetic-to-Real Shoe Upper Point Cloud Dataset

STS2R version 2 contains 1,000 synthetic point clouds, 67 annotated real-world
scans, 60 canonical virtual source templates, and 1,126 licensed generation
assets. All point clouds are directly usable ASCII `.txt` files with eight
columns: `X Y Z R G B Label1 Label2`.

## Zenodo files and Fig. 7 layout

Each archive extracts to the directory of the same base name:

- `canonical_virtual_source_templates.zip` ->
  `canonical_virtual_source_templates/design_01/` through `design_10/`
- `synthetic_data.zip` -> `synthetic_data/` (1,000 point clouds)
- `real_test_data.zip` -> `real_test_data/prototype_A/`, `prototype_B/`, and
  `prototype_C/` (26, 24, and 17 scans)
- `generation_assets.zip` -> `generation_assets/shoe_upper_materials/`,
  `decorative_patterns/`, and `sole_region_materials/`; this archive also
  contains `generation_assets/STS2R_asset_provenance.csv`
- `LICENSES.zip` -> `LICENSES/`, containing the STS2R dataset license notice
  and preserved third-party license/notice files

The record also includes:

- `STS2R_metadata.csv`: metadata for all 1,067 released point clouds
- `release_manifest.json`: release counts, file sizes, and SHA-256 checksums
- `checksums.sha256`: checksums for all uploaded content files and the manifest

Local color-contrast (LCC) caches, checkpoints, and experiment logs are derived
resources and are intentionally not included.

## Licensing

Unless otherwise noted, the STS2R point clouds, annotations, metadata,
canonical virtual source templates, and original documentation are released
under CC BY 4.0. Third-party images in `generation_assets.zip` retain their
original licenses. The file-level provenance table records provider, source
URL, license, license URL, attribution information, and SHA-256 for all 1,126
assets.

## Code

https://github.com/MoXiang97/STS2R-code

## DOI

Concept DOI: https://doi.org/10.5281/zenodo.19528227

Please cite the version-specific DOI shown on the Zenodo record.
