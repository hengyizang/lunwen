# 2026-12-02 17:37（上海）AI × 机械增量

本批新增 **D53 MFGNet-Gear**，并把“新数据正式描述”和“旧但实际执行 AI 实验的论文”拆成 P50/P51 两条，避免把 2026 年论文日期误当成 AI 实验日期。

## 可核验结论

- 数据 DOI `10.7302/qrdj-n812` 的 DataCite 记录创建于 2026-04-24；作者 Hugging Face 网格镜像的固定 revision `0eaea5d…` 最后更新于 2026-05-17。IEEE Data Descriptions 的正式论文于 2026-11-03 上线。
- 完整数据为 12 种设计 × 4 种质量类 × 500 件 = 24,000 件；每件有 PLY 网格与 100,000 点、单位球归一化的 XYZ 点云。完整点云在 Deep Blue Data；作者镜像当前只保留约 11 GB 网格。
- 2024 年 PointNet++ 改造模型在子集上报告设计分类最高 100%、单一设计四类缺陷分类 85%，最佳采样间距 0.681 mm。2026 年数据描述论文明确说明，全 12×4 空间的系统 AI 评测仍未完成。
- 数据描述验证 24,000 个点云全部通过结构检查，23,990/24,000 个网格通过严格闭合检查；10 个失败网格全是 P0，小坑边界存在近零面积三角形或一条未闭边。OD 恢复 MAE 为 0.0067 mm。

## 本批实际提取与清洗

从作者 CC BY 4.0 镜像的固定 revision 下载 T20ID10 的 G0/P0/W0/R0 各一个原始二进制 PLY。`clean_mesh_subset.py` 解析 float32 毫米坐标与三角面，核对索引、有限值、重复顶点和边界；随后按源顶点序号等距抽取每类 64 点，形成 256 行代表性子集。

- `representative_vertices_256.csv`：可再分发的代表性顶点子集，保留源文件名、质量类、原顶点索引和毫米单位。
- `mesh_sample_audit.csv`：四个原始文件的字节数、SHA-256、顶点/面数、坐标范围和解析检查。
- `source_manifest.csv`：数据、论文和四个原始文件的固定来源、版本、大小、许可和校验和。
- `split_leakage_audit.csv`：模型评测必须处理的配对、多模态、设计族和合成到真实风险。
- `model_results.csv`：AI 实验与非 AI 数据质量指标分栏，防止把几何验证冒充模型分数。

原始 PLY 没有重复上传；它们可由 manifest 的固定 URL 和 SHA-256 逐字节复核。本目录再分发的是在 CC BY 4.0 下抽取的代表性坐标，归属 Ruo-Syuan Mei、Chenhui Shao / University of Michigan。

## 推荐划分

1. 同一 filename stem 的 PLY 与 TXT 必须进入同一分区，禁止把同一个合成零件的两种表示拆开。
2. 论文内可比结果可保留随机实例划分，但必须另报 leave-one-design-out 的缺陷识别；否则 85% 只说明单设计内识别。
3. 真实部署需要独立扫描仪/真实齿轮外测。合成随机留出不能替代 synthetic-to-real 验证。

官方入口：[Deep Blue Data](https://doi.org/10.7302/qrdj-n812) · [IEEE 正式描述](https://doi.org/10.1109/IEEEDATA.2026.3749527) · [实际 AI 实验](https://doi.org/10.1016/j.mfglet.2024.09.159) · [arXiv 全文](https://arxiv.org/abs/2607.16288)
