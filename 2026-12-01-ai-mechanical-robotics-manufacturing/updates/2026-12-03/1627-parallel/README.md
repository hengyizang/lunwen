# 2026-12-03 16:27（上海）四方向并行增量与 UMFDD 实质补证

本批把既有候选 **D28/UMFDD** 正式提升到核心清单，新增 **D99–D102** 四个数据集条目和 **P90–P92** 三条论文记录，并对 P22 的首次公开日和数据绑定做实质修正。机械、机器人、机电一体化、智能制造、跨域扫网和独立复核并行推进；现有 GitHub/本地资料仅用于末尾核重与交付。

## 纳入与修正

| 方向 | 条目 | 实际 AI 证据 | 关键边界 |
|---|---|---|---|
| 机械 | D99/P90 Indentation ISE | 7模型、39设置×5种子；完整第四钢346条材料级外测 | 内部703/79共享全部21个材料×载荷组；只有3个训练钢目标且无原始载荷—位移曲线 |
| 机器人 | D100/P91 BiDex‑100 | 7个VLA、106任务、每模型10,600次rollout | OOD只是同任务域变换；公开演示仅train split且全部为MuJoCo仿真 |
| 机电一体化 | D101/P92 RoboBuilder | 4种编码智能体、16,427次论文仿真、135个实体build | 每设计只build一次且只制造sim-pass；模型与harness混杂，论文/HF规模不同 |
| 智能制造 | D102 SimReadyBench | 13配置在NV100上形成4,100个final slots，含formal/visual/kinematic评分 | 无private holdout、0实体制造；参考资产公开且许可分层，formal近饱和不等于完整重建 |
| 机电一体化修正 | D28/P22 UMFDD | UNSE+CDCA+MSM，文件级70/15/15、5种子 | 论文实验为D28的812文件+KAGB 32文件；七来源均进train/test，97.60%不是纯D28或未知来源结果 |

## 数据和版本处理

- D99 完整交付373,175-byte官方ZIP、全部CC BY 4.0表格/MIT代码、固定703/79 manifest和独立烟测。论文评分集合为1,163次压痕；发布包唯一物理路径为1,180条，二者没有混写。
- D100 全量约209 GB不镜像；交付一条完整1,067,268-byte原始Parquet轨迹（828×18、33.08秒）及106任务统计。两套LeRobot布局按同一8,080轨迹计一次。
- D101 全量约128 GB不镜像；交付固定HF元数据、官方榜单、论文/HF规模冲突表和一个值完整的CC BY 4.0代表设计JSON。
- D102 的48 GB仓库与NVIDIA源资产不镜像；交付官方元数据、榜单、两层许可证、13行汇总和去图像代表结果。10-20首发、11-18数据更新与12-03项目页更新分别记录。
- D28 的8.65 GB聚合ZIP只做ZIP64中央目录和Range解码审计，不重分发第三方信号原值；v1/v2原始文件字节相同，v2只新增论文关联元数据。

## 暂缓项

- 2026-12-02 *Agentic Paper* 有30-run LLM实验，但固定Zenodo只含四行toy数据，缺论文使用的1,000点数据、30次生成和judge工件。
- LSTM–TOPSIS维护论文有五种子和三域实验，但Zenodo重训包与版本论文在划分、特征、校准、参数量和结果上不一致，NASA C‑MAPSS原数据许可仍未明确。
- SafeCasa、DexEmpla、Robo‑EMG及精密装配版RoboBuilder因原始数据未实际公开或仍写coming soon而暂缓。

机器可读新增见 [datasets_added.csv](datasets_added.csv)、[papers_added.csv](papers_added.csv)，核心修正见 [corrections.csv](corrections.csv)，全部决定见 [candidate_review.csv](candidate_review.csv)。
