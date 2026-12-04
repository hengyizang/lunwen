# 2026-12-04 16:31（上海）并行增量

本批由机械、机器人、机电一体化、智能制造、数据实取和交叉审计六路独立推进。公开学术全文、出版方与作者/机构数据页用于发现和事实核验；GitHub/本地资料只用于最终核重与交付。

## 主清单新增

### D211 / P201：旧触觉原始数据 + 2026 新压缩表示实验

- 数据：Mendeley Data v1，DOI `10.17632/n666tk4mw9.1`，2023-08-15，CC BY 4.0。
- 完整规模：12种纹理 × 3种速度 × 100次独立探索 = 3,600 episodes；完整ZIP为3,831,798,836 bytes，SHA-256 `56468a6bc7191b46e12f09fece605d117bf29e8c678ae458b885e01a41917572`。
- 新论文：Sensors，2026-11-07，DOI `10.3390/s26217044`。实验只使用30 mm/s的1,200 trials。
- 模型：PCA、ICA、时间平均，配MLP/Extra Trees/RF/SVM。四seed×trial级五折；scaler及PCA/ICA只在训练折拟合。
- 结果：3秒AVG/PCA/ICA最佳99.41/99.09/98.92%；9秒36-feature PCA-RF为99.99%。
- 风险：同一CV兼作配置选择与报告，无nested/untouched test；大量segment来自同一trial，不能当独立重复；单装置、同材料跨折，且没有跨速度验证。作者还明确3/6/9秒是按3000 stored rows/s换算的名义值，不是已验证物理时长。
- 实取：完整3.8GB主体保留官方入口；本批保存官方文件manifest和29,865-byte读取notebook，notebook SHA-256与发布方manifest完全一致。

### D212 / P202：船舶配电短路诊断补充数据

- 论文与正式补充包均于2026-12-02公开，DOI `10.3390/app162312000`；MDPI文章和托管补充材料按CC BY 4.0重用。
- 数据单位：440 source、352 original target、2,200 fresh target；每条0.2 s、10 kHz、三相电流各2,000点。全部为简化6.6 kV船舶配电等效电路模拟，非实船/实验室/HIL。
- 训练：source每类40条，按record id模4做四折，每折330 train/110 validation。原352 target已用于开发比较；12个checkpoint锁定后才生成2,200条fresh confirmation。
- 结果：fresh Macro-F1为SE-CE 87.00%、ECA-CE 89.12%、ECA-KD 88.98%；ECA把参数从4.022M降至3.536M。25 dB下ECA-KD Accuracy/Macro-F1为84.16/82.77%，但KD−CE配对区间含0。
- 独立单位：四fold对同一target record的四次预测相关，不能当四个样本；六个frequency/phase grid处理复用同352条base records。bootstrap仅对固定模型和模拟器条件化。
- 实取：官方outer ZIP 164,374,935 bytes，SHA-256 `8ac32ab7fc0f0822b7959f04e2e0312acc6a5c0d902a1f17ed09f4e0c7c8eb04`；内层ZIP SHA-256 `45d13d4537d8c139f7318fcc61dc7f07ba81914233386c0b0dcb582017ba7377`，共2,287文件。完整性检查覆盖2,286个输入哈希、2,200条唯一raw records。本批在完整官方包中运行原脚本并保存复算结果；仓内只保留完整fresh metadata、一个原始NPZ、官方README及原脚本，代表子集本身不足以单独重跑全部指标，重跑须从出版方取得完整包。
- 版本提示：内层README仍写“revision preview”，outer production README已明确其为正式production-edited supplement；不得把内层历史措辞误读为未公开。

## RoboTrack 实质修正

- D06固定到当前Bench revision `bc0dc38…`：841文件、921,148,948 bytes；D07固定revision不变，当前为6,605文件、18,776,526,195 bytes。
- 307 clips包含33组同步双视角；只去这些配对后独立interaction上限约274，DROID同源长视频切段还可能继续降低。
- CoWTracker 63.9→RoboTracker-Warp 66.0 AJ的表面增益为2.1；加入相同额外Kubric训练已到64.8，因此RoboTrack-15M相对训练控制的净增为1.2 AJ。
- 实机20 layouts每方法每布局只执行一次：RoboTracker 17/20，未报告重复、seed或置信区间。
- 本批保存ODC-BY元数据、Ego-Exo4D索引和一个代表点轨迹；第三方视频未镜像。

## 未升入主清单

详见 `candidate_review.csv`。重点包括：VABAR缺少可由非GitHub一手数据页核验的固定许可版本；Rosetta Touch当前约3TB数据仍需申请且完整CC BY发布尚未发生；Mechanical Engineering Skills论文所固定提交仍把`test_ood`分数暴露给模型，和“已修复泄漏”描述冲突；PCB-EDL-9350正式Data Availability仍是upon request；cryo-FIB与FFF红外数据没有实际AI基线。

## 文件

- `datasets_added.csv`、`papers_added.csv`：两项主清单新增。
- `corrections.csv`：RoboTrack三个核心条目的版本/统计单位修正。
- `candidate_review.csv`：排除、延后和已交付核重记录。
- `compact_tactile/`：Mendeley官方manifest与读取notebook。
- `shipboard_short_circuit/`：官方metadata、代表raw、复算脚本及结果。
- `robotrack/`：固定HF API快照、元数据、受限源索引和代表标注。

