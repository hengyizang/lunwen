# Bi³ social-robot navigation: December data release and downstream AI audit

## Inclusion decision

**Recommend inclusion as a new robotics dataset entry.** The ICRA dataset paper first appeared on arXiv on 2026-05-07, while the citable Zenodo v1 data record was only published on 2026-12-01. A later 2026 model paper, TRACER, reports a concrete learning experiment on the complete Bi³ recordings. These three dates and contributions must remain separate.

## Primary public sources

- Zenodo v1 data record: <https://zenodo.org/records/24715011>, DOI `10.5281/zenodo.24715011`.
- Author project page: <https://fluentrobotics.com/bi3dataset/>.
- Dataset paper: <https://arxiv.org/abs/2605.06863v1>.
- TRACER paper: <https://arxiv.org/abs/2609.18776v1>.
- HRI study page: <https://doi.org/10.1145/3757279.3788664>.

Zenodo displays **Published 2026-12-01, v1**, while its technical Created/Modified fields show 2026-12-02. The publication date and repository-processing timestamp are therefore recorded separately rather than treating the latter as a paper revision.

## Data scale, units and licence

- 74 released participants at two sites, with two people and one autonomous robot sharing a 3.5 × 3.5 m workspace per trial.
- Two physical platforms: Hello Robot Stretch at the University of Michigan and Willow Garage PR2 at LAAS-CNRS.
- Five MPC navigation variants driven by different human-motion-prediction assumptions.
- 10.5 hours of ground-truth human/robot motion, RGB video and participant impressions.
- TRACER describes the complete Bi³ learning corpus as 185 recordings: 135 train, 25 validation and 25 test.
- Zenodo exposes one 41.7-GB `Bi3.zip` (`md5:a1eb255293f26f390fe336ec20f42030`) and a 368.8-kB `Bi3_README.pdf` (`md5:d02b51b059216de0a9452646fcb1659c`).
- Zenodo licence: **CC BY-SA 4.0**.

The 41.7-GB archive contains human-subject video, so this batch does not mirror or redistribute it. The official DOI remains the authoritative raw-data entry. No checksum beyond the platform MD5 is invented.

## Verifiable AI experiments

The Bi³ collection itself is generated through five autonomous navigation/controller variants embedded in a common MPC setup. The project and paper compare their robot-motion and human-response distributions; this is a physical human–robot experiment rather than a proposed future use only.

TRACER supplies a directly checkable learned-model benchmark on the complete released recordings:

- 135/25/25 train/validation/test recordings;
- nine observed steps and a 12-step prediction horizon;
- HistoryOnly versus an action-conditioned response model, averaged over three seeds;
- on Bi³, NLL/ADE/FDE improve from `0.1700/0.4457/0.6686` to `0.1566/0.4369/0.6598`.

TRACER also reports controlled nonlinear-response experiments and closed-loop navigation benchmarks, but only the recorded-interaction result above is attributed to Bi³.

## Split and leakage risks

1. The reported 135/25/25 partition is at recording level. Neither the public paper text nor the Zenodo landing metadata supplies a frozen split manifest proving that participant pairs are disjoint.
2. Repeated within-subject trials expose each participant pair to multiple controllers. A recording-random split can therefore place the same people, site, platform and workspace on both sides; the reported metrics must not be called unseen-participant or unseen-site generalisation without the manifest.
3. Robot platform and site are coupled: Stretch is used at Michigan and PR2 at LAAS. Cultural/site and embodiment effects cannot be cleanly separated from these data alone.
4. The dataset paper reports 74 released participants, whereas the related HRI paper describes a user study with N=80. The released-data scope should be reported as 74 unless an author-provided inclusion crosswalk explains the six-person difference.
5. The current archive is a single large ZIP with human-subject video. CC BY-SA permits redistribution, but responsible reuse still requires observing the original consent/de-identification limits described by the authors.

## Coverage retained here

This directory stores the official file inventory/checksums as reported by Zenodo, dated evidence notes and a machine-readable scope/risk summary. It does not substitute a locally fabricated partial archive for the official 41.7-GB release.
