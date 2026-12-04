# LiDAR geometric fingerprinting — provenance and artifact audit

- Paper: Harsha Keladi Ganapathi and Shayok Mukhopadhyay, *LiDAR-Based Deep Learning-Enabled Geometric Fingerprinting for Indoor Robot Localization*, **Applied Sciences**, first published 2026-08-03, DOI <https://doi.org/10.3390/app16157718>.
- Data: Mendeley Data v1, published 2026-08-18, DOI <https://doi.org/10.17632/8vn4xh7y23.1>, CC BY 4.0. The paper date and later data-release date are kept separate.
- Official nested-folder API exposes 339 files / 3,666,770,159 logical bytes. Content hashing leaves 285 unique SHA-256 objects / 2,543,118,647 bytes: 18 duplicate groups and 54 extra duplicate copies account for 1,123,651,512 bytes.
- Paper-scale data: three real indoor maps with 47,359 / 41,477 / 29,481 raw scans. Three augmentations per observation produce 189,436 / 165,908 / 117,924 samples.
- AI evidence: separate ConvMLP regressors per map report RMSE 0.131 / 0.253 / 0.717 m; recursive EKF fusion reports 0.050 / 0.082 / 0.060 m at about 280 Hz.

## Split and scope

The paper uses an ordered 80/20 train–test split, then randomly takes 15% of the training portion for validation. This is a temporally/spatially adjacent within-map evaluation, not cross-map or cross-building generalization. Each map has its own model. Augmentation is described before the split in the method narrative, while the exact code is not in the Mendeley package, so sibling placement across splits cannot be independently resolved from the release.

## Material release mismatch

The released `y.npy` arrays have 189,436 / **52,924** / 117,924 rows. The Map2 preprocessor log explicitly says 13,231 originals and 52,924 final samples, whereas the paper reports 41,477 originals and 165,908 augmented samples. The three prediction CSVs likewise contain the 20% sizes of the released arrays (37,888 / 10,585 / 23,585). Therefore the public Map2 model/prediction artifact is not the paper-scale Map2 experiment and must not be presented as a full reproduction of Table 2/4.

The package includes raw CSV/ROS bags, processed arrays, weights and inference logs, but the README-advertised training-code directory is absent from the 339-file tree. This delivery retains the full official inventory plus selected raw scan, labels, preprocessing logs and predictions; checkpoints and all remaining data stay at the fixed official DOI.
