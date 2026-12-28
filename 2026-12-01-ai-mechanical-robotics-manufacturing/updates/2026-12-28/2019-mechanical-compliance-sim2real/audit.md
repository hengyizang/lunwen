# Candidate audit — zero-shot mechanical compliance for sim-to-real manipulation

Audit date: 2026-12-28 (Asia/Shanghai)  
Status: candidate research record; no permanent P/D identifier assigned.

## Primary publication
Jiwon You, Cheng Pan, Sudong Lee, Josie Hughes, “Sim-to-real transfer for manipulation with zero-shot embodiment augmentation via mechanical compliance,” *Frontiers in Robotics and AI*, published online 2026-12-08, DOI: 10.3389/frobt.2026.1942059. Article type: Original Research; received 2026-07-19, accepted 2026-09-28. This is the publication date; do not infer it from volume/year.

Publisher full text: https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2026.1942059/full

## Actual AI experiment
- Simulation teacher: PPO in IsaacLab, MLP policy; observes proprioception plus privileged cube state, goal pose and previous action.
- Deployable student: behavior cloning of teacher actions from three RGB views (top, side, wrist); each view uses a frozen DINOv2 ViT-S/14 encoder, concatenated with proprioception, goal position and previous action; only the MLP head is trained.
- Training includes visual domain randomization (appearance, lighting, camera pose) and a performance-gated velocity-penalty curriculum.
- Real platform: UR3 with UMI parallel-jaw gripper; paired rigid and compliant TPU fingers, flexure hinge with three-axis rotation, stopper, three extension springs and silicone pads.
- Task: tabletop pick-and-lift. Policy trained in rigid-body simulation and frozen at deployment; compliance is introduced only by swapping the gripper, with no policy retraining.
- Controlled robustness conditions: nominal cube with table offsets 0, +6, +12 mm; unseen small cube, octahedron, tetrapod and half-cylinder at zero offset.
- Each condition has 30 evaluations over 25 grid locations; the five locations in row C are evaluated twice using two student policies. One trial per policy–grid-location condition.

## Quantitative result
At +6 mm table-height perturbation:
- lift achieved (lift-and-hold plus lift-then-drop): compliant 63.3% (19/30), rigid 36.7% (11/30);
- safety stop: compliant 16.7% (5/30), rigid 53.3% (16/30).
The paper's abstract describes these values as lift achievement and safety-stop occurrence. Do not conflate lift achievement with full lift-and-hold success.

Across other object and table conditions, compliance generally improves robustness but not uniformly. For nominal, 0 mm, rigid lift-and-hold is 80.0% versus compliant 76.7%; compliant performance is not universally superior. The authors also report occasional object drops due to finger twisting.

## Reproducibility and data access
The publisher's data availability statement links:
- simulation training / policy distillation code: https://github.com/jiwonyou0420/IsaacLab_CREATE/tree/CREATE
- physical deployment/evaluation code and experiment logs: https://github.com/jiwonyou0420/UR3_UMI

The article provides supplementary material through the publisher page. The experiment logs are publicly pointed to by the article, but a dataset-specific licence and immutable release tag/commit were not established in this audit. Therefore, retain official links only; do not mirror or redistribute logs, CAD/finger assets, or derived samples until rights and exact revision are checked.

## Validity / limitations
- Policy and robot/controller/sensing settings are held fixed for rigid-versus-compliant paired comparisons; the gripper embodiment is the manipulated variable.
- The systematic sweep is not a repeated-trial reliability study: each policy–grid-location condition is executed once. The authors explicitly identify fixed-condition repeatability as future work.
- Two student policies cover complementary workspace regions, with row C duplicated. Do not treat all 30 observations as 30 independently sampled locations.
- The “rigid” gripper has some residual torsional compliance; this makes the comparison conservative relative to an ideal rigid baseline.
- Compliance can cause finger twisting and object drops; more compliance is not automatically better. The authors have not yet established a stiffness/force calibration curve or generality to more demanding contact-rich tasks.
- The sim-to-real policy itself is trained in simulation; the reported hardware comparison is a zero-shot embodiment change, not zero-shot transfer without any sim-to-real preparation.

## Decision
Qualifies as a new, real-hardware AI/mechatronics experiment and candidate paper record. It does not qualify as a redistributable dataset record because no dataset-specific licence or immutable data revision was verified. No P/D ID and no core-index change in this batch.
