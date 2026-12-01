# TOPCon 电池发射极工艺仿真与代理模型

数据来自 Chenhui Zhang，2026 年 11 月 16 日公开的 Mendeley Data v1。工艺配方由 TCAD 计算，效率为仿真目标值。公开模型为 AutoGluon TabularPredictor。

- `topcon_testset_260.csv` 保存作者全部 260 个配方、27 个原字段，含工艺参数、仿真输出以及四列作者预测。保留原数值精度，清除了网页文本提取附加的行尾空白，统一为 UTF-8 CSV。核对过下载和预览端点的表格，规范化后逐行一致。260 个配方标识唯一，25 个数值列均完整且有限，未删除行。
- `topcon_grouped_errors.csv` 从上表逐配方重新计算 MAE、RMSE 与预测减去 TCAD 的平均差。各指标单位均为效率百分点。ALL 是完整测试集，A、B、S、T 是作者的原始分组。模型训练未在这次清洗中重跑。

来源与许可：Chenhui Zhang（2026），Mendeley Data v1，CC BY-SA 4.0。上述清洗表与复算表按同一许可发布。

[数据 DOI](https://doi.org/10.17632/4kftnjc57s.1) · [原始 CSV](https://data.mendeley.com/public-files/datasets/4kftnjc57s/files/1ccb6a35-1730-4047-b95a-7f99e18b81a9/file_downloaded) · [论文](https://doi.org/10.1039/D6EE06674G) · [许可](https://creativecommons.org/licenses/by-sa/4.0/)

发布方 API 所列原始 CSV 大小为 68,355 字节，SHA-256 为 `5ac6510d0dbe1e35b07f22a141e2e6f658928e4438162e961958094f3bfd187f`。清洗后的文件哈希见项目清单。
