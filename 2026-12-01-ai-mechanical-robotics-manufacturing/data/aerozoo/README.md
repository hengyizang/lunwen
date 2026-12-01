# AeroZoo v1.3 · CFD 案例表

[Peter Sharpe、Carmelo Gonzales、Corey Adams、Mohammadmehdi Ataei 与 Sanjay Choudhry，NVIDIA](https://arxiv.org/abs/2611.17152v2)。数据按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 提供。部分上游几何使用 Apache-2.0，见[发布方说明](https://huggingface.co/datasets/nvidia/AeroZoo/blob/fea76ae5250207202d9ed348c7fc4e3a06adf515/NOTICE)。

`benchmark_cases.csv` 用 `case_id` 将案例设计与求解结果一对一连接。设计表有 4,362 行，去掉 2 项标为 `mascots` 的展示用设计，剩余 4,360 条全部匹配发布清单。求解结果为 3,815 个完成、208 个失败、337 个超时。完成样本中 2,816 个时均稳定、999 个时均不稳定。

雷诺数列为无量纲区间的上下限，不能解释为逐案例的精确雷诺数。545 条未成功的案例缺少时均质量值，保留空值。1,217 个常规设计的边界 profile 为空，保留发布方写法。几何哈希可用于防止同一几何跨训练和测试。该表支持研究工况覆盖及求解成功偏差；流场张量须从作者数据集按案例获取。

原始资料锁定至 `fea76ae5250207202d9ed348c7fc4e3a06adf515`。[案例设计](https://huggingface.co/datasets/nvidia/AeroZoo/raw/fea76ae5250207202d9ed348c7fc4e3a06adf515/splits/cases.json) · [v1.3 发布与状态](https://huggingface.co/datasets/nvidia/AeroZoo/raw/fea76ae5250207202d9ed348c7fc4e3a06adf515/release-v1.3.json)

用 Python 3 运行 `python rebuild.py` 可重建同名 CSV。
