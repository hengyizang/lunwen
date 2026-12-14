# Learning-Augmented Robotic Automation — candidate audit (not admitted to P/D register)

Audit timestamp: 2026-12-14 16:19 Asia/Shanghai

## Decision
High-priority AI × robotics / smart manufacturing candidate. Do not assign P/D identifiers yet: the paper exposes supplementary source data for selected figures, but the full task-controller training demonstrations, safety-monitor training data, complete production logs and immutable dataset release/licence are not available as a documented public raw-data package. Article CC BY 4.0 covers the article, not automatically the underlying factory data or third-party materials.

## Identity and dates
- Yunho Kim, Van Quan Nguyen, Taewhan Kim, Young Jin Heo, Joonho Lee, "Learning-augmented robotic automation for real-world manufacturing".
- Nature Communications Article in Press, published online 2026-12-12; received 2026-04-24, accepted 2026-10-21.
- DOI: https://doi.org/10.1038/s41467-026-79488-4
- arXiv:2604.22235 v1 first submitted 2026-04-24; v2 revised 2026-11-06. Do not confuse first preprint date with journal online publication.
- Publisher: https://www.nature.com/articles/s41467-026-79488-4
- Authors' lab page: https://lee-robotics.github.io/projects/solder/

## System and AI experiments
Hybrid factory automation architecture:
- Conventional task scheduler and pre-taught motions retained for structured workflow portions.
- Learned task controllers for variable motor-core grasping, deformable cable insertion and soldering/tool-tip alignment.
- Neural 3D safety monitor predicts collidable regions from raw point clouds; speed is modulated among nominal, reduced and protective-stop modes, with model-based low-level speed limits and robot collision stop.
- Less than 20 minutes of real-world data per task is reported.
- Comparisons include the proposed structured-observation controllers, naive imitation learning using full-resolution stereo RGB, fine-tuned VLA π0.5, and conventional image-segmentation/depth or RGB waypoint pipelines. Authors state structured observations/task-specific inductive bias, not model scale, explain reliability at this data budget.
- Subtask controller comparisons: 150 trials per subtask; the authors' controllers report >99% success across the three subtasks. Generic learning baselines may grasp the motor core but often miss target pose and require several cable-insertion recoveries.
- Production-line deployment: electric-motor assembly, cable insertion and soldering; 5 h 10 min continuous run, 108 motors, 324 cable-insertion/solder operations, two premature-termination failures (322/324 = 99.38%, reported 99.4% per-operation success); product-level downstream tensile/electrical QC passed at 99.4% in the article abstract. No physical safety fence; neural safety monitor handled human approach by slowing/pausing and resuming.
- Blind solder-joint preference study involved 50 people. Human takt-time and solder-quality comparisons are reported.
- These are factory deployment results, not a public standardized benchmark with independent sites or factories.

## Data access and licence
- Nature page lists Supplementary Data 1 (XLSX), described as source data underlying Figure 5, plus supplementary PDFs and nine videos. This is useful evidence for selected plotted results, not a complete raw training dataset or full 5-hour production telemetry.
- No immutable public dataset release, full demonstration archive, per-task raw recording manifest, complete QC records, or data-specific licence was verified in the publisher/author pages during this audit.
- Article licence is CC BY 4.0. Do not infer that factory recordings, employee imagery, point clouds, robot logs or third-party assets can be redistributed under the article licence.
- Keep the official publisher supplementary entry point; do not mirror source media without confirming rights and privacy restrictions.

## Evaluation units and risks
- Keep the units distinct: 150 trials per subtask; 324 production operations; 108 finished motors; 50 human preference participants. These are not interchangeable sample counts.
- 322/324 successful operations is a per-operation result; 99.4% product-level QC is a separate claim and should not be silently treated as the same denominator.
- The 5 h 10 min deployment is one factory run, not repeated multi-day reliability evidence or multi-site validation.
- Data volume under 20 min per task is reported, but exact number of demonstrations/episodes, operators, scene variants and train/validation/test split manifest were not verified from the public summary.
- For a future replication, split by motor instance, production session, operator and workcell/day; keep all frames/point-cloud samples from one operation in one partition.
- The paper's factory deployment demonstrates a hybrid system; it does not isolate the causal contribution of each learned component to the 99.4% line-level result.
- Neural safety monitor validation must be distinguished from certified functional safety. The paper's reported deployment is not a substitute for a formal safety certification claim.

## Admission checklist
1. Public, immutable release of task-controller demonstrations and/or machine-readable production telemetry.
2. Per-file manifest, data version, licence, provenance and privacy clearance.
3. Exact task/operation/session/worker splits and training configurations.
4. Reproduction of at least one controller and safety-monitor result from released data.
5. Separate reporting of operation success, motor-level QC and safety-monitor interventions.
6. Only then consider a formal P/D entry and legal small-subset extraction.

No raw training data were downloaded, extracted, cleaned, mirrored or hashed in this run.
