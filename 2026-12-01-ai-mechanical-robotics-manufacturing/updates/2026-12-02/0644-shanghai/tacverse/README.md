# TacVerse：跨视觉触觉传感器的真实数据与 AI 基准

- 论文首次公开：[arXiv:2606.25877v1](https://arxiv.org/abs/2606.25877v1)，2026-06-24。
- 正式上线：[Advanced Robotics Research](https://doi.org/10.1002/adrr.70169)，2026-09-25。
- 数据：[Lan-2025/Tactile](https://huggingface.co/datasets/Lan-2025/Tactile)，CC BY 4.0，2026-12-02 页面快照为 24.7 GB。
- 规模：106,800 张真实触觉图像；七种视觉触觉传感器；形状分类、光栅分类、三轴力回归三项任务。

## 为什么进入核心清单

这不是只给数据而没有模型的采集论文。作者固定使用 ImageNet 初始化 ViT 检验同传感器、零样本跨传感器与少样本目标适配，并比较 ResNet-18、随机初始化 ViT、ImageNet-ViT 和触觉 MAE 预训练 ViT。精确结果见 [transfer_results.csv](transfer_results.csv) 与 [representation_results.csv](representation_results.csv)。

关键可核验结果：

- 光栅分类从 GelSightMarker 同传感器准确率 0.903，降到 MagicGripper 0.054、ViTacTip 0.041。
- 力回归从 GelSightNoMarker 同传感器 RMSE 0.186、R² 0.590，跨到 ViTacTip 后变为 1.277、−9.058。
- MAE 初始化在 Table 5 的四种传感器力回归中均为最低 RMSE；但形状和光栅并非每个传感器都由 MAE 最优。

## 数据清洗与覆盖

[dataset_inventory.csv](dataset_inventory.csv) 分别按传感器和任务复算，总和均为 106,800。[source_manifest.csv](source_manifest.csv) 固定官方文件名与页面显示大小。原仓是门控公开：需要登录并同意向发布者共享 Hugging Face 账户信息；数据卡正文为空，仓库未显示语义版本或可核对的 revision hash。

本批没有下载或再分发 24.7 GB 原始包，也没有把项目网页缩略图冒充原始样本。官方文件列表显示三个任务 ZIP 合计约 20.08 GB，另有 4.64 GB 的 `Tactile_Data_0412.zip`，但可见元数据没有说明两者是否重复，因此不把 4.64 GB 解释成额外样本。

## 划分与泄漏

作者先用 SSIM≥0.99 清除相邻近重复帧，再按 contact trial 或完整 trajectory 进行时间有序 60/20/20 划分；MAE 预训练只使用训练分区，少样本适配只从目标传感器训练分区抽取，验证和测试保持不动。详见 [split_audit.csv](split_audit.csv)。

这避免了同一接触试次的帧级泄漏，但没有留出物理形状、压头或全新传感器家族。跨传感器结果是真正的设备域移测试；同传感器结果只支持新 contact trial，不应解释为新物体泛化。
