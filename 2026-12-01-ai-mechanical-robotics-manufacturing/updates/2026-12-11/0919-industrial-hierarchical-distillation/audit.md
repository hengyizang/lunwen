## 2026-12-11 09:19 — Industrial anomaly detection via hierarchical distillation

Decision: add P253 and associate two older public benchmarks D469 MVTec AD and D470 BTAD. The paper was first published online 2026-12-08; dataset dates are separate. No files downloaded, extracted, mirrored, or hashed.

Paper: Odbal, Huakun Zhang, Rubing Huang, “Industrial anomaly detection via hierarchical distillation,” Scientific Reports (2026), DOI 10.1038/s41598-026-81558-y. Publisher dates: received 2026-05-31, accepted 2026-11-16, published online 2026-12-08. This is an early Article in Press version to be replaced by Version of Record. Article license CC BY-NC-ND 4.0 does not license source dataset images.

Actual AI experiment: asymmetric teacher–student distillation with a convolutional teacher and efficient transformer student, hierarchical multi-scale feature decoder, and pixel-wise hard-negative mining distillation loss. Publisher reports MVTec AD image AUROC 97.8% and pixel AUROC 97.8%; additional BTAD evaluation is reported but the publisher abstract gives no numeric BTAD score. These are author-reported, not independently reproduced here.

D469 MVTec AD: official page https://www.mvtec.com/research-teaching/datasets/mvtec-ad ; introduced 2019, no numbered official release or DOI identified. 5,354 high-resolution RGB images, 15 categories, pixel-precise anomaly masks; normal-only training and mixed normal/anomaly test. License CC BY-NC-SA 4.0. MVTec provides official evaluation code.

D470 BTAD: official AViReS download https://avires.dimi.uniud.it/papers/btad/btad.zip ; author-associated page https://github.com/pankajmishra000/VT-ADL ; initial paper/data 2021-04-20 (arXiv:2104.10036), no DOI or numbered release identified. 2,830 RGB images across three product categories with pixel masks for anomalous test images. Author page lists normal training images 400/1,000/399 for products 1/2/3; these are not total image counts. Author-associated repository states CC-BY-SA; direct ZIP landing page did not expose a machine-readable license in this audit, so verify accompanying license/README before redistribution. Images were cropped and log-transformed to respect owner privacy.

Split/leakage: both use fixed product/category-specific protocols. Results indicate within-benchmark product-category anomaly detection, not unseen factory, machine, production line or batch generalization. Pixels, patches and masks are not independent experimental units. The paper summary does not establish physical batch-level holdout.

Reproducibility limits: no independently verified official training code, checkpoint, exact seed list or per-image predictions confirmed. MVTec official evaluation scripts are available. No data packages downloaded; no local inventory or SHA-256 claimed.

See sources.md for primary evidence.