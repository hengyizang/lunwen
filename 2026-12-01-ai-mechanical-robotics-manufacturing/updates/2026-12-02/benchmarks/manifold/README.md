# 换热集管几何泛化验证

Yasin Nehir、Nehir Tokgöz、Ceyhun Yılmaz 和 Hüseyin Kahraman 于 2026 年 11 月 18 日发布 v1。开发集含 12 种几何与三种入口质量流量的 36 项 CFD 模拟。另有六个用于前瞻确认的模拟，集管直径为 19.5 和 20.5 mm，各三个流量。

- `prospective_cfd_cases.csv` 的前七列逐项取自作者确认脚本，为新几何的流量与压降仿真结果。三个新增列用相同定义复算：三出口相对等分流量的最大绝对偏差、三出口流量的总体变异系数、流出减流入再除入口流量的相对误差。后两项保留符号或量纲关系，比例均为小数。
- `development_baselines.csv` 转录作者冻结预测清单上的两个开发集 LOGO 模型结果，LOGO 按几何逐组留出。该表给出的误差只对应 36 个开发样本。六例前瞻验证的冻结模型预测值保存在作者 ZIP 文件中。

本次清洗保留作者六个原工况并补算三项指标，采用与原数据相同的 CC BY 4.0 许可。

[数据源](https://doi.org/10.17632/ckxxmj37v3.1) · [原始冻结清单](https://data.mendeley.com/public-files/datasets/ckxxmj37v3/files/bef67d96-7ca8-4724-a6c3-622efab7aacd/file_viewed) · [确认脚本与模拟记录](https://data.mendeley.com/public-files/datasets/ckxxmj37v3/files/3f4e3a64-8a92-4ce1-9f39-c16591656228/file_viewed) · [许可](https://creativecommons.org/licenses/by/4.0/)
