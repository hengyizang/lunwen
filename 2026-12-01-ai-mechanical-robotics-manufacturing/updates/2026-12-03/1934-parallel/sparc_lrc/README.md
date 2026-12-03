# 候选增量：SPARC / ICRA 2026 LRC Arena Dataset

## 收录建议

建议作为 **AI × 机器人** 的新增候选，但必须把旧数据、仓库上线和新论文分开：Zenodo 元数据声明数据出版日为 2026-09-27，固定记录实际创建于 2026-10-13；SPARC 论文 arXiv v1 于 2026-11-11 上线。论文不是在数据上训练新模型，而是报告生成这些竞赛传感器记录的实体自主导航系统与正式赛场成绩。

该条满足“实际 AI 实验”门槛：实体 Unitree A2 Pro 使用 SuperOdom/SuperLoc 状态估计、RB-TRG 地形风险图和 A* 路径搜索，在平坦赛道自主导航成功率 100%、平均往返约 3 分钟；倾斜配置完成 7/10，平均约 4–5 分钟，Rotating Ramps 未成功。它不满足受控算法比较门槛：无基线、消融、置信区间或逐 trial 成绩表，低层 locomotion controller 仍为专有接口。

## 数据身份、规模与许可

- 数据 DOI：`10.5281/zenodo.23002951`；固定 record 23002951，版本序号 1，无显式 version 字符串。
- 数据时间：depositor `publication_date=2026-09-27`；Zenodo `created=2026-10-13T20:00:40Z`，二者分列。
- 许可：CC BY 4.0。
- 三个官方 ZIP 共 **5,169,464,756 bytes**，平台 MD5 均保留：
  - `lrc1.zip`：2,353,042,433 bytes；解压 ROS2 DB3 13,440,671,744 bytes。
  - `lrc2.zip`：2,578,911,346 bytes；解压 ROS2 DB3 14,701,338,624 bytes。
  - `poindcloudofLRC2026arena.zip`：237,510,977 bytes；三个 PCD 合计 262,971,982 bytes。
- `lrc1`：392.2597 s、1,083,238 messages；`lrc2`：428.9604 s、1,184,864 messages。两条序列合计 2,268,102 messages，但只能算两次竞赛运行，不能把每条消息当作独立实验。
- 论文另列 2026 RoboCup A2-W 数据 DOI `10.21227/e01k-mf43`；本条只收 Zenodo 的 ICRA LRC 数据，不把两个不同平台/仓库合并计数。

## 实际提取与验证

`audit_sparc.py` 只通过官方 HTTP Range 解析多 GB ZIP 的中央目录，不下载完整 DB3：

- 从两个大 ZIP 原样提取完整 `metadata.yaml`，逐文件 CRC32 通过；其中公开 topic 计数、时长和消息总数。
- 解析 ZIP64 extra fields，得到超过 4 GiB 的真实 DB3 解压大小，避免把 `0xffffffff` 占位值误当规模。
- 从 `day3_lanes123.pcd` 的官方压缩流提取前 100 个完整二进制点，重写 WIDTH/POINTS 为 100，形成合法 CC BY 代表子集；源 PCD 共 6,087,452 点，每点 x/y/z/rgb 四个 float32、16 bytes。
- `derived/zip_inventory.csv`、`audit_summary.json` 和 `source_manifest.csv` 记录来源、规模、CRC/MD5/SHA-256。

## 划分、泄漏和复现边界

1. 数据仅有两条赛道序列，没有官方 train/validation/test，也没有私有留出。
2. 两条记录来自同一机器人、同一天、同一赛场和相邻时间；不能当作跨平台、跨日或跨场地泛化。
3. 发布方明确没有连续外部 ground-truth trajectory。三张手持扫描 PCD 是地图级参考，不是时间同步位姿真值。
4. 论文的平坦/倾斜成绩来自正式比赛，但没有说明两个公开 bag 分别对应哪一个成功/失败 trial；公开数据不能独立重算 100% 和 7/10。
5. 状态估计、规划和低层控制是组合系统；成绩不能单独归因于 RB-TRG、SuperLoc 或某个 AI 模块。
6. 平坦与倾斜不是随机同分布留出；配置难度、路线和竞赛阶段同时改变。10 次倾斜 trial 也不足以支持精细显著性结论。

## 复现

```bash
python audit_sparc.py
sha256sum -c SHA256SUMS
```

脚本复核公开 archive bytes、ZIP64 成员大小、metadata CRC、代表 PCD 结构和本包哈希；不声称无需完整 ROS2 环境即可重放多 GB bag 或复现论文竞赛成绩。
