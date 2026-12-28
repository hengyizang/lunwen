## 2026-12-29 02:19 — MechVQA / CADAgentBench 审计

本批发现两项满足“可核对AI实验+公开数据”候选门槛的机械工程资源。由于主索引并行开放PR中存在大量P/D编号冲突（多个P266/D477候选），本批不分配永久编号，先以候选审计登记。

## A. MechVQA / MechVL

**论文与日期**
- Qian Kou et al., MechVQA: Benchmarking and Enhancing Multimodal LLMs on Comprehensive Mechanical Drawing Understanding.
- arXiv DOI 10.48550/arXiv.2605.30794；v1首次提交2026-05-29，v2 2026-07-07，v3 2026-12-04。arXiv明确v3为metadata update，不是新实验或新论文首发。
- 正式论文：ICML 2026，PMLR 306，pp.60495–60522；会议日期2026-07-06至11。
- 论文：https://arxiv.org/abs/2605.30794；出版方：https://proceedings.mlr.press/v306/kou26c.html

**数据（与论文日期分开）**
- 官方HF SFT数据：https://huggingface.co/datasets/XiaofengAlg/MechVQA
- 数据卡公开发布日期2026-08-03；Apache-2.0；1.65GB。
- 13,515 QA记录、3,371张唯一图像；train 12,749条/3,126图，validation 766条/245图。
- 论文完整研究benchmark约3.3k张图、约21k QA、10个子任务；公开SFT release不是完整评估benchmark。作者项目页称独立公开evaluation benchmark为1,185 QA+图纸，额外内部训练数据未公开。

**AI实验**
- MechVL-4B：SFT + 两阶段self-play RL。官方报告总分84.85；Gemini-3-Pro-Preview 77.28（闭源最佳），GLM-4.6V 78.91（开源最佳）。84.85相对77.28高7.57个百分点。
- Recognition/Reasoning/Judging分别89.70/77.04/82.81；hard subset 75%，相对Qwen3-VL-Plus 66%高9个百分点。
- 两阶段self-play RL消融由81.95升至84.85；比较DAPO、GRPO、GSPO及三项奖励项。以上是图纸VQA得分，不是实物检测或制造合格率。

**划分与泄漏**
- train/val无图像hash重叠。2026年10月公开release补充精确图像SHA-256 benchmark去污染：排除2,555条与官方评估benchmark图片hash重叠记录；再排除465条train侧跨split图片重叠和6条完全重复payload。最终13,515条。
- 严格零重叠子集复核为440张图/732 QA；MechVL-4B-RL 649个正确答案，GLM-4.6V 631个。此协议与论文84.85全benchmark分数不同。
- 精确hash不能排除近重复、同零件不同视图/同一零件族泄漏；建议按图纸、零件族和来源分组留出。不得将SFT train/val当作完整无偏测试。
- 官方提供推理、evaluation、EasyR1 RL训练框架、SFT配置；模型权重在ModelScope，HF镜像仍在进行。HF卡公布train.jsonl SHA256 427d15a2a54a16bd5a4f3fb19e1476445f171d90a799eeada24ebebeffe110ee，val.jsonl SHA256 8bf9dfe4e2e2e82cd08275cfe8ece5b84c121559a26a182d9b36d9aa5065028d；本批未下载独立重算。

## B. CADAgentBench

**论文与日期**
- Jiale Liu et al., CADAgentBench: Benchmarking LLM Agents on End-to-End Mechanical Engineering Workflows.
- arXiv:2612.06015 v1，首次提交2026-12-03 16:26:33 UTC；DOI 10.48550/arXiv.2612.06015（arXiv页注明DataCite注册pending）。不是期刊DOI。
- 论文：https://arxiv.org/abs/2612.06015；项目：https://cadagentbench.github.io

**公开数据**
- HF：https://huggingface.co/datasets/Leoxx/CADAgentBench；200个公开task rows，test split，342MB。
- Reconstruction 100项：standard parts 79、castings 15、revision 6；Design 100项：scratch design 57、lightweighting 43。
- 每任务含自然语言指令、工程图PNG或CAD脚本/输入、提交脚本路径、subset和许可字段；重建任务限时60分钟，设计任务120分钟。
- 数据卡混合许可CC-BY-4.0与GPL-3.0，必须按task的license字段分别遵守，不能把全包标为单一许可。

**AI实验**
- 论文评测11个前沿LLM agent；最强配置overall 75.0%，两个任务赛道由不同模型家族领先。
- 每任务提供交互sandbox、3D渲染与in-loop solver；独立rule-based verifier检查真实尺度几何和unseen-load。
- 轨迹分析指出高密度图纸即使有3D渲染仍困难；设计agent会过拟合in-loop checks而未通过最终judge。75.0%是论文overall指标，不是所有任务成功率或实体制造合格率。

**复现/泄漏风险**
- HF目前只有test split，200任务，无公开train/validation split。尺寸扰动可降低直接记忆答案，但仍应审计零件家族、图纸来源、标准件系列和尺寸变体是否跨任务泄漏。
- in-loop solver与最终独立verifier须分开报告；锁定agent harness、模型/API版本、工具调用策略、资源限制和随机种子后才能可比复测。
- Harbor格式；要求Linux x86-64、Docker、Python>=3.12、git-lfs。FreeCAD、CadQuery、build123d、CalculiX、Elmer、OpenFOAM等工具许可独立于数据许可。
- 本批未运行11-agent benchmark，也未取得完整逐模型/逐track表格与固定seed日志；仅记录论文摘要报告75.0%。

## 本批处理
- 两项均先列候选；MechVQA v3只标metadata update，不误记为新实验。
- CADAgentBench按每个task许可分别管理。
- 本批未下载、提取或再分发原始文件，不报告本地SHA-256。
- 因并行PR编号冲突，不分配永久P/D编号，待合并队列协调后再定。