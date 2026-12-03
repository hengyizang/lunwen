# TANGO v1.0 固定包抽取

- 官方记录：<https://zenodo.org/records/23634159>
- DOI：`10.5281/zenodo.23634159`
- 固定文件：`TANGO_release.zip`，579,205,593 bytes，Zenodo MD5 `21c690dae310f9f9f2c4edfdf4afd5bb`
- 发布：2026-10-25，version 1.0。
- 归属：Arman Moussavi、Ahmet Yildirim、Sinan Keten / Northwestern University。
- 许可：`data/` 与 `models/` 为 CC BY 4.0，代码 MIT；许可原文随本目录保存。

本批通过官方文件端点的 HTTP Range 读取 ZIP 中央目录，并从固定归档实际抽取 `production_split.json`、production 模型配置、测试指标、README 与两份许可；没有使用 GitHub 作为事实来源。

`production_split.json` 精确包含 1,400 train、200 validation、400 test 个唯一 topology ID，三集合零重叠。公开包另有 20,000 个 topology-only 候选与 21 条 MD 验证曲线。OpenReview 论文的 3,200 网络实验属于另一快照，详见主清单。
