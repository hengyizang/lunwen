# P266 / D477 sources

1. arXiv abstract and full text, first submission 2026-06-24: https://arxiv.org/abs/2606.26093
2. Author project page, architecture, policy experiment and links: https://forceband-emg.github.io/
3. Author Hugging Face dataset card, current public data inventory, format, preprocessing, license and notes: https://huggingface.co/datasets/boootaooo/forceband-emg2force
4. Official model code and validation protocol: https://github.com/Bottle101/ForceBand

## Cross-check notes
- Paper date and dataset collection dates are distinct. Data card lists recordings from 2025-10 through 2026-04; no immutable dataset revision or exact first-publication timestamp was confirmed in the public card.
- The paper's approximately 10h collection statement differs from the current HF public cleaned package (8.61h total / 8.39h valid). Use the latter for downloadable coverage.
- The project webpage still says public release planned, while the linked HF dataset is currently accessible and contains a full dataset card and files.
- HF Dataset Viewer displays 76 manifest rows. The card defines a segment as one continuous recording; the card separately reports 53 recordings. Do not interpret Viewer rows as sample count or episodes.
- Apache-2.0 is the dataset-card license. Participant faces in some videos are explicitly noted by the data card; public license should not be interpreted as a blanket privacy/ethics clearance.
