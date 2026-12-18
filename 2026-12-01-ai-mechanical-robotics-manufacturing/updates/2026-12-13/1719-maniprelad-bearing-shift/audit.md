# 2026-12-13 17:19 — ManipRelaD and bearing condition-shift candidates

## Candidate A — ManipRelaD (robotics)

**Primary record:** Yucen Peng, Xibo Ke, Guanpeng Long, Weibang Bai, “A Contact-Force-Informed Benchmark for Manipulation Relationship Detection in Cluttered Tabletop Scenes,” arXiv:2612.10335. v1 submitted 2026-12-07 04:50:50 UTC; v2 revised 2026-12-08 09:08:31 UTC. No journal DOI found; arXiv-issued identifier is 10.48550/arXiv.2612.10335.

**Actual AI experiment:** DFormerV2-S + Deformable DETR for RGB-D object detection; back-project depth, crop object point clouds, PointNet++ encoding, then a geometry-aware 3-layer Transformer (8 heads, hidden size 256) for directed manipulation-relationship graph (MRG) edge detection. Comparators VMRN, D3G and EGTR. Test metrics: object detection mAP@0.5 90.00%, object-pair precision 21.87%, recall 33.20%, micro-F1 26.37%, exact full-scene graph accuracy 12.52%. At 21–30 objects, mean F1 falls to 23.22%; at 30 objects, exact SceneAcc is 0. The high detection mAP must not be mistaken for high relation quality.

**Dataset claims:** 3,036 simulated tabletop scenes, 142 assets across 140 semantic categories, 1–30 objects/scene, 10 views/scene = 30,360 RGB-D pairs; instance masks, 6D poses and force-derived directed MRG. Generated in NVIDIA Isaac Sim 5.1.0 with contact reporting via PhysX. Dataset is simulation-only; no real-world evaluation.

**Split/leakage:** scene-level approx. 80/10/10 train/validation/test; all 10 views of each scene remain in one split. Test comparison uses 3,300 images (110 per object-count group, 1–30). This controls direct cross-view leakage. Remaining concerns: split seed and exact scene manifest not identified in the paper record reviewed; object assets/categories may recur across scene splits, so it is not an unseen-object or unseen-category test. Contact-force labels are generated after settling and reflect simulator force thresholds, not verified real-world removal outcomes. Relationship graph is sparse (positive-edge ratio 2.98%), making F1/precision-recall more informative than detection mAP alone.

**Access/licence gate:** The arXiv manuscript describes the dataset but the reviewed arXiv record and paper text do not provide a resolvable official download URI, immutable dataset version, dataset licence, archive size, or code release identifier. Assets are attributed to OmniObject3D and backgrounds to ambientCG; their upstream terms do not automatically establish a licence for this composite dataset. Therefore this is a strong research candidate but **not admitted as a formal P/D main-list entry** and no data were downloaded, extracted or redistributed.

## Candidate B — multimodal bearing diagnosis under operating-condition shifts (mechatronics)

**Primary record:** Wei Xiao, “Multimodal Bearing Diagnosis under Operating Condition Shifts and an Offline Evidence Review Interface,” Frontiers in Mechanical Engineering, DOI 10.3389/fmech.2026.2033477. Accepted 2026-12-09; publisher page says final formatted version is forthcoming. This is the accepted online article, not yet the final formatted version.

**Actual AI experiments:** synchronized vibration and motor-current descriptors from 15 Paderborn rolling bearings under four controlled settings; 1,200 recordings and 10,800 aligned 0.4-s windows. Bearing-disjoint transfer and held-out-condition transfer reported separately. Mean bearing-disjoint macro-F1: RBF-SVM vibration-only 0.539; direct vibration-current fusion 0.498; exploratory condition-aware contrastive-prototype 0.431. Fusion improves 3/5 bearing folds but larger losses on two folds reverse the mean. Under reduced speed and reduced torque, fusion collapses to a single predicted class. Late-fusion review: 50.5% error at full coverage; deferring 80% leaves 52.3% error among retained cases.

**Interpretation:** this is useful negative-transfer evidence: an added current modality is not automatically beneficial under domain shift. The abstract explicitly limits the contribution to an offline evidence-review interface; it does not demonstrate causal explanation, improved operator performance or real-time digital-twin operation.

**Data/split gate:** Paderborn University Bearing DataCenter is already represented in the core inventory as D242 (do not create a duplicate dataset record). The article abstract states 15 bearings, four settings, 1,200 recordings, 10,800 windows and bearing-disjoint folds; the reviewed publisher page does not yet expose full methods, data-availability details, code, or exact fold manifest. D242 upstream data are CC BY-NC 4.0, not covered by the article's separate CC BY licence. The new article is therefore retained as a candidate paper-only update pending final full text and reproducibility materials; no new P/D number assigned in this audit.

## Scope and execution

- No formal P/D IDs assigned; no core index changed.
- No raw data downloaded, extracted, cleaned, mirrored or checksummed in this batch.
- No claims of independent model reruns or multi-agent execution.
- GitHub is used only to deliver this audit; research facts above are based on arXiv and publisher/official dataset pages.
