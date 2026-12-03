# AI × 机械增量检索报告（上海时间 2026-12-04 02:45 批）

## 结论

- **可纳入 1 个高质量历史漏收组合项（带方法学降级标记）**：*Fracture-Bench: A Controlled Benchmark Suite for Machine Learning Surrogates in Phase-Field Fracture Mechanics*（arXiv:2611.03473v1）。论文首次公开于 2026-11-02 17:13:22 UTC；它把两个 2025 年公开的机构数据集用于 5 类 AI 模型的统一基准。此项不是 2026-12-04 01:45 之后的新发布，必须标为“旧数据 + 新论文”的历史漏收。
- **本轮未发现上海时间 2026-12-04 01:45 之后首次公开或实质更新、且满足全部门槛的机械方向条目。**
- Fracture-Bench 的数据、规模、许可、固定划分和 AI 结果均可核对；但论文明确以测试集误差决定停止/选取最佳检查点，且没有独立验证集，属于测试集泄漏。因此建议纳入资源清单，但把论文数值标成“参考上界/不可视为无偏泛化估计”，不应写成可信 SOTA。

## 建议纳入：Fracture-Bench（历史漏收，P+D1+D2）

### 论文 P

- 标题：*Fracture-Bench: A Controlled Benchmark Suite for Machine Learning Surrogates in Phase-Field Fracture Mechanics*
- 作者：Meenu Krishnan U.; Maryam Hakimzadeh; Indrashish Saha; Meer Mehran Rashid; Lori Graham-Brady; Somdatta Goswami
- 公开版本：arXiv:2611.03473v1；提交时间 2026-11-02 17:13:22 UTC
- 论文 DOI：`10.48550/arXiv.2611.03473`（arXiv DOI）；稿件页标注目标期刊 *Engineering Fracture Mechanics*，但当前没有可核对的正式出版 DOI，不能把期刊名当成已发表状态。
- 论文入口：https://arxiv.org/abs/2611.03473
- 实际 AI 实验：FNO、DeepONet、Latent DeepONet、UNet、conditional DDPM；统一在单张 NVIDIA A100 上比较字段误差、训练时间、推理时间和参数量。
- Dataset 1 结果：44 步任务中 FNO 最低测试 MSE `2×10^-6`，Latent DeepONet `7×10^-6`，UNet `10×10^-6`；22→44 步时间插值时，FNO 均值 MSE 从 `6.1×10^-5` 增至 `1.3×10^-4`，Latent DeepONet 从 `1.1×10^-6` 增至 `2.1×10^-6`。
- Dataset 2 结果：cDDPM 测试 MSE `0.45×10^-4`，UNet `2.93×10^-4`，FNO `3.85×10^-4`；对应单样本推理约 706 s、5.9 ms、0.16 s。

### 旧数据 D1（与 2026 论文分开标明）

- 标题：*Phase-Field Fracture Simulation Dataset: Hyperelastic Multi-Crack Response Under Loading and Unloading*
- 机构/版本/日期：Johns Hopkins Research Data Repository，V2；数据集首次公开 2025-01-29，ML-ready 文件更新/公开于 2025-04-24。
- DOI：`10.7281/T1XFF19O`，末位是字母 `O`，不是数字 `0`。
- 官方入口：https://archive.data.jhu.edu/dataset.xhtml?persistentId=doi%3A10.7281%2FT1XFF19O&version=2.0
- 规模/单位：1,000 个二维准静态 AT2 有限元模拟；每个 44 个加载步；统一 `128×128` 网格；固定 900 train / 100 test。ML-ready `train.npz` 19.3 GB（MD5 `b39ac223aa93abdfe2f6b8abd3e058e5`），`test.npz` 2.1 GB（MD5 `90abe10e936c3c70867b017df4bf0fd0`）；原始 `simulation_results.zip` 41.6 GB（MD5 `8007b7b1780ea6889fe4c700239064cb`）。
- 覆盖提示：原始模拟 ZIP 的机构页文件描述写“100 realizations”，而 ML-ready 固定划分是 900+100；交付时应保留这一官方描述不一致，不能声称原始 ZIP 覆盖全部 1,000 个原始网格模拟。
- 许可：CC BY 4.0。

### 旧数据 D2（与 2026 论文分开标明）

- 标题：*Crack paths in functionally graded plates: a phase-field simulation dataset*
- 机构/版本/日期：Johns Hopkins Research Data Repository，V1，2025-11-03。
- DOI：`10.7281/T1RZFI3I`。
- 官方入口：https://archive.data.jhu.edu/dataset.xhtml?persistentId=doi%3A10.7281%2FT1RZFI3I
- 规模/单位：4,000 个二维准静态 PF-CZM 模拟，四种夹杂刚度组合各 1,000；每个 31 个加载步；统一 `128×256` 网格；每组合 900 train / 100 test，总计 3,600 train / 400 test。
- 文件规模：`simulation_results.zip` 6.4 GB（MD5 `5e5923ee381b55d4852a435030acbc81`）；`train_test_data.zip` 39.7 GB（MD5 `c978f179d488389d55b5f7cc892de46e`）；`inputs.zip` 403.6 KB；`scripts.zip` 8.8 KB。
- 许可：数据 CC BY 4.0；机构 Software Description 对脚本标注 MIT。

### 划分与泄漏审计

1. 数据级划分是固定的 900/100（D1）及每夹杂组合 900/100（D2），标准化极值只由训练集计算，这一点合格。
2. **实验级泄漏严重**：论文明确写 D1 训练到“test MSE < 6×10^-5”才记录用时，并继续训练取 24 小时内最小 test MSE；D2 保留最低 test error 的检查点，且“no separate validation set is used”。因此测试集参与训练停止和模型选择。
3. 论文自己承认随机划分只测低维、稠密输入空间中的插值；D2 四类夹杂配置同时出现在训练和测试中。真正的配置泛化应按夹杂组合、裂尖区间或载荷族分组留出。
4. D2 存在小于一个网格单元的裂纹初始位置差异却产生不同裂纹路径；域平均 MSE 会掩盖裂尖/分叉失败。
5. 22→44 步实验只是同一轨迹内未见时间点插值，不是新试件、新载荷族或新几何的 OOD 泛化。

## 已提取的小型可再分发工件

- 文件：`artifacts/fracture_bench_dataset2_scripts.zip`
- 来源：https://archive.data.jhu.edu/file.xhtml?fileId=14976&version=1.0
- 官方文件 ID：14976；机构页 2025-11-03；8,988 bytes。
- 内容：`crack_tip_generator.py`、`data_plotter.py`、`pre_processor.py`（解压后共 32,550 bytes）。
- 归属：Hakimzadeh, Maryam; Krishnan, U Meenu; Brady, Lori Graham; Goswami, Somdatta。
- 许可：数据页 CC BY 4.0；机构 Software Description 标注 MIT。
- MD5：`ceb45dea98baabdd0db3ae6e7ce0228d`（与机构页一致）。
- SHA-256：`9bf87d6286e036cc2af843d61ba2265bfbc408d162f846b13fbeeccc8556b144`。

## 暂缓/排除

### Mesoscale Neural Operators（暂缓）

- 论文：arXiv:2611.19658v1，2026-11-14；800 个粗粒化 MD 函数对随机分为 200 train / 50 validation / 550 test，实际 MNO 实验及 3% 能量误差、6% 峰值力误差均可核对。
- 数据与代码入口由论文指向作者仓库，但仓库根目录没有 LICENSE，子项目也没有可核对的许可证或稳定数据 DOI/版本发布。论文的 CC BY-NC-ND 文本许可不能自动覆盖数据和代码。
- 因主清单要求明确许可与版本，暂缓至作者补充数据/代码许可和稳定快照。
- 论文入口：https://arxiv.org/abs/2611.19658

### Neural operators solve inverse problems for constitutive model discovery（暂缓）

- 论文 DOI：`10.1016/j.cma.2026.119435`；在线公开日 2026-09-24，卷 463（2027）是未来期号，不能误作发布日期。
- 3,000 个合成 FEM 模拟，2,400/300/300 train/validation/test；PANO/CANO 有实际 AI 评估。
- 作者代码/数据入口未见 LICENSE 或稳定数据 DOI，故许可门槛不满足。

### 其他排除

- 2026-12-02 的煤流 3D LiDAR 点云数据（Mendeley DOI `10.17632/zdvvwm9rss.1`）虽有 484 原始/472 保留帧和 CC BY 4.0，但数据论文没有实际 AI 模型实验，排除主清单。
- 复合梁侧扭屈曲包 DOI `10.17632/27xts4ddtx.1` 已在本地核心清单 D45，并已有 2026-12-03 的公式循环与分组留出修正，属于重复，不新增。

## 核重

- 只在上述候选经公开来源核验后，对本地核心清单执行 DOI/标题检索。
- `Fracture-Bench`、`2611.03473`、`T1XFF19O`、`T1RZFI3I` 均无命中，可作为新增。
- `27xts4ddtx` 命中 D45 及 2026-12-03 修正批，明确去重。
