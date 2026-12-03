# 官方来源与证据映射

本候选的选题与事实核验只使用出版方、作者/机构公开档案和论文；既有 GitHub 或本地清单未被用作候选来源。

## 1. 出版方论文页

- 论文：Jungwoo Lee, Jong-Deuk Lee, Young-Ho Choi, Goobong Chung, “Training-Free Inference-Budget Reduction in Flow-Matching Vision–Language–Action Models for Robot Manipulation: An Evaluation Against a Prespecified Task-Success Margin.”
- 出版方：[MDPI Robotics 15(11), 227](https://www.mdpi.com/2218-6581/15/11/227)
- DOI：[10.3390/robotics15110227](https://doi.org/10.3390/robotics15110227)
- 出版方标注首次发表：2026-11-04。
- 用于核验：模型/任务、三个 800-pair 主要比较、非劣界限、延迟/能耗定义、日期、Data Availability、补充实验和限制。

## 2. 作者/机构数据发布页

- 固定记录：[Zenodo record 23610014](https://zenodo.org/records/23610014)
- 数据 DOI：[10.5281/zenodo.23610014](https://doi.org/10.5281/zenodo.23610014)
- 固定文件：[smolvla-latency-knob-v1.2.0.tar.gz](https://zenodo.org/api/records/23610014/files/smolvla-latency-knob-v1.2.0.tar.gz/content)
- API 元数据：[Zenodo API record 23610014](https://zenodo.org/api/records/23610014)
- 用于核验：首次公开日、固定 DOI、文件名/字节数/平台 MD5、CC BY 4.0、作者机构和下载入口。

## 3. 包内官方元数据和数据

以下文件均从上述固定 Zenodo 压缩包中逐字提取：

- `raw/official/archive_zenodo_metadata.json`：内部 v1.2.0 元数据；838 LIBERO + 35 Meta-World；许可说明。
- `raw/official/README.md`、`CHANGELOG.md`：版本变更、目录覆盖、许可、未镜像外部资产。
- `raw/protocol/`：机器可读的共同主要协议、协议散列和文本说明。
- `raw/representative/preregistered_5pp_ni/`：完整 B1+B2 主要分析原始 cell 与状态审计日志。
- `raw/reports/`：配对/重用审计、选择状态重叠、E7 独立再确认、E14 参考设置结果。

`raw/zenodo_record_23610014.json` 是 2026-12-03 检索保存的官方 API 响应。官方压缩包本身未放进候选包，避免重复交付；其完整校验信息保存在 `source_manifest.csv`。

## 证据优先级

1. 日期、DOI、期刊卷期：出版方论文页和 Zenodo 固定记录。
2. 文件版本与内容计数：固定下载文件名 + 包内 `.zenodo.json` + 本地逐文件重算。
3. 实验结果：代表性 `eval_info.json` 的独立重算，并与论文表格交叉核对。
4. 泄漏/非独立风险：包内官方 post-hoc overlap 和 pairing audit 报告；不以作者的概括性结论替代审计数据。
