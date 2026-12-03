# Independent audit: D116–D120 / P103–P107

Audit time: 2026-12-03 (Shanghai date). Public publisher, DOI, Zenodo,
Kaggle and article-full-text sources were checked before the local index was
consulted.

## Material correction: D119 now has a v3 release

The Zenodo concept record `22874374` now has three fixed versions:

| UI version | Fixed record | Publication date | ZIP bytes | ZIP MD5 |
|---|---:|---|---:|---|
| v1 | 22874375 | 2026-09-22 | 1,832,626,159 | `fae13173021d835fb8e938df0996df41` |
| v2 | 22897088 | 2026-09-22 | 1,832,626,155 | `91476c3af6a4a9eff7b72f12ad32c391` |
| v3 | 24756507 | 2026-12-02 | 2,122,215,278 | `bbe83eb83ac0eb972d13816d8b35829a` |

API version fields are null, but the live Zenodo UI labels these v1/v2/v3.
The v3 title removes “Methods”: **From Registration to Manipulation:
Evaluating Point Cloud Registration for Robotic Pick-and-Place**. The v3
archive adds a 48-trial ChArUco ground-truth/control condition; offline
registration remains five methods × 758,940 attempts.

Sources:

- <https://zenodo.org/api/records/22874375/versions>
- <https://zenodo.org/api/records/24756507>
- <https://doi.org/10.5281/zenodo.24756507>

### Independent official-ZIP result audit

The v3 ZIP central directory contains 6,930 members and 144
`trial_results.json` files: PPF 48, GMCNet 48 and ground-truth control 48.
All 48 GT files were fetched directly from the official 2.12 GB ZIP using HTTP
Range, decompressed and checked against their ZIP CRC.

- GT `pose_success`: 48/48.
- GT `grasp_success`: 48/48.
- GT `placement_success`: **38/48**, not 48/48.
- 4D placement: 18/24; 6D placement: 20/24.
- Ten placement failures: seven `place_motion_failed_object_attached`, three
  `placement_retreat_failed`.

Thus the v3 landing-table `Completed = 48` is again not the same outcome as
`placement_success`. The existing v1 audit remains valid for PPF/GMCNet
(18/48 and 8/48 placement successes), but D119's current-version fields,
archive coverage and experiment total must be updated.

Recommended D119 changes:

- source / fixed DOI: current v3 `24756507`; retain v1 and concept history in
  notes;
- first release `2026-09-22`, current substantial release `2026-12-02`;
- version `Zenodo UI v3; API metadata.version blank`;
- 3,794,700 offline rows plus **144** physical trials;
- archive `2,122,215,278 bytes`, 6,930 members, MD5 above;
- add GT control to coverage, but do not call it a sixth registration method;
- state `Completed/grasp_success = 48/48` versus true GT placement `38/48`;
- preserve that the related ASME paper DOI is still “not published yet”.

## Other audited entries

- D116/P103: Zenodo has one fixed record, API version blank, publication
  2026-10-09, metadata modified 2026-10-20, CC BY 4.0, 82,946,920-byte ZIP;
  MDPI publication date is 2026-10-21. Existing core fields are supported.
- D117/P104: one Zenodo record, API version blank; package filename is
  v1.2.0, publication 2026-10-24, CC BY 4.0, 5,794,598 bytes; MDPI date
  2026-11-04. Existing distinction between package and API version is correct.
- D118/P106: Zenodo version `v1.0.0`, publication 2026-08-03, CC BY 4.0,
  121,477,675 bytes; MDPI date 2026-09-07. The 50-recording/five-motor and
  identity-confounding statements are supported.
- D120/P107: official Kaggle API reports current version 2, updated
  2026-03-13T20:01:40.34Z, CC BY 4.0, totalBytes 40,412,136,430 and only a
  machine-name typo correction. It does not expose an exact v1 timestamp.
  Scientific Data date 2026-04-24 and Algorithms date 2026-10-24 are correct.
- P105: MDPI Version Notes show VOR/supplement upload 2026-12-01 15:14 CET
  and original HTML 15:20 CET; it is not a future-issue date.

No additional material correction was found for D116–D118, D120 or
P103–P107 beyond the D119 v3 update.
