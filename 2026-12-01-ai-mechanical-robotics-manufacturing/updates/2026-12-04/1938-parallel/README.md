# 2026-12-04 19:38（上海）并行增量

本轮由机械、机器人、机电一体化、智能制造、数据实取和交叉复核六路独立检索，主智能体再做核重、版本固定、原始文件实取和实验复算。新增事实只取自论文全文、出版方或机构数据页；GitHub和既有本地清单仅用于核重、复现入口与交付。

## 主清单新增

### D217 / P205：VLA-REPLICA v2

- **日期边界。** 数据仓库创建于2026-04-19、当前固定revision `479d4565a6f21bfb8813ad97354227be1aab63f2`最后修改于05-07；论文v1首发05-20，v2于12-03 17:09 UTC实质修订。新增价值是v2实验，不把旧数据冒充12月新数据。
- **规模与许可。** HF页显示501 episodes、30 fps、双640×480 AV1相机；固定API为1,970,280,344 bytes。实读501个episode、266,240 frames、27条语言指令、约2.465小时。代码、checkpoint和数据均为CC BY 4.0。
- **实际AI实验。** v2把实验扩至ACT、DiT-D、DiT-F、SmolVLA、X-VLA、pi0、pi0.5、MolmoAct2和GR00T N1.7；同用名义500 demonstrations、40K steps。每策略150个ID与120个OOD实机trial；pi0.5 ID为0.53±0.05，MolmoAct2 OOD为0.47±0.05。作者明确三轮不足以证明策略差异显著。
- **跨站复现。** 独立第二套硬件对四策略跑全部10个ID与8个OOD任务，共360 rollouts；pi0.5的ID/OOD为0.54/0.38，原站为0.53/0.39。该复现每scene仅一次，不是训练seed复现。
- **版本不一致。** 论文写10任务×50=500 demonstrations；公开包实为501 episodes。除pepper任务有51条外，其余规范任务各50条，因此不能把论文500和包501混用。
- **泄漏风险。** 公开包只有train split；90张ID/OOD测试场景参考图及结果均公开。公开场景可复现实验，但未来模型若围绕它们调参，就不能继续声称隐藏测试。误差条仅表示三轮实体执行波动，不是独立训练不确定性。
- **本批实取。** 保存完整501×107 episode元数据、任务与统计元数据、243行分层状态动作代表表及27行任务画像；6,818,012-byte全帧Parquet和约1.96GB视频保留固定官方入口。

### D218：EV牵引系统电流故障数据与独立分组基线

- **数据。** Mendeley v1于2026-11-26公开，DOI `10.17632/vhb4xptmhw.1`，CC BY 4.0。382个Simulink场景包含Healthy及6个故障类；每场景保留2.6–3.6秒的5kHz电池电流和电机A相电流，并各给34个谱特征。
- **实取与覆盖。** 完整官方ZIP为59,433,086 bytes、SHA-256 `95d1834fd7c0fbf64d518cac6aa3a81a79117b3651cbad0dd20ebece4459307d`；本批保存两张382×40官方特征表、metadata、split、README及MATLAB特征复算脚本，完整MAT信号留官方入口。
- **独立AI实验。** 冻结脚本复算RF500与RBF-SVC。官方268/114划分上，双信号7类macro-F1为0.9590/0.8801；按`ReferenceSpeed×WindSpeed×RoadSlope`完整工况做五折分组后为0.9593±0.0445/0.8897±0.0277。
- **泄漏与外推。** 官方114个test场景中82行、19个unique工况组合也见于train；分组复核没有显示RF明显虚高，但仍只是同一Simulink模型内的工况泛化。完整Simulink模型、原500kHz全长信号、实车和跨模拟器验证均未发布。

## 暂缓、修正与核重

- CADAgentBench于12-03首发并有11种智能体实验，但项目页仍写`Tasks (coming soon)`，没有可访问原始任务包，暂缓。
- Clay4D有165序列/2.2小时和大量基线，但全文写“upon acceptance”才发布数据，暂缓。
- EDM五类火花状态论文的recording-block划分较好，但公开资产没有原始波形或固定版本数据，暂缓。
- LayerWatch的正式论文DOI已补为`10.1109/ETFA68377.2026.11725015`，Harvard数据为v2；因尚未核到可访问全文中的正式数值表，继续暂缓。
- 铣削入口数据的DOI与ZIP SHA-256复核后确认已在12-03作为D81完整交付，本轮撤销重复铣削条目与重复文件；D218用于本轮EV牵引故障数据。
- Bi³已是D88/P79；本轮发现新的同意范围矛盾：README/论文为57人、285份问卷，ZIP实际为74人×5=370行。已从当前主分支撤下先前提取的UM16问卷代表文件，只保留文件级计数；详见`bi3_consent_audit.md`。
- Zenodo `10.5281/zenodo.24800414`（316L孔隙physics-guided ML）和`10.5281/zenodo.24826044`（SCAPS-1D+RF/XGBoost/ANN）虽在12-03/12-04建立记录，但官方API均为`files=[]`，暂缓。
- Bosch生产线复现包`10.5281/zenodo.24797998`的评估材料完整，但原始Bosch数据受Kaggle规则限制且关联稿尚无正式出版页，暂缓。
- 硬度预测Mendeley条目宣称23原始+93增强及代码，实际唯一xlsx仅88行、40个唯一输入且无代码；发布说明与文件严重不一致，暂缓。

## 验证

运行：

```bash
python prepare_batch.py
python ev_traction/reproduce_baselines.py
python validate_batch.py
sha256sum -c SHA256SUMS
```

