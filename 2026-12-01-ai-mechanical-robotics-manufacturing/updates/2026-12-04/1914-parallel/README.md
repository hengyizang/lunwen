# 2026-12-04 19:14（上海）并行增量

本批由机械、机器人、机电一体化、智能制造、数据许可/实取和交叉复核六路独立推进。新增选题来自当日官方数据发布、学术全文和作者/机构页；既有本地清单只用于核重，GitHub只用于最终交付。

## 主清单新增

### D216 / P204：RoboColosseum-25K真实机器人策略评测

- **时间与版本。** 论文arXiv v1于2026-11-02首发。官方HF组织在2026-12-03首次公开25K数据；本批固定revision `92ce78c1e34068547a8a7759736671081373316b`，API `lastModified=2026-12-03T14:49:40Z`，上海日期按12月3日记，不把12月4日核验日冒充首发日。
- **原始数据。** 26,472次实体机器人策略评测：23,996 Open-track、2,476 Fine-tune；Franka 10,907、Bimanual YAM 10,535、SO-101 2,554个Open trials，另有四平台Fine-tune。官方viewer为18,643,262个Open-track frame rows，文件规模约276GB。
- **许可与访问。** 官方卡明确Apache-2.0、非gated；其余约276GB保留官方入口。本批实际保存SO-101完整评分Parquet（2,554×32，632,672 bytes，SHA-256 `24bccfa5fb45f449111bdd7f423f04e063d4c99666613560234f9229dd26d307`）、官方卡、固定API摘要和120行代表表。
- **AI实验。** 论文比较GR00T N1.7、pi0.5、MolmoAct2、G0.5、LingBot-VLA v2，以及GPT-6 Astra、Claude Opus 5.5、Grok 4.7。Open-track为5,699个同场景盲配对/124 sites；Fine-tune为20任务、每任务100条示范、每模型—任务25个trial slots。
- **结果。** SO-101平均成功率GR00T N1.7为82.4%、pi0.5为77.6%；四平台模型排名Kendall W=0.24。G1五任务没有任何完整成功，但平均progress为13.3%–23.2%。主动matchmaking用400–500配对达到约90%全量排序一致性，均匀采样约需1,000。
- **版本边界。** 论文实验只收集到2026-10-28；当前公开包记录延伸至12月1日，且有26,472 trials。不能把论文5,699配对的排名投射到所有新增发布行，必须重跑同一统计模型。
- **划分与泄漏。** Open-track是公开评分集而非隐藏test；同一A/B比较、场景、站点与评审会产生相关性，分数还是单评审主观判断。策略的action space/control rate不同；Fine-tune各用官方适配recipe，衡量端到端适配而非同一优化器下的架构消融。发布后可用于失败挖掘，但未来模型若看过这些标签，不能再把同一记录当无污染评测。
- **实取审计。** SO-101评分原件含1,330个comparison IDs，其中1,224个完整双边配对、106行缺公开对手；12个策略、92个自由文本scene labels、23个评审ID，成功144/2,554。代表表按策略各取episode序首尾5条，并移除instruction、evaluator note、scene、run/evaluator ID，避免再分发非必要自由文本。

## 核重、延后与排除

- AIRoA MoMa 5k虽然规模大，但公开集仅success-only/train，自定义条款禁止数据及衍生模型再分发；论文checkpoint训练还用了独立内部15,952小时数据，暂缓。
- ROBO-SWE当前数据卡的4,248 cycles与论文3,540 attempts/3,529 trajectories不一致，且236任务公平审查与组件许可尚未完成，留待组件级审计。
- EmbodiVerse的v1.0.0有100任务，当前main已撤回两项只剩98；数据许可只有`other`而无LICENSE，暂缓。PersonaRobotBench仍写数据将来发布，同样暂缓。
- HubEgo-100K虽有CC BY原始数据，但论文明确benchmark将在后续版本加入；当前没有在该数据上完成的AI模型实验，不进入核心清单。CarGaze的论文与分割代码仍标`COMING SOON`，排除。
- PRISM论文声称5,000+机器人轨迹、25+任务和RGB-D/F-T/触觉/人类配对流，但官方ModelScope固定commit只有360个PKL、1,320个AVI，PKL SHA去重后仅334条；样本视频还是640×480@30Hz，PKL没有深度、F/T、触觉或paired-human。当前公开物不能复现论文实验，暂缓。
- 机械分路的悬臂梁PI-GNN、机电分路的EV牵引仿真数据、PGDA-Net、FSM-Net等证据充分但早于当日原始发布，已保留为下一轮独立固定版本候选，不与本批抢写。

## 文件

- `datasets_added.csv` / `papers_added.csv`：D216与P204。
- `candidate_review.csv`：纳入、延后与排除的版本/许可理由。
- `robocolosseum25k/so101_open_track_scores.parquet`：官方固定revision的完整SO-101评分原件。
- `robocolosseum25k/so101_representative_scores_120.csv`：隐私最小化、按策略分层的代表表。
- `robocolosseum25k/profile.json` / `paper_results.csv`：实取规模与论文实验单位。
- `SOURCES_AND_ATTRIBUTION.md`：来源、许可、归属与再分发边界。
- `prepare_batch.py` / `validate_batch.py`：可复算抽样、profile与主索引验证。
