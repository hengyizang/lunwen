# AI × 机电一体化 2026-12-04 00:35（上海）增量扫描

## 结论

本轮未找到同时满足“尚未交付、近期首次公开/实质更新、可访问原始数据、许可明确、实际AI实验与可复现划分可核”的新主清单条目；不建议为凑数更新核心索引。

## 已核候选

1. **Dynamic Self-Training for Rotating Machinery Fault Diagnosis with Limited Labels**，DOI `10.3390/pr14233921`，出版方上线 2026-12-03。真实1D-CNN/QADST实验、整record留出和负结果均可核；但已交付为 P113。KAt原始数据公开，齿轮信号仅作者索取。官方全文：<https://www.mdpi.com/2227-9717/14/23/3921>。
2. **Rotor Fault Diagnosis Using ResNet1D–Transformer Feature Fusion**，DOI `10.3390/machines14121445`，上线 2026-12-03。record/file先划分再切窗，MaFaulDa/CWRU有实际实验；已交付为 P114，且源数据再分发许可与代码缺失边界已记录。官方全文：<https://www.mdpi.com/2075-1702/14/12/1445>。
3. **Source-free cross-domain bearing fault diagnosis ...**，DOI `10.1016/j.compeleceng.2026.111483`。搜索结果的“2 days ago”是页面/卷期新近索引，Scilit记录首次出版为 **2026-09-22**，不能当12月新论文。报告PU/JNU 99.70%/98.73%，provenance-aware五种子中JNU B2→B1适配反而 `−0.96±1.63` points；未找到本文固定实现/权重/拆分清单，只找到其采用的旧SDALR代码。出版方入口：<https://doi.org/10.1016/j.compeleceng.2026.111483>；日期交叉证据：<https://www.scilit.com/publications/bc5d8f58d884c8c7abcf45df60023148>。
4. **A physics-informed machine learning enhanced data reconciliation method for gas turbine sensor fault diagnosis**，DOI `10.1016/j.conengprac.2026.107189`。可核摘要与MGPR/EDR任务，但未核到公开原始传感器数据、固定代码/划分，暂缓。出版方：<https://doi.org/10.1016/j.conengprac.2026.107189>。
5. Zenodo 2026-12-03新上传 **RTL-to-GDS reproducibility**（DOI `10.5281/zenodo.24771993`）虽有1,920 run记录、CC BY 4.0/MIT和完整复现，但任务是EDA流程稳定性统计，不是AI×机电实际AI实验，排除。

## 日期与泄漏审计要点

- 不把 Elsevier 2026年12月卷期或搜索引擎“2 days ago”当首次公开日。
- Dynamic Self-Training 的bearing grouped split仍是同一specimen的不同record；gear是同一rig内三个speed-load组合留出，不是跨机器泛化。
- LG-SFDA conventional高分与provenance-aware holdout必须分开；后者显示适配并非一致收益。
- 本轮未下载或再分发任何许可不清的原始信号。
