# SoftVTBench 来源证据

1. 主要全文（arXiv v1，2026-08-19）：https://arxiv.org/abs/2608.18701
   - 4,000 demos、40 tasks、50+ assets、20Hz；Diffusion Policy/π0.5/FastWAM；TSR/DSR；ID/OOD协议与表格。
2. 早期记录（arXiv v1 2026-07-05；v2 2026-08-19）：https://arxiv.org/abs/2607.04234
   - 标题标注Early Version，comments写accepted by ECCVW。项目代码README仍以此为论文入口。
3. 作者项目主页：https://softvtbench.github.io/
   - 论文规模、任务数、数据流、ID/OOD拆分、结果表；主页宣称4,000 demos。
4. 作者代码/复现说明：https://github.com/TuojingAI/SoftVTBench
   - README当前公开托管规模1,628 demos、33 assets；分四套为500/500/421/207；数据下载说明、环境锁定、π0.5 v0.1复现流程。
   - README声明代码Apache-2.0；数据及第三方资产按各自许可处理。
5. 当前Hugging Face数据集：https://huggingface.co/datasets/Arthur12137/SoftVTBench
   - README检索快照声明Apache-2.0及4,000视频/示教；与代码README 1,628/33口径不一致。
6. 历史归档数据卡：https://huggingface.co/datasets/Arthur12137/SoftVTBench-archive
   - 原始dataset card要求保留license: other，直至全部资产条款和书面再分发许可附齐；禁止未经许可再分发eval-assets/、soft-assets/。
7. ModelScope镜像：https://www.modelscope.cn/datasets/Arthur12137/SoftVTBench
8. arXiv实验全文可引用数据：
   - https://arxiv.org/html/2608.18701
   - closed-loop协议、FEM评估状态、ID每套500 episodes、OOD每套900 episodes、TSR/DSR定义及策略对比表。
