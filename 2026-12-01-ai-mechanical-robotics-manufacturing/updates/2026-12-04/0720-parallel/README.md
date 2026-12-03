# 2026-12-04 07:20（上海）并行增量

本批由机械、机器人、机电一体化、智能制造、数据平台扫描和独立审计六路并行完成，主智能体最终核重和合并。GitHub/本地资料只用于核重和交付；候选事实均来自论文全文、出版方、作者项目页或机构数据页。

## 实质更新

| 类型 | 条目 | 结论 |
|---|---|---|
| 历史漏收 | D158/P152 HABIT | 10,563个真实有人共域双臂episode、164.19小时；π0.5/GR00T N1.6六任务真机实验、OOD人体变化与匿名化复核。保存固定revision的全部sample metadata和一条episode的50行等距代表子集 |
| 旧数据＋新论文 | D159/P153 RoboArena | 2026-07 MIT真实机器人快照配2026-12-01四VLM评审论文；固定公开树3,883 sessions，与论文3,884/3,879分析口径分开 |
| 纠错 | D88/P79 Bi3 | 正式题名不是“Bidirectional Influence”；补IEEE DOI `10.1109/ICRA57385.2026.11695969`，首发日仍为arXiv 2026-05-07 |

## 数据边界

- HABIT完整仓约250GB且无门禁。本批只再分发CC BY 4.0的官方README、sample metadata和一条episode的50行等距代表CSV；完整Parquet与视频不重复镜像。sample固定元数据是60个episode、58个唯一高层instruction，不能把instruction字符串数直接当60个场景ID。
- RoboArena完整快照21,676,174,280 bytes。代表session原metadata含evaluator邮箱，本批没有保留该字段，并在清洗文件内明确记录删除；其余全局metadata和README按MIT保留。
- 两项都不是传统独立train/val/test。HABIT full只有train；RoboArena论文的1000/250随机评审子集缺seed/清单，且榜单prior使用同一批人票。具体泄漏与漂移风险已写入核心表。

## 暂缓

- EmbodiVerse：HF仍为`license=other`且没有数据授权正文，当前main还是未发布的98-task修正版。
- AerialDojo-200K：MIT标签与“禁止修改/再上传”附加条款冲突，OOD test需联系作者。
- PhysVideo、Frontiers维护RL、FePt主动学习、天线代理、ActiveBench/AfterMath：原始数据入口、固定版本、许可或公开实验产物至少一项不足。

运行 `python validate_batch.py` 校验核心ID、CSV结构、代表原件哈希、PII清洗和纠错结果。`SHA256SUMS` 覆盖本批除自身外全部文件。
