# 一手来源 — TouchAtlas / TouchCompass

1. arXiv记录（标题、作者、首次提交时间、摘要、版本）：https://arxiv.org/abs/2612.13532
2. arXiv HTML全文：https://arxiv.org/html/2612.13532
3. 作者官方项目主页（数据规模、模型结构、8项真机任务、对照和消融表）：https://bl9cksheep.github.io/touch-in-the-loop/
4. 作者官方Hugging Face数据卡（访问门控、实际托管平台、manifest、ZIP/Zarr结构、统计单位）：https://huggingface.co/datasets/bl9cksheep/TouchAtlas
5. 项目页直接指向的代码：https://github.com/bl9cksheep/TouchCompass
6. 项目页直接指向的模型：https://huggingface.co/bl9cksheep

关键核验摘录：
- arXiv页面：Submitted 8 Dec 2026；v1；摘要报告32,081轨迹/105任务/26接触行为，TouchCompass 73.75、TouchAtlas预训练79.75。
- 作者项目页：八项真机任务表、baseline、SIM/CRAC消融、预测指标、鲁棒性表。
- HF卡：full released dataset hosted on ModelScope；HF当前只提供下载指针；需人工审批；ZIP每包最多50 episodes，每episode为独立Zarr store；manifest记录发布包与episode IDs。
- 许可：HF页面未显示明确license字段；当前不把论文许可或代码许可推定为数据许可。

7. Frontiers出版方全文（首发日期、实验方法、表4结果、统计限制、CC BY及数据声明）：https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2026.1942059/full
8. 作者仿真训练/蒸馏代码（出版方Data Availability指向）：https://github.com/jiwonyou0420/IsaacLab_CREATE/tree/CREATE
9. 作者真机部署、评估代码及实验日志（出版方Data Availability指向）：https://github.com/jiwonyou0420/UR3_UMI
