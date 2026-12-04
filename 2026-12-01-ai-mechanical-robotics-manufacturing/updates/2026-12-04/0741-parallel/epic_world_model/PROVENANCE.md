# EpicWorldModel数据与权重发布

- 论文：<https://arxiv.org/abs/2610.05996>，v1首次公开`2026-10-05T08:49:27Z`；NeurIPS 2026。不要把12月数据发布时间当论文时间。
- 数据：<https://huggingface.co/datasets/pci-lab/epic-world-model>，固定`6dc8bc8368ab64e522767165dc67fe9234e26e68`，创建`2026-12-03T21:26:58Z`，Apache-2.0。
- 权重：<https://huggingface.co/pci-lab/epic-world-model>，固定`300b5a283bafea035b99b7d10bb038bf8b68c7c3`，创建`2026-12-03T13:16:12Z`，Apache-2.0；12个权重对应六任务×FM/iMF。
- 数据仓七个HDF5合计59,400 episodes、5,249,853 steps、17,084,850,384 bytes。只含PointMaze、CarRacing、LabMaze；AntMaze/Scene和RoboCasa原始训练数据需从各自官方源另取。
- 公开拆分：PointMaze 2,000/200 episodes；CarRacing 2,000/100；LabMaze 50,000 train、5,000 held-out training-distribution、100 default-maze eval。
- 本批实际提取完整的1,103,804-byte LabMaze eval HDF5（100 episodes/775 steps），并核对上游LFS SHA-256。
- 论文选择beta/NFE的场景与训练和测试场景不重叠，但公开数据卡没有给PointMaze/CarRacing精确scene/seed manifest。RoboCasa属于同场景族不同seed评估，不应表述成严格layout-level OOD。
