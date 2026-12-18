# 2026-12-15 02:19 — TouchWAM公开数据集合扩展补证

## 结论

本批仅对既有 P252 / D465–D468 作实质发布覆盖范围更新，不新建论文编号或数据编号。作者 Hugging Face 官方 TouchWAM Datasets collection 当前显示合计 1,229 小时，较 2026-12-11审计时列出的约1,106小时增加约122小时；新增两个触觉手套数据仓库 TouchWAM-TouchScale（83h）与 TouchWAM-Xspark-HumanTouch（39h）。两者当前均为 gated，且页面声明 CC BY-NC 4.0。它们不是已开放可直接下载的无条件公共数据；不镜像、不计入可匿名下载数据规模。

## 论文与模型实验（保持原P252）

- Zhou et al., *TouchWAM: Unification Unlocks Scale for Tactile Dexterous World Action Models*，arXiv:2612.09653 v1，首次提交 2026-12-06；arXiv DOI 10.48550/arXiv.2612.09653。
- 论文训练语料 8,048h（3,425h robot + 4,623h human）；不可与作者公开collection当前1,229h混为一谈。
- TouchWAM在HandsOn Core-50 / Bench2Dex / UniVTAC / DexJoCo分别43.0 / 69.3 / 93.0 / 80.4%；十项真机任务平均成功率60.1%，对比OpenWAM 45.8%。论文报告结果，本批未独立复跑。
- 8,048h中的人类第一视角视频经模型估计的触觉，不等于实测触觉传感器数据。

## 2026-12-15官方collection快照（动态页面，非不可变版本）

当前页面列出12个仓库，标称总量1,229h：

| 仓库 | 页面时长 | 页面许可/访问 |
|---|---:|---|
| TouchWAM-SharpaDex | 296h | CC BY-NC 4.0 |
| TouchWAM-RoCo | 104h | CC BY 4.0 |
| TouchWAM-HumanoidEveryday | 32h | Apache-2.0 |
| TouchWAM-RoboCOIN | 139h | Apache-2.0 |
| TouchWAM-Dexora | 41h | MIT |
| TouchWAM-Dex3 | 2.5h | Apache-2.0 |
| TouchWAM-DexMulti | 1.2h | CC BY 4.0 |
| TouchWAM-RW-RL | 178h | CC BY 4.0 |
| TouchWAM-DROID | 163h | CC BY 4.0 |
| TouchWAM-HABIT | 149h | CC BY 4.0 |
| TouchWAM-TouchScale | 83h | Gated；CC BY-NC 4.0 |
| TouchWAM-Xspark-HumanTouch | 39h | Gated；CC BY-NC 4.0 |

按页面数值求和约1,227.7h，与collection标称1,229h存在约1.3h舍入/统计差；应保留官方标称值并注明子项求和差异。较此前10项清单新增TouchScale与Xspark共122h。两项页面均在本轮检索时标注约11小时前更新；collection其他仓库标注约6天前更新。页面没有给出本轮可验证的不可变commit SHA/数据版本，因此不将抓取时刻写成数据首次发布日期。

## 许可与再分发边界

- 两个新增仓库均显示Gated；TouchScale 83h、Xspark-HumanTouch 39h，均CC BY-NC 4.0。
- CC BY-NC 4.0是非商业许可，且gated访问仍须遵循托管方/作者的访问流程；不能把“页面可见”解释成无需审批即可下载。
- 其余10个仓库许可不同，不能以collection层面单一许可覆盖；逐仓库遵守页面声明及上游资产权利。
- 本批不下载、不镜像任何数据，不提取子集、不生成本地SHA-256。

## 实验单位与泄漏风险

TouchWAM是多来源、多本体、多传感器预训练。任何下游复现实验须按原始source、episode、session、object、scene、collector及hardware unit做分组隔离；同一轨迹的帧、触觉派生图、形变图、力标签和估计触觉不得跨split。需把实测触觉与从人类视频估计的触觉分别报告。论文总体基准分数不是所有12个当前仓库的独立benchmark成绩。

## 一手来源

- arXiv论文：https://arxiv.org/abs/2612.09653
- 作者项目页：https://touchwam.phanes-ai.com/
- 作者官方数据集合：https://huggingface.co/collections/PHANES-AI/touchwam-datasets
- TouchScale：https://huggingface.co/datasets/PHANES-AI/TouchWAM-TouchScale
- Xspark-HumanTouch：https://huggingface.co/datasets/PHANES-AI/TouchWAM-Xspark-HumanTouch
