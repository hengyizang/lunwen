# HUMANO 机器人 AI 评测数据

本目录收录 100 个任务归档的固定版本下载清单，以及论文表 2 和表 3 的 102 项策略评测结果。训练数据为 Unitree G1 在仿真中的运动操作示教。下载清单给出任务压缩包的地址、字节数和发布方 SHA-256；实际的轨迹与图像在各压缩包内。任务名可能跨套件重复，请使用“套件 + 任务文件名”作为键。

- `tasks.csv` 含 100 行、8 个套件，固定数据版本 `d8d8b9c7b05141cf110123f853b7aca7e3350df3`。逐行验证发布方 LFS 文件大小与树记录一致。源站列出 26,782,777,625 字节的任务包，未计算另外六个仿真资源包。文件摘要取自发布方元数据，未对远端 100 个 ZIP 的全部字节重新计算。
- `policy_success.csv` 中 `in_distribution` 为 6 种策略在 8 个套件的均值以及各策略的宏平均。`out_of_distribution` 为相同 6 种策略在 7 种偏移下跨套件的均值及各策略的总均值。未把宏平均当作额外的独立试验。每个任务在每个评估条件下运行 25 次。数字保留原文一位小数，无插补、无重复的表号、策略和条件组合。
- 发布数据卡列出 5,000 条训练示教和 20,000 个冻结评估回合。论文另计 30,000 条基于原轨迹生成的 OOD 演示。冻结评估配置与这些衍生演示的作用不同，应独立计数。论文发表时间及本数据快照更新时间均为 2026-11-30。

**署名与来源**　Jiajun Fu 等，HUMANO，2026。著作按论文的 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 署名；本表对原文的数值进行了宽表转长表和变量名规范化。作者数据卡标注 Apache-2.0；外部模型及场景素材以各自原始条款为准。[论文与表 2–3](https://arxiv.org/html/2611.41337v1) · [数据卡](https://huggingface.co/datasets/Symbiosis-Robotics/HUMANO/blob/d8d8b9c7b05141cf110123f853b7aca7e3350df3/README.md) · [100 个压缩包元数据](https://huggingface.co/api/datasets/Symbiosis-Robotics/HUMANO/tree/d8d8b9c7b05141cf110123f853b7aca7e3350df3/data?recursive=true&limit=500)
