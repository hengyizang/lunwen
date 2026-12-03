# 一手来源与核验字段

访问核验日期：2026-12-03（Asia/Shanghai）。

| 角色 | 官方入口 | 本包使用字段 |
|---|---|---|
| 新 AI 论文/出版方 | https://www.mdpi.com/1999-4893/19/11/915 | DOI、在线日期、任务、模型、分配、指标、数据/代码声明、CC BY |
| 论文 DOI | https://doi.org/10.3390/a19110915 | DOI 解析入口 |
| 原始数据/官方 Kaggle 数据卡 | https://www.kaggle.com/datasets/manufuturetoday/multi-sensor-for-metal-milling-anomaly | 当前版本、下载规模、许可、数据结构、用途 |
| Kaggle 官方 API | https://www.kaggle.com/api/v1/datasets/view/manufuturetoday/multi-sensor-for-metal-milling-anomaly | dataset id `8392825`、v2、更新时间、版本说明、展开字节字段、许可 |
| 数据 DOI | https://doi.org/10.34740/kaggle/ds/8392825 | 数据持久入口；DOI 元数据只声明 issued year `2025` |
| Scientific Data 数据描述 | https://www.nature.com/articles/s41597-026-07255-7 | 数据组成、3 台机器、总时长/切削时长、技术验证、CC BY 4.0 |
| 数据描述全文（机构存档） | https://pmc.ncbi.nlm.nih.gov/articles/PMC13314991/ | 可检索全文、文件结构、标签和技术验证 |
| 数据描述书目记录 | https://pubmed.ncbi.nlm.nih.gov/42026091/ | 2026-04-24、DOI `10.1038/s41597-026-07255-7` |
| 作者代码/支持材料入口 | https://github.com/Guldek1987/bayesian-milling-monitoring-hbaf | 论文指定复现入口；只作复现与许可审计，不作候选事实来源 |
| 论文补充材料 | https://www.mdpi.com/article/10.3390/a19110915/s1 | 完整 comparator、冻结评估、诊断与时延补充表 |

## 时间口径

- v1 的精确首次公开日没有出现在当前 Kaggle API/数据卡的正式日期字段中；不从缩略图 URL 的时间戳反推发布日期。
- v2 的正式 API 时间为 `2026-03-13T20:01:40.34Z`。
- Kaggle 页面 JSON-LD 的 v2 ZIP `contentSize` 为 `14,203,163,495 bytes`；view API 的 `totalBytes` 为 `40,412,136,430 bytes`。两者看起来分别是分发压缩包与展开总量，主清单应保留字段来源，不能把二者当成同一单位直接比较。
