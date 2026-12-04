# TacFiLM 固定快照审计

数据：[HF固定commit](https://huggingface.co/datasets/cmori7/TacFiLM-dataset/tree/d2c3c630818e96f5a63d4120814348cf74ec8208)，数据卡声明CC BY 4.0；固定树没有独立LICENSE文件。

- `hf_tree_d2c3c630.json`含分页合并后的固定树响应；`file_inventory.csv`列出108文件、9,795,382,842 bytes及对象/LFS标识。
- 四个TFDS 1.0.0分区合计279 train + 69 val = 348 episodes：circle-m 51/11、circle-l 81/21、USB 81/21、drawer 66/16。
- 论文写每任务80条示范（320），而公开快照为62/102/102/82。无法证明当前包就是论文训练集逐条原版。
- 论文的1,020次rollout由480 ID、300 OOD、240 ablation组成；这些测试轨迹未进数据集。公开val也没有采集批次、操作者或硬件留出，不能替代论文部署测试。

论文：[Springer DOI](https://doi.org/10.1007/978-3-032-37092-1_2)，2026-09-11 online first；arXiv v1 2026-03-15、v2 2026-07-15。没有把卷期或数据公开日当论文首发日。
