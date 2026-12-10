# PrototypeBench（P244 / D456–D458）数据与实验审计
日期：2026-12-10（Asia/Shanghai）
批次：1519-prototypebench-real-sim-vlm-audit

## 结论
新增论文 P244；新增三个彼此配套但不可混计的数据记录：D456 PBench-Real、D457 PBench-Sim、D458 PBench-VLM。论文首次公开日期按 arXiv v1 提交日 2026-12-08；本轮没有将期刊卷期日期或平台上传日混作论文首发日。HF当前可见提交快照：Real 67f2def、Sim 1f6373d、VLM 354238e。Real/Sim页面未给可核实的独立首发日，记录为未单独标明；VLM当前完整上传提交约在2026-12-09，精确首发日仍应保留不确定性。

## 实验与数据范围
### PBench-VLA：真实与仿真
- 平台：SO-101实体机械臂；MuJoCo 3.5.0数字孪生，1ms物理步长、30Hz控制。
- 4场景族：desk01、microwave、tic_tac_toe、toaster；48条语言任务；正式VLA评测9项任务，覆盖seen（orange）、shifted（gray）、unseen（white）场景变体。
- Real：1,326 episodes、703,291 frames、3,978路视频（3视角×1,326）、约6.51h；数据卡顶部显示26.8GB，但逐场景表合计约24.4GB，故同时保留两种口径，不自行改写。
- Sim：1,326 episodes、706,290 frames、3,978路视频、约6.54h、8.25GB。
- 五种策略：Xiaomi-Robotics-0、π0.5、π0、LingBot-VLA-v2、LingBot-VLA。每个域内用相同1,326轨迹微调50,000步，LR 1e-5。
- 真实评估135次（5×9×3轮）；仿真675次（5×9×15 seed）。真实归一化credit：64.44、54.26、42.96、35.19、19.91%；仿真平均：47.26、50.13、30.54、41.77、25.56%。Pearson r=.81、Spearman rho=.80，但例如Xiaomi真实64.44%而仿真47.26%，相差-17.19个百分点，存在排序反转。
- 自动托盘交换180/180成功；450×450mm托盘，约130s/次。

### PBench-VLM：过程评估
- 217条标注episode；215条进入有效benchmark；3视角原视频651段；749个已核验事件segment（689动作、22危险、38停滞）；2,247个三视角clip；1,302张端点图；87 ROI。
- 固定证据：137个泄漏隔离test episodes、595个问题；动作联合正确性399条有效参考，prerequisite 128条，危险事件13、停滞26。
- 全视频检索：215有效episode，283动作参考、22危险、38停滞、16违规原因；三视角拼接视频1920×480@30FPS，tIoU阈值0.3/0.5/0.7。
- Qwen3.8-27B one-shot：joint action-attribute 72.68%，prerequisite 77.34%；但危险事件recall为0%，停滞事件召回100%。全视频tIoU=.5时localization recall 25.09%（71/283）、joint recall 17.31%（49/283），危险事件仍零恢复。ProcVLM-2B在固定证据危险事件检出5/13（38.46%），但停滞0/26。
- 不得把VLM QA结果写成VLA控制成功率。

## 复现与泄漏审计
- Real与Sim的1,326轨迹是各自域内的微调数据，不是论文公布的标准随机train/test切分。真正评估是9项任务的seen/shifted/unseen场景配置和独立rollout；必须按任务、场景变体、episode分组，不能按帧随机拆分。
- PBench-Real按episode分成4个场景子集；每episode的3路相机严格同步。同步视角不能当作三个独立样本。
- PBench-VLM固定证据137 episodes标称leak-isolated；全视频检索215有效episodes。HF Viewer显示train单split/2,898行，但论文协议定义的评测子集与Viewer split字段不同，需使用官方index/labels及评测脚本，不能仅依Viewer split名推断训练/测试角色。
- Real与Sim每一域均1326 episodes、同场景和任务数；配对关系可用于sim-to-real研究，但不意味着两域帧/动作数值单位相同。Real关节位置归一化[-100,100]、eef gripper[0,100]；Sim均以弧度存关节/夹爪，EEF xyz为米、姿态弧度。
- 当前实验仅SO-101单一机器人平台和一套固定场景系统；不能声称跨机器人具身、跨工厂或跨机械臂泛化。
- 真实实验三轮，每模型每任务3次，统计重复较有限；未见大规模多机械臂/多操作者验证。
- 仿真与真实相关系数仅五种策略的汇总关系，不能证明仿真分数可替代实机评测。

## 许可与分发
- PBench-Real：官方HF卡Apache-2.0；26.8GB页面总量与分场景表24.4GB不一致。
- PBench-Sim：官方HF卡Apache-2.0；8.25GB。
- PBench-VLM：官方HF卡CC BY 4.0；21.4GB。
- 本轮没有下载、提取或镜像媒体；三包合计远超适合本轮镜像的体量。未计算SHA-256，未声称已有本地副本。下游引用仍需遵循上游数据卡、视频隐私和素材归属说明。

## 其他本轮筛选
- VAGA（arXiv:2612.13611，2026-12-08）项目页报告150 episodes/13上游数据集/22 embodiment groups/712人工subtasks，VAGA在tIoU=.5 F1 65.57、mIoU 64.51；策略任务500 episodes、50 tasks总体成功率39.0%，world-model 500 RoboTwin test episodes子任务完成90.62%。但HF卡未显示明确license字段，且13个上游来源的媒体再分发权限不能由论文作者单方面覆盖；本轮不新增正式数据集，不镜像。
- RoboProcessBench（arXiv:2606.13040）已存在D184/D244和P178/P232相关记录；本轮不重复编号。当前HF README显示CC BY 4.0仅覆盖作者原创QA、标注、组织、split manifest和metadata，GM-100、RH20T、REASSEMBLE、AIST-Bimanual上游视频/轨迹/传感器材料继续遵循各自许可。
- VAGA与RoboProcessBench均是过程理解/子任务标注方向，和PBench-VLM的物理执行过程评估相邻但非同一数据/论文。

## 本轮未做
- 未下载媒体文件、未提取小样本、未生成SHA-256。
- 未实际启动多个独立子智能体；未发现可调用的Exa专用检索接口。本轮证据来自arXiv全文、作者官方项目页和Hugging Face官方数据卡/历史提交。
