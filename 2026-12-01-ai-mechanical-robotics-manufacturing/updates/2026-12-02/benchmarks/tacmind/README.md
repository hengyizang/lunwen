# TacMind-Bench

Jiaxin Shi、Zibin Wu、Yichi Zhang、Jianghua Duan、Siyu Zhu、Weihao Yuan。数据采用 MIT 许可，许可原文见本目录。论文 v2 的表 2 按 CC BY 4.0 整理，保留作者报告的百分数与均值。[作者数据](https://huggingface.co/datasets/JiaxinShi/TacMind-Bench/tree/2178cf87f8992b7b659631078dbc22e6c4b95e54) · [论文及表 2](https://arxiv.org/html/2611.00455v2)

28 份公开任务清单各含 100 段示范。解压 `tacmind_2800_episode_manifest.csv.gz` 可获得每段的分片、种子、帧数、字节数和作者提供的 SHA-256。每项任务均保留原任务编号及其前导零。清洗时检查任务内种子唯一、数值为正及哈希格式，按任务求和得到 776,113 帧、180,621,237,679 字节。逐任务来源链接在 `tacmind_28_task_summary.csv`。HDF5 的字节数与哈希来自原始清单。
