# RoboArena provenance and redaction

- 官方数据页：https://huggingface.co/datasets/RoboArena/DataDump_07-17-2026
- 固定revision：`7931db81f3f6a48a3245427f7213a4c461f92ccc`
- API创建：2026-07-17T20:12:52Z；最后修改：20:33:40Z；`usedStorage=21676174280` bytes
- 许可：数据卡`MIT`
- 新实验论文：https://arxiv.org/abs/2612.02846v1 （首次提交2026-12-01T22:19:15Z）

固定树含41,817个文件；官方README/global metadata称3,883 sessions。论文写release 3,884、其中3,879个双策略会话，故两种口径分开。代表`metadata.yaml`原件含`evaluator_name`邮箱；仓内只保留删除该字段并缩短自由文本的清洗版本，未再分发PII。原始路径和清洗行为都在文件名与内容中记录。
