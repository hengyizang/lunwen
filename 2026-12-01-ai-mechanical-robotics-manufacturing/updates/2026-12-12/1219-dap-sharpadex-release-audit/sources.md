# 一手来源与证据记录

1. arXiv v1论文（首版日期、方法、规模、实验设置与结果）：https://arxiv.org/abs/2612.14378
   - 首次提交：2026-12-09 05:40:24 UTC。
   - PDF全文：https://arxiv.org/pdf/2612.14378
   - 论文实验第3节：SharpaDex v1.0、28,993 demonstrations/59 tasks/300h；接触片段计数；机器人配置；50次主评估及50条data-engine示范。
2. 作者项目页（真机结果逐任务表与官方数据链接）：https://jingliangli.com/DaP/
   - 50次主比较：DaP 80%，RAX 18%，π0.5 0%。
   - 每case 10次；三瓶盖9/10、4/10、9/10；闪烁灯抓放10/10；八阶段任务8/10。
   - 50条DaP生成示范后π0.5微调，独立新任务9/10。
3. Sharpa官方Hugging Face数据卡：https://huggingface.co/datasets/Sharpa-Robotics/SharpaDex-v1.0
   - 当前页面明确CC BY-NC 4.0。
   - 28,993 episodes；32,396,172 frames；300h；59 tasks；495 seasons；224,087 temporal language segments；45 skill labels；7.69TB。
   - LeRobot v3.0/v2.1为同一数据双导出；无固定benchmark split；要求记录task/season split。
4. Sharpa官方数据集网站：https://sharpadex.sharpa.com.cn/
   - 公开下载说明、格式、许可与任务覆盖。
5. 论文引用的规范数据集URL：https://huggingface.co/datasets/Sharpa-Robotics/SharpaDex-v1.0

## 日期与口径
- 论文日期与数据集版本日期分开；本次不把论文首次提交日期说成数据集首发日。
- 论文报告的300小时与官方卡300.0小时相符。
- 两种LeRobot格式不可加总。
- Hub的185,855 viewer rows不是28,993 episodes。
- 未下载原始文件，因此无本地文件大小核验或SHA-256。
