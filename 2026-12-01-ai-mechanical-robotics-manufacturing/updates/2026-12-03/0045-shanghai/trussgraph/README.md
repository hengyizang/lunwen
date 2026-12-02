# TrussGraph 数据与复现审计

## 来源与版本

- 论文 DOI：<https://doi.org/10.1038/s41597-026-08450-2>，online-first 2026-10-30。
- 当前数据 DOI：<https://doi.org/10.5281/zenodo.21841194>，publication date 2026-08-07，metadata updated 2026-11-05；Zenodo 未给语义版本号。
- 旧数据 DOI：<https://doi.org/10.5281/zenodo.18419272>，publication date 2026-01-29。当前与旧记录的五个 ZIP 均发生字节/MD5 变化，PKL 也从 imported_graphs_* 改为 imported_JSON_*，所以不能把两个 DOI 当成字节相同镜像。
- 当前许可：CC BY 4.0。创建者元数据为 Ioannis Mirtsopoulos（ETH Zürich，ORCID 0000-0002-3726-8807）。

## 全量规模与实下载

当前记录共有 11 文件、15,314,009,847 bytes。论文列出 917,098 个 JSON：Pratt 175,388、Howe 178,230、K-Truss 100,234、Warren 349,994、Fink 113,252。本批实际下载 Fink.zip 291,356,304 bytes：官方与实测 MD5 均为 f80e4cbf724d8a38c69f3632d85bacf5，实测 SHA-256 为 52700f78a7332b9e14a1412059a39ce5f72c6d0ea031edfb4c111ba7c805d1e4。归档含 113,252 个 JSON 和 31 个目录项；7/9/11 panels 分别为 40,811/37,774/34,667，与论文合计完全一致。

## 代表子集与清洗

representative_json/ 每个 Fink panel 数（7、9、11）与每个 LHS seed（7、143、262、389、409、574、617、795、891、999）选取最小的实际存在 graph_id，共 30 个未经数值改写的原始 JSON。筛选后编号存在空洞，因此并非所有配置都从 graph 0 开始。

analyze_trussgraph_subset.js 重跑后检查：JSON 可解析；路径与 panels/seed/graph_id 一致；所有数值有限；边端点存在；图连通；外力三轴求和接近零。30/30 通过，无异常；最大平衡残差 2.220446049250313e-16。逐文件字段、规模和 SHA-256 在 representative_manifest.csv。

## AI 证据与复现边界

论文确实在 TrussGraph 上运行三类模型：4 层 GINE 节点位移回归、MPNN 杆件轴力回归、由预测轴力读取图级静力作用。结果见 model_results.csv。

但论文没有披露测试集大小、训练/验证/测试比例、按图还是按 seed/配置分组，也没有列出 epoch、batch size、optimizer 和训练随机种子。数据生成在每个 typology/panel/seed 配置先产生 5,000 个 LHS 参数向量，再过滤无效几何；若同一个 seed/配置内随机拆分，测试只代表同生成分布插值。建议至少报告 leave-one-seed-out，并增加 leave-one-typology-out 或跨 panel 外推。

JSON 的 Units 字段使用 N、m、N/m² 等形式，但论文明确说明存储的位移、轴力、应力/质量等是名义参数下的无量纲或归一响应系数，需按实际载荷、E、A、屈服强度和密度缩放。Mass、Ux/Uz、axial_f 不能直接当作真实构件工程值。
