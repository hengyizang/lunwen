# AI × 机器人候选：KlaskTron-IL

## 结论

建议作为一组“旧数据 + 新论文”增量纳入主清单，二者必须分开标时：

- 数据集首次公开：2026-04-22T11:49:37Z；当前固定版本为 Hugging Face commit `037c9acae8e84f22d6f09b9e9ebbfe3940295019`，最后修改 2026-05-04T15:18:54Z。
- 论文首次公开：arXiv `2611.03091v1`，2026-11-02 13:11:21Z；未发现论文 DOI。相关硬件平台论文 DOI 为 `10.15607/RSS.2026.XXII.038`，不能误写成 KlaskTron-IL 论文 DOI。

论文：[KlaskTron-IL: A Contact-Rich Adversarial Imitation Learning Benchmark with a Validated Sim-to-Real Bridge](https://arxiv.org/abs/2611.03091)

原始数据：[KlaskLab/klasktron-il-benchmark](https://huggingface.co/datasets/KlaskLab/klasktron-il-benchmark)

固定版本树：[commit 037c9ac](https://huggingface.co/datasets/KlaskLab/klasktron-il-benchmark/tree/037c9acae8e84f22d6f09b9e9ebbfe3940295019)

## 实际 AI 实验闭环

- 任务：接触丰富的双智能体 Klask 模仿学习与对抗控制；机器人接口为 12D 状态、4D 联合动作（单策略 2D 速度命令），50 Hz。
- 模型/算法：PPO 合成专家、两层 MLP 行为克隆（BC）、GAIL、BC 初始化的 PPO（稀疏/稠密奖励）。
- 数据规模：三层共 35,204 episodes、5,402,955 transitions：硬件人类演示 111 episodes/80,591 steps，轴镜像增强 444/322,364，PPO 合成专家 34,649/5,000,000；发布文件合计约 838 MB。
- 评估证据：BC 与 GAIL 各以单个训练策略做 3 次随机评估重复，每次 1,000 episodes；BC 合成人数扩展实验用 80k/250k/1M/5M 四种前缀、每规模 5 个训练种子并报告 95% CI；BC+RL 的 2×2 实验每条件 5 个训练种子、每种子对冻结 PPO 专家评估 1,000 episodes。
- 关键结果：BC(human 80k) 0.102 goals/episode，GAIL 0.116；BC+RL 稀疏奖励 0.138、稠密奖励 0.128。5M BC 的闭环性能仍比专家约低 0.015 goal differential/episode，虽 held-out predictive R² 随规模从 0.44 升至 0.67。
- 硬件证据：5M BC 在真实 KlaskTron 上零样本部署；与 PPO 专家匹配的人类对局共 7.3 min/21,818 steps。论文同时限定：只验证 PPO 专家和这一 BC 策略，GAIL/BC+RL 未部署。

## 数据版本、许可与可访问性

- Hugging Face 仓库公开、非 gated；卡片许可证为 CC BY 4.0。
- 当前 revision：`037c9acae8e84f22d6f09b9e9ebbfe3940295019`。
- 每个 tier 只有一个名为 `train` 的发布 split；不是传统 train/validation/test 划分。
- 官方 Parquet 与原始 pickle 同时提供。Parquet 是更安全、可检查的镜像；pickle 仅应在可信环境中反序列化。
- `rew` 是全零占位字段，不能用于 offline-RL return、过滤或评分。

## Split、实验单位与泄漏风险

- 发布数据没有官方 episode-level holdout 清单；合成数据扩展实验使用同一 5M 文件的 80k/250k/1M/5M 前缀。闭环指标来自新的模拟 rollout，不应把发布的单一 `train` split 当作独立测试集。
- 论文报告 held-out predictive R²，但当前公开卡片没有给出可直接复建该 held-out 划分的 episode ID；复现时必须另存自己的 episode-group split，禁止逐 transition 随机拆分。
- Tier 1 的人类动作由相邻位置有限差分重构；若输入状态包含速度通道，动作标签近乎确定可预测，构成明确的数据泄漏风险。论文的缓解措施是 BC 训练时把速度观测置零。
- 本候选的代表性子集在保留原始 `obs/next_obs` 的同时增加 `obs_leakage_mitigated` 与 `next_obs_leakage_mitigated`，将索引 2、3、8、9、10、11 的速度通道置零；未把该派生列冒充原始数据。
- 训练/评估基本单位应是完整 episode 或在线 rollout，不是单独 transition；交叉验证或 holdout 必须按 `episode_id` 分组，以免同一轨迹相邻帧跨集合。

## 已提取数据

- 官方固定 revision 的完整人类硬件演示 Parquet（80,591 rows、111 episodes、7,152,881 bytes）已在隔离审计环境完整下载并校验；为控制仓库体积，本次交付不镜像该文件，固定官方 URL、大小和 SHA-256 保留在 `source_manifest.tsv`。
- `subset/klasktron_human_10episodes_leakage_mitigated.parquet`：按排序后的 111 个 episode ID 等距抽取 10 个完整 episode，共 6,514 rows；保留原字段，删除无信息的全零 `rew`，新增两列泄漏缓解观测。
- 验证：10 个 episode 的 step 均从 0 连续递增；每个 episode 恰有一个 terminal；比较的 6,504 对相邻 transition 中，前一行 `next_obs` 与后一行 `obs` 完全一致（容差 1e-6）。

`extract_subset.py` 是从完整官方人类层重建代表子集的脚本；当前瘦身交付不能直接运行它。复跑前须按 `source_manifest.tsv` 的固定 revision URL 下载完整 Parquet，核对 7,152,881 bytes 与 SHA-256 `d4891ca4f2a30b8ec79a76a9c083c275a74f856124811e23fd91b1506728c89b`，并保存为 `raw/klasktron_human_full.parquet`。

## 复现信息与限制

- 论文给出 BC 超参数：两层 MLP、每层 64 units，batch 128、20 epochs、学习率 `6.72e-4`，含 entropy regularization 与 L2；GAIL 约 5M steps、batch 2048、学习率 `2.15e-4`、gamma 0.99。
- 真实硬件迁移只在命令范围接近执行器辨识范围 ±0.2 m/s 时有证据；GAIL/BC+RL 使用 ±1.0 m/s，超出该范围 5 倍。
- 观测是状态向量而非视觉输入；论文明确当前发布不含整理后的图像数据集。
- PPO 合成专家不代表上限：Elo 1283、对 1200 baseline 胜率 61.8%，对娱乐型人类胜率 10%。

## 证据优先级

事实来源只使用论文全文与作者/机构公开数据页。GitHub 未用于选题或事实核验，仅可在主智能体最终交付时用于核重和写入。
