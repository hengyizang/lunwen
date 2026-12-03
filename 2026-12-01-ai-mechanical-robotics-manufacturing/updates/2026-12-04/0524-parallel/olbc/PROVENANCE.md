# OLBC 数据集合证据

- 官方集合：<https://zenodo.org/records/18377370>，DOI `10.5281/zenodo.18377370`。
- 数据作者：Sepehr Mousavi、Siddhartha Mishra、Laura De Lorenzis；首次公开 2026-01-26，18 个子记录均为 CC BY 4.0。
- `zenodo_collection_18377370.json` 是官方 API 元数据快照；`records_manifest.csv` 由集合的 18 个 `hasPart` DOI 逐一查询官方 API 后生成，列出每个 `train.nc`/`test.nc` 的字节数与 MD5。
- 18 个子记录共 36 个 NetCDF 文件、384,713,964,328 bytes。每个数据集含 8,448 个训练容器 realization 和 256 个独立 test realization；论文从训练容器再取 8,192/256 train/validation。
- 主体约 384.7 GB，未在本仓重复分发；本目录只保存可复核的官方元数据与完整文件清单。
- 配套论文：<https://proceedings.mlr.press/v306/mousavi26a.html>。RIGNO learned extension 在九个弹性/超弹性数据集上的平均测试误差从 30.6% 降至 11.0%。

实验单位是完整 PDE/FEM realization，不是节点。同一固定几何/材料内的测试是边界条件分布内泛化；跨几何结果含目标域微调，不应表述为纯 zero-shot。
