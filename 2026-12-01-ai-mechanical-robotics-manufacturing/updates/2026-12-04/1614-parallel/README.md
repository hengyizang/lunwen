# 2026-12-04 16:14（上海）并行增量

本轮由机械、机器人、机电一体化、智能制造、数据发布审计和交叉复核六个独立任务并行发现；GitHub/本地资料仅用于核重与交付。主流程重新核对官方全文、出版元数据、Zenodo/Mendeley/Hugging Face固定入口。

## 主清单变化

| ID | 方向 | 变化 | 关键边界 |
|---|---|---|---|
| D206/P195 | 机械 | 多材料3×3×3体素逆向设计 | 论文称8,000 unique；公开CSV仅6,839行/6,759 unique，发布脚本只训练前1,000且缺test.csv/权重 |
| D207/P196 | 机器人 | RoboWild 38场景、341 task instances | 独立setup为239；每模型设置每task只跑一次，无CI；仅仿真 |
| D208/P197 | 机器人 | DexSuite 4,700成功episodes | 3新seed×50复评；机器生成数据只留成功rollout，存在选择偏差 |
| D209/P198 + P88补链 | 机电 | Gearbox v1与两篇2026实验 | v1/v2严格分开；CGSA raw-level split较安全，但98.44%重叠窗；异常检测健康record被重复使用 |
| D210/P199 | 机电/机器人触觉 | 2,400条日期隔离人工感知实验 | 日期隔离但device跨fold；另有150+90条独立条件测试 |
| P200→D53 | 智能制造 | MFGNet-Gear闭环激光检查补证 | 2027是会议期次；50次test inspection/类约为25个独立mesh×2角度 |

核心现为203个数据集和200条研究记录。

## 实际保存与校验

- D206：完整2.0 MB CSV和13.8 kB作者脚本；另生成200行去重覆盖子集。平台MD5均通过。
- D207：固定HF元数据、README、LICENSE、NOTICE；不镜像18.5 GB及第三方USD资产。官方PDF只记录核验SHA，不入Git。
- D208：38仓库组织快照与一个固定代表meta；官方基准的4,700条只对应文档列出的34个发布仓库。
- D209：6.89 GB v1及6.44 GB v2只保留官方入口与版本元数据。
- D210：完整6.8 MB原始ZIP、官方README和64 kB代码快照；原始ZIP内2,563 entries（2,550 files）。
- D53：沿用此前已经交付的合法代表子集；新论文只新增P200，不重复数据。

## 暂缓/排除

详见 `candidate_review.csv`。重点包括：LocoMan、DexUnison、HuGEM和SAGE-LabBench尚无实际可访问且有许可的数据包；Crashtral 55k训练语料/权重尚未发布；VirtualRoboBench许可字段缺失；2026-12-04两篇制造论文原始数据明确不可共享或仅可索取；PCB-EDL-9350声称公开但无法定位版本/许可；UPATRAS虽开放，但当前公开证据不足以重建论文learning/inspection清单和精确数值表，本轮不降门槛。
