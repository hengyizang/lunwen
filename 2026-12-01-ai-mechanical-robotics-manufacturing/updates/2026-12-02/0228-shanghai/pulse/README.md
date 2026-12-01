# PULSE 固定样本与复核记录

- 数据集：PULSE v1.1（2026-10）；v1.0 首发于 2026-05。配套论文首发为 2026-11-29，日期分开记录。
- 官方全量入口：https://huggingface.co/datasets/velvet-pine-22/PULSE
- DOI：https://doi.org/10.57967/hf/11314
- 公开样本：https://huggingface.co/datasets/velvet-pine-22/PULSE-sample
- 样本固定修订：`221e550a9e864867a5e76d7c6f33c38e443a7a23`
- 许可：CC BY-NC 4.0；全量数据还需接受发布方访问条件。
- 本目录的 `pulse_sample_action_segments.csv` 是平台公开预览中 v1/s1 的前 10 个非空动作片段，保留 15 个作者字段，只统一为 RFC 4180 风格 CSV。SHA-256：`f805be70a87dd1797353603c7b1c388040ce4d99184ec28294d4f6ca33106d75`。
- 覆盖边界：这是 7,356 个 v1.1 动作片段的代表性小样，不包含五模态原始 100 Hz 信号，不能代替全量数据。

## AI 评测与划分

作者论文使用按志愿者分层的五折交叉验证，每个志愿者只进入一个测试折；训练志愿者内另设验证组，每折跑 3 个种子。T1/T4/T7 使用 33 人池，T2/T3/T5/T6 使用 27 人池。旧 `metadata/recordings.csv` 的 242/40/55 固定列不是论文结果所用协议。

T1 中 SyncFuse 的 Macro-F1 为 0.440±0.063，CTR-GCN 为 0.434±0.099，二者差异不显著（p=0.849）；压力模态的匹配消融带来 +0.053（p=0.034）。T2 中 DailyActFormer 的 verb/noun/joint-action top-1 为 0.292/0.261/0.097。

## 已知加载问题

固定样本仓同时放入字段不同的动作标注和多模态 CSV。Hugging Face Dataset Viewer 在修订 `221e…` 报 `DatasetGenerationCastError`，因为它试图把 15 列标注和 9 列 EMG 表合并。复现时应按文件或配置分别读取；不要直接依赖默认 viewer 的单表推断。

来源核验日：上海时间 2026-12-02。
