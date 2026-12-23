# Vibro-Sense 一手来源登记

审计日期：2026-12-23（Asia/Shanghai）

1. arXiv 原始记录与论文全文（首次提交日期、实验规模、AST架构、实验表格、声明）：https://arxiv.org/abs/2601.20555
   - v1 首次提交：2026-01-28。
   - v2 版本历史：2026-11-28（以 arXiv 版本历史为准）。
   - DOI：10.48550/arXiv.2601.20555。
2. 作者论文主页（当前期刊状态、DOI、公开资源入口、99.0% detection摘要）：https://wzaielamri.github.io/publication/vibrosense
   - 期刊：Robotics and Autonomous Systems。
   - DOI：10.1016/j.robot.2026.105871。
   - 作者主页列 vol. 208, 105871, 2027，并显示 Full Paper Open Access · CC BY 4.0；页面另标 November 2026。没有把2027年2月卷期误作首次公开日期。
3. 作者项目主页：https://wzaielamri.github.io/projects/vibrosense/
4. 官方 Hugging Face 数据集卡：https://huggingface.co/datasets/wzaielamri/vibrosense
   - 当前页面标注 MIT。
   - 页面总文件体积 1.46 TB。
   - 数据卡说明 WebDataset、localisation / quickdraw / quickdraw_testset / objects 四类目录，数据以 processed form 提供。
   - 当前 Dataset Viewer 报 RowsPostProcessingError；未将 Viewer 故障误报为数据不可下载。
   - 数据页未给出不可变语义版本号/完整文件 manifest。
5. 官方代码仓库：https://github.com/wzaielamri/vibrosense
   - 当前 README 列出 AST/ResNet/ViT 模型、Hydra 配置、定位/材料/Quickdraw/noise separation 模块、训练入口和环境配置。
   - README 页面 Last Updated 29.04.2026；不能将 README 时间误作论文/数据集发布日期。
6. arXiv PDF v2 版本历史辅助索引：https://zga-arxiv.unionpdf.com/abs/2601.20555
   - 该站为辅助索引，不替代 arXiv 原始版本记录。
7. 期刊 DOI：https://doi.org/10.1016/j.robot.2026.105871
   - 当前作者主页给出的正式期刊 DOI；本轮未将2027年2月卷期当作在线首发日期。

## 版本与权利边界

- 论文首次公开时间与后续 v2 时间分开记录；期刊卷期时间另列。
- 数据许可采用 HF 数据卡的 MIT 声明；论文 CC BY 4.0 不覆盖数据。
- 当前 main 分支为可变数据引用；README commit a4f65fc 仅是可见 README 提交，不是全数据集不可变快照。
- 没有下载任何数据文件，因此没有文件级哈希、解压清单或镜像覆盖声明。
