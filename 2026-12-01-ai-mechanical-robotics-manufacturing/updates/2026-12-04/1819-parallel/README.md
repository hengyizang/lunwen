# 2026-12-04 18:19（上海）并行增量

本批由机械、机器人、机电一体化、智能制造、数据实取和交叉审计六路独立推进。选题与事实均来自出版方全文、学术全文及作者/机构数据发布页；本地与 GitHub 只用于既往交付核重和最终写入。

## 主清单新增

### D213 / P203：SECOM 旧数据 + GADS 新根因排序实验

- 数据：UCI SECOM，DOI `10.24432/C54305`，2008-11-18，CC BY 4.0。实际文件为 1,567 records × 590 anonymous sensor columns，另有标签与时间戳；104失败、1,463通过，含41,951个缺失sensor cells。
- 新论文：Big Data and Cognitive Computing，2026-12-03，DOI `10.3390/bdcc10120416`。日期取出版方首次上线，不使用卷期作发布日期。
- 模型/任务：XGBoost为主、LightGBM稳健性复核；五折out-of-fold TreeSHAP后，以异常设备和正常设备池的归因分布一阶Wasserstein距离形成GADS检查优先级。
- 评估：20 scenario seeds × 5 model/CV seeds。Dataset B四主场景等权MRR为0.739，joint-L2 GLM为0.713；配对区间含0，删一场景时排序反转，不能宣称总体显著胜出。S4-null 的 FAR@1 为0.55。
- 泄漏/单位：80% construction split拟合中位数与标准化后再应用全表，没有标签泄漏但有轻度传导式协变量泄漏；CV也没有按设备分组。SECOM仅提供真实协变量，设备、机制、标签为半合成；任务是已知设备的新观测，不是新设备泛化。生产数据806 substrates/765 parameters不公开，且生产案例没有复现SECOM总体排序。
- 实取：完整UCI ZIP 1,964,989 bytes已下载校验，SHA-256 `eea568baf3c2229096d7d294cf0b096b5502bd96d92c0b80a65b84714059be8e`，主体保留官方入口；仓内保存200×592无插补代表表（13失败、187通过），只增加稳定列名并按原顺序拼接标签/时间戳。

### D214：四母线网络微电网毫秒故障数据与实验软件

- 固定版本：数据v1.0，DOI `10.5281/zenodo.24785173`；软件v1.0.0，DOI `10.5281/zenodo.24785618`。元数据publication date为2026-12-03，平台技术创建时间为2026-12-04；二者分开记录。
- 许可：数据CC BY 4.0，软件MIT。数据15个Parquet共5,020,264,655 bytes；连同README/字典/manifest的官方record总计5,020,348,981 bytes。
- 规模：965,202 simulated fault events × 100 ms = 96,520,200 rows，217 columns；15 operating conditions、147 PV/wind/load points、7 fault types、7 resistances及多个bus/feeder位置。
- AI实验：六头分层校准Random Forest，比较RF-full、RF-noconv、RF-15ms、RF-10ms；按`simulation_id`做GroupShuffleSplit留20%测试，再从训练集留15%作Platt校准，中位数插补只在训练集拟合。
- 可核结果：发布代码provenance记录RF-full vs RF-noconv的McNemar检测b=65/c=24、故障型b=609/c=605；false trips为21/41，misses为46/67；保护层192,717 runs中998不收敛。
- 边界：近邻全因子事件高度相关，没有留出operating condition、topology或simulator；truth-relative诊断列会泄漏标签，官方字典已标记`ml_input_allowed=no`。全为准静态OpenDSS模拟，不是EMT/HIL/实网。没有发布训练权重和全量结果文件；关联稿仍是submitted/unpublished，因此不建立论文条目。
- 实取：5.02GB主体留官方入口；本批保存完整MIT软件ZIP、两份官方API快照、数据字典、文件清单和README。

### D215：复合梁侧扭屈曲力学信息机器学习

- 固定版本：Mendeley Data v1，2026-12-01，DOI `10.17632/27xts4ddtx.1`，CC BY 4.0。关联稿只有Results in Engineering投稿号`RINENG-D-26-26016`，未发现正式论文页/论文DOI，故不伪造论文发布日期。
- 数据：10,000 synthetic thin-walled composite beams，GFRP/CFRP各5,000，六个铺层族；主CSV为10,000×24、无缺失、无整行重复，`Pcr_kg`有10,000个唯一值。另含10根已发表实测梁的盲测表。
- 实验：按regime×material分层80/20随机留出，seed=42；训练内RandomizedSearchCV五折×20，比较XGBoost、LightGBM、RF、SVR、MLP。physics-SVR在同分布test的R²=0.99977、RMSE=0.1618 kg、MAPE=0.803%。
- 关键审计：标签由闭式力学公式决定，physics features直接包含公式项；去几何后的最佳R²仅0.57788，只用角度时0.49338。因此接近1的R²主要证明公式重建，而非独立物理泛化。10根真实梁上XGB/LGBM/RF MAPE为18.06%/16.43%/13.66%，均不优于FEA eigen的11.01%。
- 实取：完整官方ZIP 23,967,130 bytes已下载校验，SHA-256 `90c54d29e2385b0e2a6fe5f05fa93a84d30e4b1074e0f6edad555bb725c4452d`，主体保留官方入口；仓内保存按材料/铺层族抽取的200行代表表、冻结结果及训练/消融/盲测脚本。

## 核重与延后

- RoboInF已在D66/P65交付，机器人分路的新发现不重复写入。
- NORA数据开放但训练/验证数据和checkpoint私有；EoL3D仍是无正式许可证的pre-release；SafeCasa没有公开原始数据且以真值unsafe onset选择输入帧；均不升入主清单。
- 新铣削入口力/振动数据在官方ZIP持续502、关联稿不可核且窗口是否跨折未确认，延后。
- Sensors `10.3390/s26237643`已在本日08:13批次因多数据许可链和代码不足而延后，本轮不重复。

## 文件

- `datasets_added.csv` / `papers_added.csv`：D213–D215及P203。
- `candidate_review.csv`：核重、延后和排除记录。
- `gads_secom/`：200行无插补清洗代表表与full-table profile；完整UCI原包留官方入口。
- `microgrid_fault/`：官方数据/软件元数据、字典、manifest、README及MIT代码ZIP。
- `composite_beam/`：200行分层代表表、结果表、复算代码与full-table profile；完整Mendeley v1 ZIP留官方入口。
- `SOURCES_AND_ATTRIBUTION.md`：来源、归属、许可和再分发说明。
- `validate_batch.py`：规模、哈希、版本、主索引和结果口径验证。
