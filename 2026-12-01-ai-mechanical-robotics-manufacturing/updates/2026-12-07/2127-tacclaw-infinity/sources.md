# Sources — D231 / P217

1. 作者项目主页（数据规模、模型实验、机器人结果、策略训练设置）  
   https://tacclaw-infinity.github.io/

2. 作者论文 PDF（arXiv:2610.20320；实验细节、split、模型和指标）  
   https://tacclaw-infinity.github.io/assets/paper.pdf

3. arXiv 原始记录（首次提交日期、作者、摘要）  
   https://arxiv.org/abs/2610.20320

4. 作者官方 Hugging Face 数据卡（数据集页面、license、公开批次、格式、数据预处理建议）  
   https://huggingface.co/datasets/daimonrobotics/Daimon-Infinity

5. 数据卡 README 原文  
   https://huggingface.co/datasets/daimonrobotics/Daimon-Infinity/blob/main/README_en.md

## 核验到的关键原文位置

- HF 数据卡：README lines 131–168，记录 2026-04-15 发布及首批约1,000小时。
- HF 数据卡：lines 240–251，统计约1,209小时。
- HF 数据卡：lines 320–421，Parquet/视频格式、30 FPS、触觉 uint16 与 9930 占位值处理建议。
- HF 数据卡：lines 464–468，CC BY-NC-SA 4.0。
- 论文 PDF：lines 373–390，触觉阈值、动作空间、接触阶段标注评估。
- 论文 PDF：lines 391–412，跨机器人策略实验设置；每任务1,600训练episodes、50评估试验、π₀.₅/StarVLA配置。
- 论文 PDF：lines 451–503，接触阶段分割表与触觉消融结果。
- 作者项目页：展示三种机器人、三项任务、策略结果表；与论文一致。

## 证据边界

- 项目论文所述 10,000+ 小时是完整项目规模；HF 数据卡当前公开首批约1,000小时，数据统计约1,209小时。不可混用。
- 数据卡的“2026-04-15 release”早于论文2026-10-14 arXiv首发；这是旧数据配新论文，分别记录。
- 未核实独立 DOI、固定数据版本号或全量官方 split manifest。
- 未执行大规模下载、样例提取、清洗或哈希，因此不声称拥有本地副本。
