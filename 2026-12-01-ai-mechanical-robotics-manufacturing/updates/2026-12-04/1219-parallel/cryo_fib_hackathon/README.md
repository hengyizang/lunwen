# Cryo-FIB hackathon development-set audit

Official record: <https://doi.org/10.5281/zenodo.24786597> (2026-12-03, no explicit version value, CC BY 4.0).

The release contains 169 unique 1536×1024 SEM images, three anonymized model masks and one proofread mask per image. Its 1,072,167,412-byte ZIP physically stores 676 image files plus 676 masks: for every image ID, the A/B/C/D image CRCs are identical. The learning/evaluation unit is therefore 169 source images, not 676 copied images or 1,352 archive files.

The public record is an answer-bearing development set. The separate 169-image final test set described by the challenge page is not included, and no train/validation/test manifest or final leaderboard is public. The images originate from already-public record `10.5281/zenodo.21804785`; a rule forbidding source-dataset matching is not a technical contamination barrier.

This directory legally redistributes three small official CC BY 4.0 CSVs and one HTTP-Range-extracted image with its four masks. For `img_0001`, B is the proofread label. Using foreground classes 1/2/4 (class 3 absent), the model_2/model_3/model_1 macro IoU values are 0.900813/0.939372/0.938815. These are representative single-image checks, not full-dataset scores.

All original/representative SHA-256 values are covered by the batch checksum manifest.
