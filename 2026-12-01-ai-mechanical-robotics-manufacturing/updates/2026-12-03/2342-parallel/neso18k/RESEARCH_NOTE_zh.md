# Neso-18K / Neso 技术报告核验（机器人方向）

## 结论

建议把此前的“材料不足、暂缓”升级为主清单新增。现已有可核验的 arXiv v1 全文、作者项目页、HF 固定数据 revision、模型固定 revision 与实际原始 Parquet。数据和论文均为 2026-12-01 首次公开；2026-12-03 的数据 revision 只修正报告链接/标题，不是 18K 内容的新增版本。PDF 页眉写 `December 3, 2026`，不能据此把首发日写成 12-03。

## 数据

- 名称：Neso-18K
- 官方入口：<https://huggingface.co/datasets/molinx-ai/Neso-18K>
- 固定 revision：`68c367810eb45a50b61722440dd9f293f9b1e8f2`
- 创建：2026-12-01 09:07:20 UTC；数据分片于 12-01 提交。当前 revision：2026-12-03 06:39:05 UTC，仅为文档链接调整。
- 规模：18,249 条成功的多轮机器人轨迹，来自 10 个 LIBERO-Spatial 场景；16,954 full-task、609 picking、686 placing。含 716,291 个图像引用，对应 662,288 个不同图像。
- 文件：191 个 Parquet 数据分片，共 45,227,918,095 bytes；固定树共 199 个文件、45,228,279,863 bytes。
- 字段：`id`、内嵌 PNG 的 `images`、JSON 字符串 `messages`（角色、文本、推理字段、tool calls、执行反馈）。
- 官方声明许可：MIT（HF 数据卡）；数据卡没有逐项重述 LIBERO 场景资产的上游条款，故交付时表述为“发布者声明 MIT”，不扩大解释许可范围。
- 只有 `train` split；它是蒸馏训练语料，不是独立测试集。

## 实际 AI 实验

- 模型/任务：Neso-27B（Qwen3.8-27B 基座）在 LIBERO-Spatial 模拟器中以 Neso-RL 训练；从成功 rollout 蒸馏 Neso-4B（Qwen3.5-4B 基座），再继续 RL。输入是指令、RGB、机器人状态，输出末端执行器平移/旋转/夹爪命令。
- 训练数据：Neso-27B 的 1,500 个 task/initial-state 对由 full/pick/place 各 500 构成；报告明确这些状态与测试集不重叠。Neso-4B SFT 使用约 18K 成功轨迹，之后在 500 个 full-task 实例继续 RL。
- LIBERO-Spatial：Neso-27B 70.6%，Neso-4B 71.6%；基座分别为 0.2% 和 0.0%。
- 视觉/空间扰动：Neso-27B 在 LIBERO-Plus-Spatial 67.8%、LIBERO-PRO-Spatial 68.2%。
- OOD：LIBERO-Enhance 为 15 任务 × 5 固定初态 = 75 episodes；Neso-27B 的 Level 1/2/3 为 64.0/64.0/36.0%。
- 跨模拟器/embodiment：训练在 MuJoCo 单臂 Franka，RoboDojo 零样本测试在 Isaac Sim 双臂 ARX X5；General Pick-up 60.0%，三任务平均 25.1%。
- 真机：OpenArm 四个未见任务，Neso-27B 12/40（30%）。但 Neso 每任务 10 次，而 GPT-6 Astra、DeepSeek、Qwen 基线每任务仅 5 次，分母不等；未报告置信区间或独立重复。
- 工具消融：独立六任务子集为 120 episodes（每任务 20）；RGB-only 11.7%，加深度 31.7%。

## 划分、实验单位与泄漏风险

- 官方 Neso-18K 只有训练分区。若把轨迹随机拆成 train/test，同一场景、任务和初态池的近邻 rollout 很可能跨分区；应至少按 scene/task/initial-state 族分组，最好整场景留出。公开字段没有显式 `scene_id`/`initial_state_id`，需要由指令、首帧和状态联合聚类后才能做严格分组。
- 作者在构建蒸馏集时删除“相同或近似初态”的重复项，但没有公开阈值或分组清单，不能把这一步视为可独立审计的泄漏证明。
- 所有 18,249 条都是成功轨迹，存在强选择偏差；不能用该数据集本身估计原策略成功率，也不能评估失败恢复的真实分布。
- LIBERO-Spatial 属于训练域；`Origin` 结果是 ID，不应宣传成未见任务泛化。Goal、Enhance、RoboDojo 与真机才是较强外部验证。
- LIBERO-Enhance 的 75 个固定状态对所有模型公开复用，适合模型间比较，但后续反复调参会形成测试集适配风险。

## 可复现信息

- 报告附录给出 RL rollout、解码、优化器、阶段日程、蒸馏超参数、动作预算与采样设置；训练用 32×H20，并按理论峰值换算 H100-equivalent GPU-hours。
- 开放权重固定 revision：Neso-4B `76f75446e79cadde4990f2fce670cb3d394f69b4`（约 9.33 GB，Apache-2.0 标签）；Neso-27B `dfdcc8ad625a44c0e1c7d21b629b8574aa8f8d66`（约 55.63 GB，Apache-2.0 标签）。
- 论文：arXiv:2612.02557v1，arXiv 通用 DOI `10.48550/arXiv.2612.02557`，没有独立出版方 DOI。

## 实际提取与校验

- 完整下载固定 revision 的首个数据分片 `train-00000-of-00191.parquet`：254,390,822 bytes，SHA-256 `dec2c0a27884daff9729ca7e8debea049646a1dff61ac0829a7cd925288b7277`，与 HF LFS OID 相同；含 96 条轨迹。
- 从该分片无损抽出首条逻辑轨迹 `sft-000001`（全部字段、66 个内嵌图像引用、70 个消息 turn）：4,312,456 bytes，SHA-256 `415670fd4cef110699176bd7b5f26e669163da4f80be6cba2fcf243d3c790623`；Parquet round-trip 与原始行逐字段相等。
- 另生成首分片 96 行的轻量索引，记录任务文本、turn 数、图像引用数、内嵌图像字节、消息长度和终态成功标记；96/96 均为成功，与数据集选择规则一致。

## 一手来源

- arXiv 记录/版本/DOI：<https://arxiv.org/abs/2612.02557v1>
- 作者项目页：<https://molinx.com/research/neso/>
- 固定数据树：<https://huggingface.co/datasets/molinx-ai/Neso-18K/tree/68c367810eb45a50b61722440dd9f293f9b1e8f2>
- 数据 API：<https://huggingface.co/api/datasets/molinx-ai/Neso-18K>
- Neso-4B 固定权重：<https://huggingface.co/molinx-ai/Neso-4B/tree/76f75446e79cadde4990f2fce670cb3d394f69b4>
- Neso-27B 固定权重：<https://huggingface.co/molinx-ai/Neso-27B/tree/dfdcc8ad625a44c0e1c7d21b629b8574aa8f8d66>

本轮选题和事实核验均来自上述论文、作者项目页和机构发布页；本地资料只在候选已经确定后用于核重。
