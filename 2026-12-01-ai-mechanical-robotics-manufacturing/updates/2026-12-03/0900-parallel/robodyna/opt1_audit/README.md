# hit_target/opt1 的同帧动作与状态

固定版 hit_target/opt1 的 50 个示教回合共 7,224 帧。逐文件验证上游 SHA-256 后，按相同行和 14 维轴序比较，7,224/7,224 帧的 observation.state 与 action 完全一致，逐标量相等 101,136/101,136 对。 若将同帧状态直接作为输入、同帧动作作为监督标签，此配置中的复制基线可由该相等关系直接解释。闭环仿真成功率、其他任务配置和其他数据格式须分别核验。

每个回合的训练标签和状态向量使用存储的浮点值逐项比较，不做四舍五入、时间移动或近似匹配。检查每个源文件的 LFS SHA-256、字节数、回合编号、连续帧索引、向量长度和发布方记录的回合长度。采样单位为一次完整专家示教，50 个回合均属于同一任务条件。数据归属 RoboDyna 团队；重新打包的 Parquet 与上游字节一致，许可为 [Apache-2.0](../LICENSE-Apache-2.0.txt)。

[完整 50 个 Parquet](hit_target_opt1_trajectories.zip) · [逐回合计数及哈希](per_episode.csv) · [上游固定版树清单](upstream_tree.json) · [三份官方元数据](../raw_meta/source_manifest.csv)

在安装 DuckDB 的 Python 环境中运行 `python check_trajectories.py` 即可从本目录 ZIP 重算。实测 DuckDB 2.0.1。若单独使用脚本，请同时保留固定版树清单和上层 raw_meta；缺少 ZIP 时，脚本从固定 revision 取回源文件并验证。
