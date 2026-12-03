# EmbodiVerse 暂缓与版本修正

- arXiv `2612.04362v1` 于2026-12-02公开，论文包含EmbodiVerse-100/500、十个foundation-model agents及故障条件实验。
- 固定HF tag `v1.0.0`（commit `70ae53bf7383ac8cca4e10d8fe40fd353cc5487e`）仍是100任务、122,521,060,640 bytes（114.107 GiB）。
- 当前main commit `26f5ecc5ec499dcbe188c11df22d9025b9121d10`于2026-12-03 16:36:55 UTC更新，暂撤`E003-T302`和`E092-T302`，剩98个active shard；manifest写`1.0.0-unreleased`且`tag: null`，不是正式v1.0.1。98任务加core为118,862,170,044 bytes（110.699 GiB）。
- 当前README仍写100任务/114.1GiB，是移动主分支内的陈旧文本；不可覆盖固定tag的口径，也不可把98任务写成v1.0.1。
- 数据卡只有`license: other`，固定tag与当前树均无独立数据许可正文。论文的CC BY-NC-SA 4.0不能代替数据资产许可，因此不纳入核心数据集、不复制manifest或资产。
- EmbodiVerse-100/500的百分点来自每模型各100/500个task episode；故障实验是120个task-condition pairs/model，未报告每pair多随机种子。模型还与不同CLI/harness/effort绑定，排名不能纯归因于模型。

一手入口：<https://arxiv.org/abs/2612.04362v1> · <https://huggingface.co/datasets/MirroS-Lab/EmbodiVerse>
