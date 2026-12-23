# Vibro-Sense：机器人手部振动触觉定位与轨迹跟踪审计

审计日期：2026-12-23（Asia/Shanghai）
状态：候选级完整证据审计；暂不分配正式 P/D 编号，不修改核心索引。
研究方向：AI × 机器人 / 机电一体化 / 触觉与振动感知。

## 结论

Vibro-Sense 是一个有实际机器人实验、公开模型训练代码和公开数据包的强候选。作者在 2026-11-28 的 arXiv v2 中更新论文；作者主页当前将其列为 Robotics and Autonomous Systems 论文，并给出 DOI 10.1016/j.robot.2026.105871。期刊卷期为 2027 年 2 月（vol. 208），不能把未来卷期日期当作首次公开日期。论文首次公开仍是 2026-01-28（arXiv:2601.20555 v1）。

官方 Hugging Face 数据页目前标注 MIT，显示总文件体积 1.46 TB；数据卡称包含完整数据，格式为 WebDataset，提供 processed datasets。公开代码仓库包含 Hydra 配置、AST/ResNet/ViT 等模型、训练脚本、环境文件及评估管线。由于数据极大且当前 HF Dataset Viewer 对 split 返回 RowsPostProcessingError，本轮没有下载任何数据，也没有声称完成文件级完整性或 SHA-256 验证。数据页没有给出不可变语义版本或完整固定 revision；因此先以候选审计记录，待固定数据快照和文件清单核验后再考虑正式 D 编号。

## 论文与版本时间线

- 论文：Wadhah Zai El Amri、Nicolás Navarro-Guerrero，Vibro-Sense: Robust Vibration-based Impulse Response Localization and Trajectory Tracking for Robotic Hands。
- arXiv DOI：10.48550/arXiv.2601.20555。
- arXiv v1 首次提交：2026-01-28。
- arXiv v2：2026-11-28（版本记录）。
- 期刊 DOI：10.1016/j.robot.2026.105871。
- 作者主页列为 Robotics and Autonomous Systems, vol. 208, 105871, 2027；主页将论文标记为 Full Paper Open Access / CC BY 4.0，并列 November 2026。当前可核对的公开作者页面没有给出独立的正式 online-publication 时间戳，因此不把 2027 年 2 月卷期当作首次发表时间。
- 数据集：Hugging Face wzaielamri/vibrosense；数据卡 front matter 标注 license: mit，当前页面显示 1.46 TB。数据卡没有公开固定数据版本号；README 的可见提交 a4f65fc 是 README 文件提交，不足以作为整个数据集不可变快照 ID。

## 设备、数据与单位

- 机器人手：Seed Robotics RH8D，19 DoF、8 个电机。
- 传感器：7 个 Harley Benton CM-1000 接触式麦克风。
- 冲击响应定位：UR5e + solenoid，四种压头材料（soft plastic、hard plastic、wood、metal），约 65,000 个独立样本；原始信号 50 kHz，处理为 20 kHz；每次录音 500 ms，模型使用 200 ms 窗口。
- 轨迹跟踪：每种压头材料 40,000 strokes（手开启、固定位置，共 160,000）；另每种材料 20,000 次交互（手在随机位置运动，共 80,000）。论文称每次 stroke 1–10 s。合计 240,000 条轨迹/交互记录，不应将它们与 65,000 个定位样本混为一个统一统计单位。
- 另有对象分类数据（3 麦克风）和基于定位数据的材料识别数据；论文/数据卡未给出这两项可直接核对的独立总样本数。
- HF 页面总文件体积：1.46 TB；该值为数据仓库体量，不是样本数。
- 数据卡说明文件为 WebDataset 格式，目录包括 localisation/、quickdraw/、quickdraw_testset/、objects/。数据卡明确称提供 processed data；本轮没有确认原始 ADC 波形是否全部保留。

## 实际 AI 实验与评估

模型为七通道输入的 Audio Spectrogram Transformer（AST）：同步七麦克风 spectrogram 沿 channel 维堆叠为 7×T×F；12 transformer blocks；kernel 16、stride 10；batch 128；MSE；Adam lr 0.0007；cosine schedule + 1% linear warmup。

### 冲击定位

- 10 个随机种子。
- leave-one-material-out：每次将一种压头材料整体留出，其余三种训练。
- 平均欧氏定位误差（mm）：metal 3.460 ± 0.681；soft plastic 4.943 ± 0.799；hard plastic 5.391 ± 0.785；wood 5.823 ± 1.361。
- 注意：前面的超参数搜索已使用 soft-plastic interactions 作为 held-out test/validation 情境，随后主表又报告 soft-plastic leave-one-material-out。若同一批样本或同一测试域被用于选频率/STFT配置，soft-plastic 主表结果可能带有模型选择污染；需对照 v2 的完整实验记录与 split manifests 才能排除。

### 轨迹跟踪

- 同样按压头材料做 leave-one-material-out。
- Quick, Draw! 的 345 类按 276 train / 35 validation / 34 test 划分。
- 固定手位置时的平均误差：metal 3.696 mm；soft plastic 3.472 mm；hard plastic 2.692 mm；wood 2.226 mm。
- 随机运动条件误差显著升高：metal 10.818 mm；soft plastic 12.946 mm；hard plastic 12.418 mm；wood 9.911 mm。
- 固定+运动混合条件：metal 5.639 mm；soft plastic 7.297 mm；hard plastic 6.752 mm；wood 4.830 mm。
- 各结果为 10 seeds 的均值及标准差（论文表格）。
- 训练/测试按 Quick Draw 类别划分，但仍需核对 stroke 实例是否在不同 split 重复、以及同一绘图轨迹的切片是否跨 split；应按完整 source drawing/stroke/collection session 分组。

### 自运动噪声检测

作者主页摘要报告加入移动手部 no-contact recordings 后，外部接触检测准确率 99.0%，false-positive rate 0.2%。该指标与定位误差是不同任务/指标，不可混用。当前公开摘要未给出检测数据的样本单位、正负类数量、时间连续留出协议和置信区间，需从 v2 补充材料/代码配置进一步确认。

## 复现与泄漏风险

优点：
- 作者 GitHub 提供 Hydra 配置、训练入口 train_network_localisation.py、train_network_material.py、train_network_quickdraw.py，环境文件和依赖清单。
- 数据卡提供任务目录和 WebDataset 格式说明。
- 论文报告 10 个随机种子、材料留出和 Quick Draw 类别划分。

尚未充分解决：
1. 数据卡当前没有完整不可变 revision / 版本号 / 文件级 manifest；1.46 TB 体量尚未本轮核验。
2. HF Viewer 当前无法展示 split，文件级可访问性虽由页面总量和数据卡支持，但没有逐文件下载验证。
3. 论文 v1 的超参数选择阶段使用 soft-plastic held-out set，随后又把 soft-plastic 作为 leave-one-material-out 测试材料；需查 v2 是否修订了这一流程。
4. 按材料留出并不等于跨机器人手、跨传感器安装、跨操作者或跨采集日泛化；实验仅使用一套 RH8D 及固定七麦克风布局。
5. 随机运动场景下误差约 9.9–12.9 mm，明显高于固定位置；静态低于 5 mm不能概括所有运动状态。
6. Quick Draw 类别拆分需确认样本级无重复，避免同一原始图样的不同笔画/增强版本跨 split。
7. 99.0% detection accuracy 的独立样本单位和类不平衡信息仍不足。
8. HF 数据卡 MIT 许可只按该数据仓库页面声明记录；论文作者页的 CC BY 4.0 是论文许可，不能替代数据许可。

## 数据再分发与本轮操作

- 仅记录官方数据入口，不下载 1.46 TB 数据。
- 未抽取、清洗或再分发任何原始/处理数据。
- 未计算本地 SHA-256；不声称有任何本地校验和。
- 暂不分配正式 D 编号，待固定数据 revision、文件清单、可访问性和许可范围复核。
- 暂不分配正式 P 编号或修改核心索引，原因是同日存在多个并行 PR 和待合并的编号分配；先保留可审计候选记录，避免与其他开放 PR 的 P/D 编号冲突。

## 官方入口

- arXiv: https://arxiv.org/abs/2601.20555
- 作者论文页: https://wzaielamri.github.io/publication/vibrosense
- 项目页: https://wzaielamri.github.io/projects/vibrosense/
- 数据: https://huggingface.co/datasets/wzaielamri/vibrosense
- 代码: https://github.com/wzaielamri/vibrosense
