# 2026-12-04 04:28（上海）四方向并行增量

本轮由AI × 机械、机器人、机电一体化、智能制造四路独立检索，另设官方数据页扫描和独立审计；所有事实先由论文全文、出版方、作者或机构数据页确认，再用既有仓库核重。最终新增 **D145、P137–P138**，实质修正 **D12、D139**；核心索引现为 **138个数据集、138条研究记录**。

| 类型 | 条目 | 可核对实验与关键边界 |
| --- | --- | --- |
| 历史暂缓项升级 | D145/P138 旋转机电系统跨转速鲁棒性 | CORA v2上1,500个LightGBM/WDCNN/ResNet单元；P1电流+振动0.981，跨速温度0.603、振动0.105；随机segment 0.996–0.999明确是同acquisition泄漏 |
| 覆盖实质纠错 | D12/P137 ArmnetBench v0.1 | 从50条ring_insert先行示教升级为3,718个真实episode、12任务、7策略；核心榜只含3,118，完整元数据不能无歧义标出额外600 |
| 活跃版本修正 | D139 SimSure-100K | 公开/terms仓固定到`62e35f8…`/`305ab57…`；对象数不变，公开head树净增910,980 bytes；平台usedStorage与当前树分列 |

## 原始数据与代表性覆盖

- `rotating_electromechanical/`保存2,373,988-byte CC BY 4.0复现ZIP，包内1,552/1,552文件通过manifest；另有官方CORA README、四版本API文件表和从1,500个逐单元JSON清洗的结果表。几十GB原始信号保留CORA入口。
- `armnetbench/`保存两个固定RoboMeter Parquet的哈希、独立计数和28行去相机重复代表样本；约110.85GB LeRobot与6.81GB RoboMeter主体保留官方入口。
- `simsure_correction/`保存官方API/commit快照、revision差分、15对象清洗索引及9条CC BY 4.0归属清单；不复制混合许可3D主体。

## 划分、实验单位与泄漏结论

- 旋转机电系统P1以瞬态重复留出、P2以速度留出；随机稳态segment split把同一采集的近邻切片混入训练/测试，仅用于量化泄漏。论文固定v2.0，当前v3.0没有重新训练证据。
- ArmnetBench实验单位是episode而非三个camera rows；成功/次优按完成截断，失败由操作者停止，长度/尾帧可泄漏质量标签。每任务只在一个cell，不能外推跨硬件泛化。
- SimSure的API usedStorage包含历史LFS对象，不能当current head tree；论文与发布的对象/articulated统计仍不一致，精确850测试ID也未公开。

`candidate_review.csv`保留Crashtral、EmbodiVerse、CRAFT-AD等暂缓理由。机械与智能制造本轮没有满足全部门槛的新主条目，未以弱候选凑数。
