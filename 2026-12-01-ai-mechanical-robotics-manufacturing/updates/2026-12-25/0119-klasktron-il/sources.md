# KlaskTron-IL — 一手来源与核验记录

1. 论文全文与首次公开日期：arXiv:2611.03091v1，2026-11-02  
   https://arxiv.org/abs/2611.03091  
   核验：数据三层规模、BC/GAIL/BC+RL实验、动作标签差分泄漏、±0.2 m/s执行器识别范围、真机部署协议和局限。
2. 官方数据发布页（CC BY 4.0，约838 MB，3 configs，5,402,955 transition rows）：  
   https://huggingface.co/datasets/KlaskLab/klasktron-il-benchmark  
   当前可见main快照：037c9ac；Parquet viewer字段与数据卡统计核验。
3. 官方Hugging Face数据文件历史：  
   https://huggingface.co/datasets/KlaskLab/klasktron-il-benchmark/commits/main  
   轨迹首批提交2026-04-22；Parquet tier导出2026-04-24；Croissant元数据快照2026-05-04。日期不替代论文首次公开日期。
4. 官方代码仓库（Apache-2.0）：  
   https://github.com/IDSCETHZurich/klasktron-il
5. 数据卡Croissant元数据：  
   https://huggingface.co/datasets/KlaskLab/klasktron-il-benchmark/blob/main/croissant_rai_klasktron-il-benchmark.json  
   核验CC BY 4.0、无PII、单一实体board、无图像、synthetic来源及human动作重建风险。
6. 人类原始轨迹文件目录（用于确认原始pickle逐episode存在及其文件规模；本轮未下载）：  
   https://huggingface.co/datasets/KlaskLab/klasktron-il-benchmark/tree/main/human/trajectories

未使用既有GitHub/本地研究内容作为选题或事实来源；GitHub只用于核重、索引交付与验证。
