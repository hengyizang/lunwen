# 2026-12-04 01:33（上海）四方向并行增量

本轮由 AI × 机械、机器人、机电一体化、智能制造四路检索，另设官方数据发布扫描与独立结果复核；候选只从论文全文、出版方、作者项目页和机构数据页发现，既有仓库仅用于 DOI、标题、版本和已交付标识核重。最终新增 **D139–D141、P128–P133**，并实质修正 **D02/P01**；核心索引现为 **134 个数据集、133 条研究记录**。

| 类型 | 条目 | 实验、版本与边界 |
| --- | --- | --- |
| 新发数据/论文 | D139/P129 SimSure-100K | 200资产行为F1 92%；850对象图生3D joint accuracy 19%；三项机器人任务成功45/18/11%。论文104,904/26,076与发布106,687/24,652分列 |
| 新论文 | P128 AeroPartBench | 双CFD基准九模型；轮压RMSE比全车高21–79%，净阻力只保留4.3–17.3%的cellwise绝对误差；公开数据覆盖/许可冲突，故P-only |
| 历史漏收 | D140/P130 3D-ADAM | 217实体工件、14,120扫描；2D/3D/RGB+3D异常检测。保留CC BY-NC-SA代表RGB/XYZ/mask，但prepared验证目录需part-instance manifest澄清 |
| 新审计论文 | P131 Hidden Adapter | 约19,700模型；整份target test统计量是Level-3 transductive访问，换source统计量后FD四种UDA平均macro-F1下降14.8点；26/26表复算一致 |
| 新机械论文 | P132 本构模型统计蒸馏 | 五类合成本构、90 runs；E/VE/EVP 10/10、VEEP 9/10结构恢复，但VEVP部分参数覆盖仅22%/54%；随批保留GPL生成器和seed42015输出 |
| 数据实质更新 | D141/P133 EgoSteer | 固定01:35移动main：3,001,216 episodes、974,544,367 frames、8源/约9023.56h；论文12源/9606h不可由当前公开包完整复建 |
| 实质修正 | D02/P01 RoboFailAtlas | 冻结revision替代上传进度提交；val/test只从RoboTwin同任务池预留，RoboDojo全部train，撤回任务/平台迁移表述；三种规模口径分离 |

## 原始数据与代表性覆盖

- `3d_adam/` 含固定 prepared revision 中同一 `test/bulge` 样本的 RGB、XYZ 和缺陷 mask；许可为 CC BY-NC-SA 4.0，来源、归属、固定提交、字节数和 SHA-256 见其 README。
- `hidden_adapter/` 含 Zenodo v1.0.0 的 2,958,939-byte CC BY 4.0 结果/代码 ZIP；它不含 Paderborn 原始信号。本轮已实际复跑 `reproduce_tables.py` 与 `check_against_expected.py`，26/26 表匹配。
- `constitutive_distillation/` 含 Zenodo v1.0.0 的 405,077-byte GPL-3.0 生成器，以及用论文代表 observation seed 42015 生成的9条曲线、manifest和图；这是本轮派生输出，不冒充作者归档结果。
- `simsure/` 只保留公开 `index.parquet` 的聚合审计和 SHA-256；对象许可逐项不同，terms仓另需接受ShapeNet/3D-FUTURE条款，因此不镜像269GB主体。
- `egosteer/` 只保留固定提交的8源库存表；964.6GB主体逐来源许可不同，部分仅含标签/源帧索引，不再分发。

## 划分、泄漏与可复现结论

- SimSure论文的22,127/850对象ID清单未随发布索引给出；`train`只是存储split。作者删除了与测试Chamfer距离小于0.015的4,460个训练对象，但跨来源近重复、视觉上游恢复和预训练权重仍是风险。
- 3D-ADAM论文称按物理工件阻断多视角泄漏；当前prepared树中`validation/good`与ground-truth布局却无法透明复建论文60:40缺陷工件划分，故没有把目录名当作完整标签证据。
- EgoSteer的8个config均只有`train`；必须按源数据集和`source_media`分组。3K/6K/9.6K实验还同时改变steps、GPU和global batch，不是纯数据量消融。
- AeroPartBench继续研究复用了已检查的1,400辆DrivAerStar测试车；wheel-guidance权重固定后在DrivAerML测试才属于外部迁移证据。
- RoboFailAtlas的full 118,354/3,000/3,000是同RoboTwin任务池轨迹留出；structured 29,500是细标子集，history/single各464,857行是评分行，不得加成新轨迹。

运行 `python validate_batch.py` 核对ID、核心行数、固定规模、代表样本和派生manifest；运行 `python make_checksums.py` 刷新本批 `SHA256SUMS`。

