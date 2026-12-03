# InspecSafe-V1 representative sample manifest

- Source dataset: **InspecSafe-V1**, version **1.0.1**
- Creators: Zeyi Liu, Shuang Liu, Jihai Min, Zhaoheng Zhang, Jun Cen, Pengyu Han, Songqiao Hu, Zihan Meng, Xiao He, and Donghua Zhou
- Fixed dataset record: https://doi.org/10.5281/zenodo.19885643
- Source archive: `test.tar`, 6,199,326,720 bytes; Zenodo-advertised MD5 `51890d4e6c5bac6d7e22d6f655265c83`
- Source member prefix: `DATA_PATH/test/Annotations/Anomaly_data/coal_conveyor-Level02-SuspendedRail-002312/coal_conveyor-Level02-SuspendedRail-002312-001`
- Extraction: the first 16,777,216 bytes of the uncompressed archive were fetched with an HTTP byte-range request on 2026-12-04 (Asia/Shanghai), then the three complete member files were extracted. The full 6.2 GB archive was not downloaded, so its advertised MD5 was not independently recomputed.
- License: **CC BY 4.0** (dataset record and fixed Hugging Face revision both identify this license). Attribution above must be retained.

## Original files

| File | Bytes | SHA-256 |
|---|---:|---|
| `original/coal_conveyor-Level02-SuspendedRail-002312-001.jpg` | 242,835 | `d85b6086f93c6ec5b353b656c8562adced56d49bfd31a035903c6b49d1684dc2` |
| `original/coal_conveyor-Level02-SuspendedRail-002312-001.json` | 331,271 | `bcfe67bd3b52536c9abc501f53111e92a8b853af0830d6162a8b67edaebe47c4` |
| `original/coal_conveyor-Level02-SuspendedRail-002312-001.txt` | 119 | `87d0ee3a60691ac793593268c64a20daff2beb942a85d66fbe92daa8becd2777` |

The JSON is LabelMe-style and contains nine polygons: Mobile Phone (1), Person (1), Radiator (1), Protective Net (1), Liquid (1), Window (2), and Stairs (2). The RGB image is 1,920×1,080 pixels. The text describes mobile-phone use and missing gloves and assigns Grade 2.

## Cleaned derivative

The cleaned JSON removes only `imageData`, the redundant Base64-embedded copy of the JPG. Polygon coordinates, labels, image dimensions, and `imagePath` are preserved. The description is copied byte-for-byte.

| File | Bytes | SHA-256 |
|---|---:|---|
| `cleaned/coal_conveyor-Level02-SuspendedRail-002312-001.annotation.no-embedded-image.json` | 7,111 | `0e401cafe7681bd1013ab9e6423ceb81dcb7c2dcac50ad50c2ce6d2290585ac8` |
| `cleaned/coal_conveyor-Level02-SuspendedRail-002312-001.txt` | 119 | `87d0ee3a60691ac793593268c64a20daff2beb942a85d66fbe92daa8becd2777` |

The cleaned JSON is a modified dataset artifact and is redistributed under CC BY 4.0 with the modification disclosed here.
