# 01:33 批次独立复核（截止 2026-12-03 17:33 UTC 后）

复核日期：2026-12-04（Asia/Shanghai）  
范围：机械、机器人、机电一体化、智能制造；只采用 arXiv 全文、作者项目页和机构/数据发布页。未修改主仓库。

## 结论摘要

| 优先级 | 候选 | 审核结论 | 建议 |
|---|---|---|---|
| A | AeroPartBench（arXiv:2612.04313v1） | 论文条目合格；实验充分、划分和复现信息细。数据是旧数据，且两个数据入口的版本/覆盖不能混写 | 可新增 **P-only**；暂不新增 DrivAerStar 数据条目。DrivAerML 如已有条目，仅作版本说明，不要重复建 D |
| B | AnyH（arXiv:2612.04360v1） | 实验很强，但训练示范数据的精确版本、许可与哈希未在论文/项目页绑定；公开代码页只承诺 A2A 路径 | 暂缓主清单；若其他代理能核到官方数据版本及许可，可升为 P-only |
| C | Crashtral（arXiv:2612.04257v1） | 实际 AI 实验规模很大，但 55,049 个派生仿真未见可访问原始数据发布；论文称释放权重，当前未找到可核验权重页/许可 | 不纳入主清单，保留 deferred |
| C | StageCraft（arXiv:2612.04330v1） | 有 46 个 RoboDojo 实例和真实轨迹评估，但本次未解除代码/轨迹版本与许可冻结问题 | 继续 deferred |

在官方 `cs.RO`、`cs.LG`、`eess.SY` recent 页面中，本次截点后可见的新批次仍是 2026-12-02 提交、2026-12-03 公布的一组论文；未发现 2026-12-03 17:33 UTC 之后新提交的更高 arXiv 编号。这里的“新”按首次公开/版本时间判断，不按未来期号。

## A. 建议纳入：AeroPartBench（P-only）

### 身份与日期

- 标题：*AeroPartBench: Error Dilution and Cancellation in the Evaluation of Neural Aerodynamics*
- arXiv：`2612.04313v1`
- v1 提交：2026-12-02 18:41:56 UTC，晚于本轮截点。
- DOI：`10.48550/arXiv.2612.04313` 仅为 arXiv/DataCite DOI，页面仍标注 pending registration；不是出版商 DOI。
- 论文许可：arXiv non-exclusive distribution license，并非 CC 许可。
- 官方证据：
  - https://arxiv.org/abs/2612.04313
  - https://arxiv.org/html/2612.04313v1

### 可核对的 AI 实验

- 任务：在原始 CFD 表面上评价局部压力/壁面剪切、分区力和误差抵消，并将轮区压力误差用作训练目标。
- 模型：9 个预测器；包括 Transolver、GeoTransolver、X-MeshGraphNet、FIGConvNet、DoMINO、AB-UPT，以及适配的 Transolver、PointNet、GNOT。
- DrivAerStar 随机划分：2,000 train / 201 val / 1,400 test，单位明确为车辆，不是表面单元；列表相互不交叠。
- 另有 body-style 留出与 CAD 外推：
  - leave-E 2,000/200/510
  - leave-F 2,000/200/480
  - leave-N 2,000/200/410
  - car-size extrapolation 2,000/200/2,788
  - trunk-lid-x extrapolation 2,001/200/2,794
- DrivAerML：使用 NVIDIA 旧训练划分与 48 辆评估车；训练归一化与 checkpoint 选择均不使用这 48 辆。
- 主要结果：轮区压力 RMSE 比全表面高 21%–79%；DrivAerML 中只有 4.3%–17.3% 的 cellwise absolute drag error 留在净阻力误差；在 1,400 辆 DrivAerStar 测试车上，轮区引导相对全表面加权控制降低轮压误差 2.58%–2.86%，轮力误差 3.68%–4.97%。

### 数据、版本、许可与覆盖

1. **DrivAerStar（旧数据）**
   - 官方项目称 12,000 个 CFD 仿真、3 种车尾样式、20 个 CAD 参数，约 20 TB，CC BY-NC-SA 4.0：
     - https://drivaerstar.github.io/
     - https://huggingface.co/datasets/drivaerstar/DrivAerStar-Review
   - 但可直接看到的 Review 发布页只列 1,250 rows / 176 GB；另一个 gated 主卡元数据写 `cc-by-nc-4.0`，与项目/Review 的 CC BY-NC-SA 4.0 冲突。
   - 因此不能把“12,000 全量、可自由下载、CC BY-NC-SA”作为一个已冻结可访问版本陈述，也不应再分发子集。论文所用 3,601 辆随机划分明显超过 1,250-row Review 子集，需核对实际访问层。

2. **DrivAerML（旧数据，当前官方发布）**
   - 500 个设计，当前完整公开 484 个 case，约 31 TB；每 case 约 1.4 亿 volume cells、880 万 surface points；CC BY-SA 4.0。
   - 当前固定 revision：`7a5c0948ce27be709b1116a3a190f806e7a8f79f`。
   - 2026-08-17 增加官方确定性划分；当前 full 为 400/34/50，四个 OOD 划分均为 339/48/97。
   - 官方入口：
     - https://fluidsbench.org/datasets/drivaerml/
     - https://huggingface.co/datasets/neashton/drivaerml/blob/main/README.md
     - https://huggingface.co/datasets/neashton/drivaerml/blob/main/splits/README.md
   - **关键版本隔离**：AeroPartBench 用 NVIDIA 的 48-eval 旧协议；不能用 2026-08-17 的 50-test/97-OOD 新划分替代，二者须分开标注。

### 泄漏与可复现风险

- DrivAerStar 列表按 vehicle ID 不重叠，避免直接车辆/表面单元泄漏；但随机划分仍共享同一参数化生成器与车身族。论文同时报告 body-style 留出与 CAD 外推，可作为更强泛化检查。
- 论文明确说 continuation studies 重用“先前已检查”的 1,400 测试车辆；因此后续损失/控制开发存在 test-feedback 风险。主表初始比较可保留，但续训结论应标风险。
- DrivAerML 的 48 辆评估真值是公开的；论文声明不进入归一化和 checkpoint 选择，但不能排除研究迭代中的人为检查反馈。
- bootstrap 以车辆为抽样单位并固定模型权重；置信区间不覆盖训练随机性。不能将其解释为训练运行总体不确定度。
- 六个已发布架构在 DrivAerML 上的共同协议结果并非全部复现原论文数值，例如 X-MeshGraphNet 0.2704 vs 0.14、DoMINO surface 0.1859 vs coupled 0.10；作者明确称并非 matched reproduction。

### 建议落库措辞

- 类型：新论文 + 旧数据，不新增数据集实体。
- 数据可访问性：链接两个官方入口；DrivAerStar 标“全量许可/访问层冲突待核，不再分发”；DrivAerML 标“当前官方 484-case revision 可访问，但论文实验绑定旧 NVIDIA 48-eval 协议”。
- 原始数据：体量为 20 TB/31 TB 级，且 DrivAerStar 存在 gated/许可冲突；本轮不提取、不再分发。
- DOI：只写 arXiv DOI，注明 pending；不要编造期刊 DOI 或把未来卷期当发布日期。

## B. 暂缓：AnyH

### 已核事实

- arXiv `2612.04360v1`，2026-12-02 18:59:51 UTC，CC BY 4.0。
- 三个 backbone：A2A、Consistency Policy、π0.5；仿真和 Franka 实机。
- 所有仿真主表每 cell 300 rollouts；Square 的 specialist 与 AnyH 使用 3 个种子 42/43/44，共 15 个 seed-horizon 对比单元；其他多数 sweep/ablation 仅种子 42。
- 运动输送带：4 个速度 × 3 个延迟 = 12 cells，每 cell 300 rollouts；two-signal controller 的 leave-one-cell-out 校准每个 horizon 实际用 300×11 episodes，校准代价很高，不能描述成完全零样本选择器。
- 实机：8 个任务、15 Hz，延迟拨盘 59/60；最佳固定 horizon 51/60。
- 作者项目页公开 A2A 训练/评估命令：
  - https://enderfga.cn/AnyH/
  - https://arxiv.org/html/2612.04360v1

### 阻断点

- 训练使用 robomimic multi-human / proficient-human demonstrations，但论文和项目页没有把精确数据 release、revision/hash、许可绑定到每个实验代际（Base/Full/Strong/Retrained）。
- 项目页只明确承诺 A2A 路径的训练、rollout 与 controller；不能据此声称三 backbone、输送带和实机全部可一键复现。
- 同一固定 initial-state bank 在方法/水平间共享，利于配对比较，但结果不代表独立初始分布；需在条目中写清实验单位是 rollout，且同一初态跨方法相关。
- 所以现阶段不满足主清单对“原始数据版本、许可、可复现实验信息”的完整要求。

## C. 暂缓：Crashtral

### 已核事实

- arXiv `2612.04257v1`，2026-12-02 18:02:05 UTC，CC BY 4.0；没有出版商 DOI，只有 pending 的 arXiv DOI。
- Armadillo/Crashtral：29M、358M、1.48B 参数；约 40k 仿真用于 8 车预训练，完整语料 55,049 个 accepted simulations，10 个 public base vehicles；约 1.2×10^7 CPU core-hours。
- 细网格 Large 2：303 个仿真，11,558,022 nodes；250 train/46 test。以 10 个 fine-tune 仿真达到 3% displacement error，scratch 曲线估计约 180，因此“至少 18×”，不是精确测得的 18×。
- 语料由公开 CCSA/NHTSA 基础有限元车型经几何、厚度、材料、连接件扰动后重新仿真；公开的是基础车型，不等于 55,049 个派生仿真已公开。
- 官方全文：https://arxiv.org/html/2612.04257v1

### 阻断点

- 本次未找到作者/机构发布的 55,049 仿真原始语料下载页、版本、许可和校验和；因此不满足“可访问原始数据”。
- 论文写“We release the model weights”，但本次未找到可核验权重文件、固定 revision 和权重许可；Mistral 新闻页尚无法形成可检查的下载证据。
- 分割：论文给出若干目标的 train/test 规模，但没有把整个 55,049 语料的可下载 split manifests 冻结发布。
- 安全边界：单一 56.3 km/h 全正面刚性壁工况、公开旧车型、简化材料/连接件、无乘员假人/电池包；与 LS-DYNA 的校核只覆盖两个基础车型。结果不能表述为法规认证或实车验证。

## D. 方向覆盖与 future-issue 检查

- 机械：AeroPartBench 是本次唯一建议升级的主清单候选；Crashtral 因数据不可访问暂缓。
- 机器人：AnyH 与 StageCraft 都有实际实验，但数据/发布版本与许可闭环尚未全部完成；暂不升级主清单。
- 机电一体化：本次复核扫描未发现比上述更强且同时满足原始数据、许可和版本冻结的新条目。
- 智能制造：本次复核扫描未发现截点后新的、同时具备公开原始数据与可核对 AI 实验的独立条目。
- 所有候选按 arXiv v1 提交时间或官方数据 revision 判断；未把期刊 future issue、online-first 卷期或站点抓取日误当首次公开日。

## 推荐给主代理的合并动作

1. 若本轮需要实质新增，优先加入 AeroPartBench 的 P-only 条目。
2. 不为 AeroPartBench 新建 DrivAerStar D 条目，除非另一个代理核到与论文 3,601+ 车辆划分一致的官方可访问 release、精确许可和 revision。
3. DrivAerML 如已有条目，只补充“当前 484-case revision 与论文旧 48-eval 协议不同”的版本注释，避免重复计数。
4. Crashtral、AnyH、StageCraft 留在 deferred；后续只有在官方数据/权重固定版本与许可出现后再复核。
