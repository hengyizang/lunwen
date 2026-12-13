# P275 / D486 — Robo2Process / RoboProcessBench

审计日期：2026-12-14（Asia/Shanghai）
准入决定：正式主清单。P275为研究论文；D486为作者发布的QA benchmark/训练语料。底层视频与机器人原始轨迹不随本数据包CC BY许可一并再授权。

## 论文与版本
- Dayu Xia et al., “Robo2Process: Benchmarking and Learning Process-Aware Understanding in Vision-Language Robotic Manipulation”
- arXiv:2606.13040 v1首次提交：2026-06-11 08:20:42 UTC；v4最后修订：2026-10-15 11:47:23 UTC。
- DOI：10.48550/arXiv.2606.13040（arXiv DOI，非期刊DOI）。
- 作者称论文被NeurIPS 2026接收；本审计仍以可核对的arXiv v4版本和HF发布卡为版本锚点。

## 数据 D486
官方数据页：https://huggingface.co/datasets/ProcessBench-2026/RoboProcessBench
- 当前HF页面显示README commit e1ef9c3；本轮可见的main为可变分支，未取得完整数据仓库不可变revision，复现实验应先冻结全仓库commit。
- 57,892 QA rows；48,841 ProcessData-SFT rows，9,051 ProcessData-Eval rows。
- 12个问题族、260项操作任务；Parquet/JSONL，含SFT/Eval manifests、task distribution、asset license table、prompt templates、reconstruction notes、benchmark card及Qwen LoRA adapter/预测结果。
- HF元数据声明CC BY 4.0。此许可仅覆盖作者有权授权的新问题、答案标注、组织结构、split manifests及元数据；完整上游视频、完整帧dump没有再分发，GM-100、RH20T、REASSEMBLE、AIST-Bimanual各自原始素材继续适用各自许可。

## 实际AI实验
- ProcessData-Eval上比较18个VLM（16个zero-shot baseline + 2个SFT模型），包括Qwen2.5/3-VL、InternVL-3/3.5、RoboBrain-2.0、MiMo-Embodied、Embodied-R1.5、GLM-4.6V、Gemini、GPT及Claude。
- SFT：Qwen2.5-VL-7B与InternVL-3-8B，LoRA rank 8 / alpha 16，冻结视觉编码器，4×NVIDIA H200训练；评估1×H200，temperature 0.01、max output 512。
- ProcessData-SFT-Qwen在12项任务T1–T12上的准确率：58.5/82.7/75.0/92.5/87.7/45.4/92.4/63.4/17.0/51.0/96.5/97.8%；ProcessData-SFT-Intern：56.8/81.9/77.3/92.8/88.2/45.3/91.5/66.3/16.3/55.4/97.0/95.7%。
- 对照：primitive-local progress T5最佳zero-shot仅34.4%（随机基线33.3%）；temporal ordering T8最佳zero-shot仅22.3%，SFT后约16–17%，显示时间重建没有随局部状态学习改善。
- 外部RoboRewardBench（2,831 episodes）：RoboReward-4B Group/OXE MAE从0.845/0.847降至0.457/0.431；8B从0.665/0.768降至0.426/0.399；RoboArena 4B小幅改善1.089→1.046，但8B反而退化0.996→1.018。论文报告跨模型process score与reward error相关ρ=0.818（11个开源基线），属关联而非因果证明。

## 划分、泄漏与数据质量
- 论文称SFT/Eval按完整episode或recording group隔离，seed 42，减少近重复轨迹泄漏；这比随机QA行切分更可信。必须保留manifest，不可重做row-level random split。
- 数据源混合：GM-100长尾目标任务；RH20T接触丰富多模态轨迹；REASSEMBLE原语链；AIST-Bimanual双臂动作。12个问题族并非每个来源都覆盖；需按source/task family报告分层结果，避免跨源覆盖不均造成聚合分数误读。
- 每个任务族从SFT+Eval合并总体随机抽50条，由两位标注者独立作答，平均准确率超过90%。这是总体可回答性抽检，不是Eval-only human baseline。
- 训练QA和评估QA的视觉证据可从上游来源重建，但完整原始视频/帧没有在此release再分发；重建时须按asset_licenses.csv处理上游授权，不能仅依赖CC BY 4.0数据卡。
- 论文v4新增MiMo-Embodied与Embodied-R1.5两条baseline，但早期16模型相关性图未包含这两者；跨表比较须注意模型集合不完全一致。
- T8/T9接近随机，T5也仅略高于随机；不能把模型在T12原语链恢复上的高分解释为通用时序理解。

## 本轮执行边界
- 已核对arXiv v1/v4日期、全文实验表、官方HF split/许可说明。
- 未下载完整HF Parquet/JSONL/adapter；未抽取、清洗、镜像或计算本地SHA-256。
- 未再分发上游视频、传感器数据或机器人轨迹。
- 没有实际启动多个独立子智能体；不将并行工作描述为已完成。
