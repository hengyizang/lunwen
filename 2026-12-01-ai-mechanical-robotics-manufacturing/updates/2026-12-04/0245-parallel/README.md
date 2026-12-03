# 2026-12-04 02:45（上海）四方向并行增量

本轮由 AI × 机械、机器人、机电一体化、智能制造四路独立检索，另设官方数据页扫描和结果复核。候选只由论文全文、出版方、作者或机构数据页发现；既有仓库只用于核重和交付。最终新增 **D142–D144、P134–P136**，并修正 **D141**；核心索引现为 **137 个数据集、136 条研究记录**。

| 类型 | 条目 | 可核对实验与关键边界 |
| --- | --- | --- |
| 新发数据/论文 | D142/P134 C-PHAST | 6条Spot记录；功率RMSE 10.96 W、20秒功误差64.5 J；5 folds×2 seeds×5 models。82个候选重叠，4,152个比较不独立 |
| 历史漏收、部分公开 | D143/P135 FactoryNet v4/v5 | 56,591主episodes中14,847 real已final，41,744 synthetic为论文范围且官方当前快照未完整上传；voraus MLP AUROC 94.8±0.3，未校准sim→real区间均含0.5 |
| 历史漏收、方法学降级 | D144/P136 Fracture-Bench | 两个JHU旧数据集共5,000 simulations，五类代理模型；没有validation且用test MSE停止/选checkpoint，结果不是无偏泛化估计 |
| 版本修正 | D141 EgoSteer | 固定main更新至`8e436e…`、9,284 files/1,543,371,247,192 API bytes；3,001,216 episodes和974,544,367 frames不变 |

## 原始数据与代表性覆盖

- `cphast/` 保存固定提交的1,461文件官方SHA-256清单、`splits.json`、一条2,232×15实机电池Parquet和去标识50行代表表；原始数据许可为 Apache-2.0。
- `factorynet/` 保存作者HF固定提交的API、数据卡、viewer规模和文件库存。逐子集许可不同，且论文v5 synthetic还未全部进入当前快照，因此不复制主体。
- `fracture_bench/` 保存JHU Dataset 2的8,988-byte脚本ZIP，机构Software Description标MIT、数据页标CC BY 4.0；MD5与SHA-256均已核验。几十GB模拟主体保留官方入口。
- `egosteer_correction/` 只保存官方API和八配置元数据；数据无统一许可且超过1.5TB API存储，不再分发。

## 划分、实验单位与泄漏结论

- C-PHAST的Spot动力学是leave-one-recording-out，但同一记录内重叠候选和复用菜单使4,152个比较高度相关；Spot回放还用到记录到的未来区间body wrench/arm motion。
- FactoryNet的voraus实验采用官方episode split；整个56,591条语料没有统一冻结split。真实fault仅单session A/B episode halves，program、source、day和speed都可能是标签代理。
- Fracture-Bench虽有固定900/100划分，论文却没有validation，并用test误差控制训练停止和选最优checkpoint；D2四种夹杂配置又同时出现在train/test。
- EgoSteer本轮是上传完成度修正，不是新增语义数据。随机episode划分仍会泄漏同一`source_media`，应按来源和源媒体成组。

运行 `python validate_batch.py` 检查ID、核心行数、固定规模和代表工件哈希；运行 `python make_checksums.py` 更新本批及核心清单校验和。
