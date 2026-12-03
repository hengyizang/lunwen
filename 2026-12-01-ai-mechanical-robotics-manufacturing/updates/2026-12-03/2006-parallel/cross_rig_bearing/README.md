# AI×机械候选：跨台架/少样本轴承故障诊断受控多数据集研究

## 结论

**合格为 2026-12-01 新论文增量；不合格为“2026 新原始数据集”。** 建议增加论文条目，并把 CWRU、Paderborn PU 与 SEU 明确标成旧原始数据来源。出版方随文补充包是 2026-12-01 新发布的实验结果、预测、拆分清单和统计证据包，但不是可独立重训的原始振动数据集。

- 论文：Chenhui Zhao, Wai Yie Leong, *Architectural Behavior in Cross-Rig and Few-Shot Bearing Fault Diagnosis: A Controlled Multidataset Study with MLBA-Net as a Lightweight Reference Model*。
- DOI：`10.3390/machines14121429`。
- 实际首发/Version of Record：2026-12-01；出版方版本页记录 PDF 与补充文件在 2026-12-01 15:14 CET 上传，HTML 15:20 CET 更新。卷期 `14(12)` 不是未来期号推定日期。
- 证据：MDPI 正文、版本页、随文补充 ZIP；CWRU 与 Paderborn 的机构数据页。未以本地既有资料或交付仓库选题。

## 实际 AI 实验

九种架构（ResNeSt、PFFNet、iTransformer、Sensors-MASA、Swin-Transformer、MLBA-Net、Mamba-2D、VisionMamba、TimesNet）在 CWRU、PU、SEU 三个实验室数据源上进行六个有向跨台架迁移。主输入单位是 1024 采样点窗口，经 z-score 和 CWT 变成 `3×32×32`；每个模型/方向用配对种子 42–51。目标监督为每故障组 `k=0,1,5,10,20` 个窗口，主指标为 group Macro-F1。

主结论由本包从官方结果文件复核：在 216 个 `k=0` 对 `k=20` 的方向内模型对比较中，106 个均值差改变符号，89 个变化经方向内 Holm 校正支持，31 个还在两个端点均呈校正后的相反优势。该结果说明排名依赖迁移方向与目标监督量，不说明某一模型普遍最优；MLBA-Net 在 CWRU/SEU 域内也不是第一。

物理实体敏感性检查使用 PU 加速寿命轴承 K006（N）、KI21（IR）、KA30（OR），统一测试集为 measurement 15–20 的 576 个窗口。录制编号隔离但轴承重叠的开发协议得到 Macro-F1 0.864–0.916；轴承完全留出的协议为 0.378–0.436。两协议训练窗数量分别为 4800 与 3840，因此差值不能归因于“轴承独立”一个因素。

## 数据时间、规模、版本与许可

- CWRU：历史机构数据，无发布版本号；机构页提供 MATLAB 文件，12/48 kHz 驱动端、12 kHz 风扇端。机构页面未发现明确的开放数据许可。本包不再分发信号。
- Paderborn PU：历史机构数据，无发布版本号；官方页为 32 个 6203 轴承状态，每设置 20 次、每次 4 秒，包含振动、电流、转速、转矩、径向载荷和温度；许可为 CC BY-NC 4.0。本包不再分发信号。
- SEU：历史数据；论文的数据可用性声明指向作者所列入口，但未核到机构数据页或单独许可。本包不再分发信号。
- 2026 补充包：2026-12-01 随 Version of Record 上传；ZIP 3,598,363 字节、364 项、解压 12,702,442 字节，SHA-256 为 `184eeaf09eb68c0dcb17faeff335971f567edbe84a4186a6a8224b5aa36153e5`。文章页声明 CC BY 4.0，且补充包没有另列不同许可；所选结果文件按文章归属再分发。原始数据仍分别受来源方条款约束。

## 拆分与泄漏审计

- PU artificial：support 为 measurements 1–14（4032 窗：448 N、1792 IR、1792 OR），evaluation 为 15–20（1728 窗：192 N、768 IR、768 OR）。录制编号不重叠，但同一录制内部窗口相关，且不是物理轴承留出。
- CWRU/SEU：论文说明按源文件连续切分；同一物理录制可跨 train/validation/test，因此窗口级分数不等于独立实验或独立机器分数。
- PU 真实损伤对照：本包核到 common test 的 576 个唯一窗口索引、72 个文件、三类各 192 窗；18 个 protocol×model×seed 检查均确认两协议使用相同索引与标签。
- 轴承留出只是一组预先指定的三轴承 split、3 个种子，不是 leave-one-bearing-out 交叉验证。
- CWRU/PU/SEU 的共同 N/IR/B/OR 标签不保证不同台架故障物理一致。

## 可复现性边界

补充包含拆分清单、随机种子、种子级结果、预测记录及统计输出，足够复核已发布数字；但出版方明确说明它不是原始数据重训档案，缺少中间缓存与训练 checkpoint。完整重训需另取原始数据并完成预处理/软件环境。论文的工作站延迟不能外推为嵌入式性能，全部数据均为实验室记录。

运行：

```bash
python scripts/audit_supplement.py
sha256sum -c SHA256SUMS
```

审计输出见 `derived/audit_summary.json`；ZIP 全清单（含 CRC、压缩/解压大小、ZIP 时间戳）见 `derived/official_zip_inventory.csv`。`raw/official_supplement/` 是从出版方 ZIP 原样抽取的代表性结果/拆分子集。

## 去重

候选核验完成后才检查当前交付树：未发现 DOI `10.3390/machines14121429` 或同题条目。核心 `datasets.csv` 已有聚合型 UMFDD（其中涉及 CWRU），但这不是本论文的三数据集跨台架协议，也不能把本文结果记成 UMFDD 结果。
