# 2026-12-15 12:19 — Symbolic AI planning for robotic fabrication

## Admission summary

This batch adds two paper records and one separately dated replication-data record:

- **P284** — Sherkat et al., *Artificial Intelligence Automated Task Planning for Fabrication* (2023). The paper is old; its newly published replication artifact is **D496**, DaRUS V1, published 2026-12-11.
- **P285** — Sherkat, *Automated Task Planning for Construction Robotic Fabrication using Symbolic AI* (37th Forum Bauinformatik 2026). This is a distinct 2026 study extending the prior classical-PDDL work to numerical PDDL 2.1 and ENHSP.
- **D496 is not the numerical PDDL 2.1 artifact for P285**. The DaRUS record explicitly says it supplements the 2023 classical-planning paper. P285's numeric planning domains are discussed in the 2026 proceedings paper; no corresponding separate public dataset archive was verified.

## P284 — classical symbolic AI for robotic cassette assembly

**Publication identity and date.** Shermin Sherkat, Lior Skoury, Andreas Wortmann and Thomas Wortmann, “Artificial Intelligence Automated Task Planning for Fabrication,” *Advances in Architectural Geometry 2023*, pp. 249–260, De Gruyter, DOI [10.1515/9783111162683-019](https://doi.org/10.1515/9783111162683-019). This is a 2023 paper, not a December 2026 paper. The new replication-data record has its own release chronology below.

**AI experiment.** The paper's artifact defines a classical symbolic planning problem in PDDL for one robot assembling a cassette from a lower plate, beam and top plate using a vacuum gripper, glue gun and nail gripper. The released optimal plan contains 73 actions. The DaRUS README states that plans were generated and checked with Fast Downward 26.6 using LAMA-first, LAMA 2011 (anytime), and A* with the LM-cut heuristic; the online planning.domains LAMA-first service also produced a correct plan. This is a reproducible symbolic-AI planning instance, not a learned neural model or a measured physical-robot success-rate benchmark.

**D496 data identity.** DaRUS DOI [10.18419/DARUS-6733](https://doi.org/10.18419/DARUS-6733), Version 1.0. Deposit date 2026-11-17; public dataset/file publication date 2026-12-11. Four files: PDDL domain (7.7 KB), PDDL problem (1.1 KB), optimal plan (1.5 KB), README (4.1 KB); package page reports 14.3 KB. All four files are publicly accessible and the dataset declares CC BY 4.0. Per-file MD5 values are listed in the DaRUS file records; they are publisher-provided values, not locally recomputed checksums.

**Reproduction.** Requires Python 3.9+ and Fast Downward; the archive README specifies `up-fast-downward==1.0.0` and the command:
```bash
python fast-downward.py AAG_Data_Domain.pddl AAG_Data_Problem.pddl --search "astar(lmcut())"
```
The problem can also be loaded into the planning.domains editor. The artifact is a single domain/problem/plan package, not an ML train/test dataset; there is no statistical train/validation/test split. Reproduction should verify plan validity and action count, and distinguish planner optimality from physical execution.

**Download and redistribution audit.** The DaRUS pages expose public files and CC BY 4.0. This run attempted to download the 7.7 KB domain file from the public Dataverse API, but the execution environment could not resolve darus.uni-stuttgart.de (DNS failure). Therefore no file was extracted, normalized, mirrored or locally hashed. No SHA-256 is claimed, and no binary is committed. The official archive remains the canonical access route.

## P285 — numerical symbolic AI planning for construction robotic fabrication

**Publication identity.** Shermin Sherkat, “Automated Task Planning for Construction Robotic Fabrication using Symbolic AI,” *Proceedings of the 37th Forum Bauinformatik*, pp. 69–76, 2026, DOI [10.18453/ROSDOK_ID00005835](https://doi.org/10.18453/ROSDOK_ID00005835). The proceedings state the conference dates as 2026-09-30 to 2026-10-02; those are event dates, not a separately verified online-first timestamp.

**AI experiment.** The study applies the ENHSP numerical automated task planner to PDDL 2.1 domains for multilayer robotic cassette assembly. It compares a full 11-task domain with a reduced six-task abstract domain, varying problem size by number of elements N. In the full domain, N=16/18/20 solved in 205/1,346/14,929 ms with optimal plan lengths 61/67/73; N=22 failed under the reported resource limits after 90,000 ms and 6,873,469 expanded nodes. The reduced domain solved N=22 in 89 ms (71 expanded nodes) and N=44 in 388 ms with an optimal 73-step plan. This is a real AI planning experiment with quantitative scalability metrics; it is not a neural-network experiment.

**Leakage / reproducibility boundary.** This is deterministic planning, so ML-style random train/test leakage does not apply. The important reproducibility variables are exact PDDL domain/problem files, planner version/configuration, hardware/resource limits and the abstraction level. The 2023 D496 artifact is related historical classical-PDDL material, but it is not the numeric PDDL 2.1 domain used for P285. The 2026 paper refers to the authors' software repository for full domains, but GitHub is not treated as the source of research facts or as a verified dataset release in this audit. No separate publisher/author/institution dataset DOI for P285's numeric domain files was confirmed.

## Other candidates screened this run

- **Open Industrial IoT Datasets for Smart Manufacturing Systems**, arXiv:2612.16578 (first submitted 2026-12-10; related journal DOI 10.1016/j.iot.2026.102189): six open plant-wide IIoT scenarios with 24-hour cycles, AGV variations and failures. The paper reports communication-pattern reproduction and causal analysis, but the reviewed abstract/full-text record did not establish a specific trained AI model, benchmark split and quantitative AI model result. Kept outside the main list under the project's actual-AI-experiment admission gate.
- **ArmnetBench v0.1 / Rollout then Recycle**: not a new dataset identity here. The master README already records D12 and the associated real-robot policy evaluation coverage; this run did not create a duplicate record.

## Scope and limits

No separate AI/robotics subagent processes were actually launched in this run. Search evidence was gathered from the arXiv record, proceedings PDF, De Gruyter and University of Stuttgart institutional pages, and the DaRUS repository. No Exa-specific search interface was available in the connected tools. No raw archive was downloaded, so no local SHA-256 or extracted representative subset is reported.
