# 2026-12-03 18:27（上海）四方向并行增量与核心纠错

本批新增 **D108–D110** 三个数据集条目及 **P95–P97** 三条研究记录；同时实质升级 D38、D66、D88，并修正 P80、P83、D103、D105、D106。机械、机器人、机电一体化、智能制造、跨域原始数据提取和独立结果审计并行推进；GitHub与本地资料只用于末端核重、合并与交付。

| 方向 | 新增/修正 | 实际 AI 证据 | 关键边界 |
|---|---|---|---|
| 机械 | D108/P95 波纹通道 RF v7 | 4,608 CFD cases；随机、LOGO、留一Re三协议 | 随机R²近1只属网格内插；留一Re两目标R²为负；无实体台架 |
| 机器人 | D109/P96 ARMBench/FOREST | 72,652真实仓储周期；N-IoU、DLO、四步rollout | 随机事件split；GT post-stow新物体mask部署捷径；最后rollout仅n=16 |
| 机电一体化 | D110/P97 SUSU-IMMF | 21档案/63工况；10-run自编码器故障定位 | 重叠窗口非独立试件；健康电机互换误报37.01%；状态编号缺交叉表 |
| 智能制造 | D38实质复核 | 完整ZIP、49,232指标行与三场景split重算 | 合成器同源；GNN未胜16-run DES；企业案例NDA不可复现 |
| 跨域复核 | D66、D88及五项索引纠错 | 完整HDF5 episode；完整真实人机轨迹/问卷/ROS2 metadata | 原ID保留，不重复计数；修正split、题名、日期、许可和覆盖边界 |

## 原始数据交付

- **D108**：从608,584,992-byte官方ZIP按Range提取约4.1MB关键长表、固定划分、预测、指标和训练脚本；122项中央目录已解析，逐文件ZIP CRC与全包SHA-256通过。
- **D109**：从40,166,726,870-byte ZIP64按Range抽取`run_66e2d40aea`的induct/pre/mid/post四张原图；逐张CRC32、尺寸和SHA-256通过。
- **D110**：原始21个7z共74,124,270,175 bytes，不伪造压缩碎片为样本；完整保存固定Zenodo元数据、21个官方URL/bytes/MD5。
- **D38**：完整取得82,546,277-byte官方ZIP，发布方/本地SHA-256一致、99成员CRC全通过；144行CC BY代表结果子集随包交付。
- **D66**：完整验证17,367,040-byte官方val shard并抽取一条131帧/130 transition/34 HDF5 datasets原始episode；完整shard验证后未在紧凑交付包重复保留。
- **D88**：从41,664,649,988-byte官方ZIP抽取test/um16的18,034,754-byte轨迹、问卷与ROS2 metadata；三者CRC/SHA通过，完整轨迹以无损gzip保留，另给182行清洗子集。

## 关键纠错

1. P80恢复arXiv正式题名，D88官方README证明135/25/25按experiment冻结且participant-pair隔离；真正未隔离的是站点/平台域。
2. P83首次出版日改为Crossref/ECAI proceedings的2025-10-21；2026-08-25只是Sage迁移上线。
3. D105完整874MB归档与minimal包均为CC BY 4.0。
4. D106按Mendeley页面date-only字段改回2026-11-23。
5. D103说明v2共有主分析ZIP与network_jobs ZIP两个对象；前者完整交付，后者只保留入口，不再声称v2全对象齐备。

## 验证

各证据包的 `SHA256SUMS` 均已通过。批次级校验、CSV唯一性、ID连续性、核心计数与路径完整性由根目录校验脚本复核；`candidate_review.csv` 保留暂缓 RPX 的理由。
