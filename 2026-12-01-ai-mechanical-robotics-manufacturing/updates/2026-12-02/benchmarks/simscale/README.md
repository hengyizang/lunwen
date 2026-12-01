# SimScale 双臂仿真示范

Tianyuan Dai 等人发布的仿真示范在真机上测试策略迁移。为方便抽样查看，每个双臂任务取第一个完整的 mimic 源批次，每批 100 段；300 段共 229,774 帧，采样率 30 Hz。逐条索引含帧数、指令、固定版本 Parquet 下载地址、上游字节数与上游 SHA-256，总计 31,673,202 个 Parquet 字节。帧数已与各批次总数核对。动作和状态共 84 组分维统计，按作者 stats.json 转录，未从底层轨迹重新估计。数据卡标记 MIT。[固定版本原始数据](https://huggingface.co/datasets/simscale-agentic/simscale-datasets/tree/bd9765db21cf2df24a6224b7ef6d23ff278fd7d3/tasks_data) · [论文及真机实验](https://arxiv.org/abs/2611.41502v1)
