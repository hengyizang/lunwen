# P305 — Primary-source register

审计日期：2026-12-19（Asia/Shanghai）

1. **出版方全文** — MDPI Vibration
   https://www.mdpi.com/2571-631X/9/4/96
   - 文章页面给出2026-12-18日期、卷期与DOI 10.3390/vibration9040096。
   - 方法、27项特征、训练模型、LLM版本、跨机器评估、分组协议、逐数据源记录与窗口数量、置信区间及局限。
2. **出版方补充材料**
   https://www.mdpi.com/article/10.3390/vibration9040096/s1
   - S1 prompts；S2 exact model versions/settings；S3 per-window feature tables/recording IDs/window indices；S4 full processing/split/statistics procedure.
3. **Paderborn University Bearing DataCenter**
   https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter/data-sets-and-download
   - 原始实测数据入口；本仓库既有D242保留其许可与实体轴承/记录单位审计。
4. **Case Western Reserve University Bearing Data Center**
   https://engineering.case.edu/bearingdatacenter
   - 论文引用的CWRU官方原始数据入口。论文表A12列出录制数、采样率、窗口数及负载/故障范围。
5. **HUSTbearing author data repository**
   https://github.com/CHAOZHAO-1/HUSTbearing-dataset
   - 仅作为出版方数据声明指向的作者原始数据入口；本轮不以GitHub页面内容作为研究结论依据，不镜像。
6. **Mendeley HUST bearing v3 (potentially distinct release; do not conflate)**
   https://data.mendeley.com/datasets/cbv7jyx4p9/3
   - 2023-08-13，v3，DOI 10.17632/cbv7jyx4p9.3，99 raw files，CC BY 4.0。该资源的说明为6种缺陷/5种轴承/3工况；论文所用HUST版本按其表A12描述为9类健康状态/10种恒速设定频率，二者不能在未做文件级核对时视为同一版本。
7. **Paderborn existing catalogue reference**
   - D242 in the user's repository; cited only to avoid duplicate dataset registration, not used as the source of factual research claims.

No raw source files were downloaded or redistributed; no local file hash is claimed.
