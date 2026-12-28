# AutoDex sources and evidence map

审计日期：2026-12-28（上海）

1. arXiv版本页（论文身份、v1/v2日期、CoRL录用、摘要数据量与结果）
   https://arxiv.org/abs/2606.23689
2. arXiv v2 HTML全文（MLP安全监测、20相机、120Hz、3,593总试验、成败标准、500条采集比较、515次检索评估、局限）
   https://arxiv.org/html/2606.23689v2
3. SNU CLab作者项目页（系统介绍、论文入口、官方数据入口）
   https://snuvclab.github.io/AutoDex/
4. 官方Hugging Face数据卡（当前公开2,610条；Allegro 2,226、Inspire 384；3.56TB；文件结构；数据卡未见明确license；Viewer schema错误）
   https://huggingface.co/datasets/willi19/autodex-gallery

## 数值核对说明

- 论文v2全文§3.5报告3,593条=1,912成功+1,681失败；Allegro 2,226、Inspire 1,367。
- HF当前数据卡报告公开2,610条=Allegro 2,226+Inspire 384。两组数字口径不同，未混用。
- 论文§4.1 500条采集对比：AutoDex 10.3h墙钟/0.2h人力；遥操作28.4h/9.3h。论文§4.2检索验证为20对象、515次执行，76% vs 34%。
- 论文项目页摘要、arXiv v2和HF数据卡均可交叉核对；不以代码仓库作为选题或实验事实来源。
- 未声称已下载、解压、清洗或计算哈希。
