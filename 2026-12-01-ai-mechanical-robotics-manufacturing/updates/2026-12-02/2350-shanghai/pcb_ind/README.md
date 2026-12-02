# PCB-IND v4 audit and representative subset

## Scope

This directory audits the official Zenodo v4 archive (`PCB-IND_v4.zip`) without using a GitHub mirror as a fact source. The full archive was downloaded from Zenodo, matched to the platform MD5, extracted, and checked across YOLO, VOC and COCO representations.

## Verified package facts

| Item | Verified value |
|---|---:|
| Archive bytes | 101,336,845 |
| Archive MD5 | `1325f8dffeb73bef4db34fbd22b31ec5` |
| Archive SHA-256 | `29cf919c64cab7e60e90e16bf3f42cce674688f99295d66a8e10d0066836e3c9` |
| Images | 4,789 |
| YOLO raw lines / valid boxes | 5,932 / 5,931 |
| COCO annotations | 5,931 |
| Parsed VOC objects | 5,931 |
| Corrupt VOC XML | 1 |
| Production BatchIDs | 685 |

## Data split and leakage boundary

The paper computes a 64-bit perceptual hash within the same production batch, removes pairs at Hamming distance <=3, and gives retention priority train > val > test when a detected near-duplicate crosses subsets. Our independent byte-hash audit found no exact cross-split image duplicate, supporting that narrow claim.

However, the filename itself exposes `BatchID_Side_Sequence`. Grouping on BatchID shows extensive overlap: 54 batches span train/val, 63 span train/test and 8 span val/test. A total of 125 batches and 1,233 images occur in multi-split batches. Use the official split to compare with the paper; create a BatchID-grouped split to measure unseen-batch generalization.

## Annotation corrections

1. `YOLO/labels/val/5799_t_038.txt` has the zero-height line `1 0.871162 0.000000 0.257676 0.000000`. The corresponding VOC XML has `ymin=0, ymax=0`; COCO omits it.
2. `VOC/Annotations/6194_b_017.xml` is 249 NUL bytes (SHA-256 `9fb3871386d4d5abf3149a8fce19470ba4385fdc156f5da4642ba86489f1414e`). The corresponding YOLO and COCO annotations remain valid.

Therefore, the three released image copies are byte-identical, but their annotation semantics are not strictly identical in two locations.

## Representative subset

The 16-image subset selects the lexicographically first unique image in train and test containing each of the eight classes. An image may contain extra classes, so the subset has 22 boxes rather than 16. Selection class, all boxes, BatchID and SHA-256 are in `representative_annotations.csv`. All images/labels are unchanged CC BY 4.0 source files.

## Reproduction

```bash
node analyze_pcbind.js /path/to/extracted/PCB-IND_v4 ./audit
```

Node.js 18+ is sufficient; the script uses only built-in modules. It checks valid YOLO lines, COCO counts, VOC parseability, cross-format image hashes, batch overlap, exact cross-split duplicates, adjacent sequence leakage and representative-subset selection.
