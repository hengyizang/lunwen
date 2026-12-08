# Spa-Bench 原始证据索引

1. arXiv v1（首发2026-10-08）：https://arxiv.org/abs/2610.12696
2. 作者论文全文：https://arxiv.org/html/2610.12696
3. 作者项目主页（4,092 episodes、实验结果、协议说明）：https://justintiensmith.github.io/Spa-Bench/
4. 官方训练数据卡（1,200 episodes、612,733帧、29.4GB、Apache-2.0）：https://huggingface.co/datasets/Spa-Bench/spa-bench-training-teleoperation-1200
5. 官方评测信息表（2,892条策略评测元数据）：https://huggingface.co/datasets/Spa-Bench/spa-bench-data-information
6. 官方π0.5 rollout仓（920录制；900计分+20额外；7.4GB；Apache-2.0）：https://huggingface.co/datasets/Spa-Bench/spa-bench-eval-rollouts-pi-0-5-full
7. 其余策略rollout仓库由官方HF组织 Spa-Bench 发布；每个模型单独分仓，不应混并为一个同质测试集。

## 关键核验
- 作者项目页说明4,092总episode=1,200示范+2,892评测rollout。
- 官方训练卡给出30FPS、五相机、SO-101、六任务各200示范。
- 论文全文说明withheld-cell split、五种策略及三种完整900-rollout协议；OOD每任务50次、直接指令20次/任务，并给出Wilson 95%区间。
- 许可只采用各训练/rollout数据卡明示的Apache-2.0；评测信息表没有单独许可字段。
- 本轮未下载原始视频、parquet或模型权重。
