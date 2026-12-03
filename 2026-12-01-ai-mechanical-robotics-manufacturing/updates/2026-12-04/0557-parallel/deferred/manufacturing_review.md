# AI × 智能制造增量核验报告（子任务 manufacturing_0557）

检索与核验时间：2026-12-04（上海日期）。本报告只把出版方、arXiv、Zenodo、Hugging Face 作者发布页作为事实证据；既有 GitHub/本地材料仅用于交付核重，不用于发现或事实认定。

## 结论

发现 **1 个可作为主清单增量的论文—训练语料—基准组合**：Pak & Barati Farimani, *Domain Adapted Large Language Models for Additive Manufacturing*（arXiv:2603.22017v2）与 `AdditiveLLM2-OA` / `Additive-Manufacturing-Benchmark`。它有真实多模态 LLM 训练与六类制造任务评估、公开训练语料和五类基准数据、明确版本/规模/仓库级许可，以及足够的训练硬件与主要超参数说明。

但应标成 **“有条件纳入 / 高泄漏与复现风险”**，不应写成干净、完全可复现的基准：训练语料许可证是 `other`，基准虽标 MIT 但含上游论文图像和学生提交；六项评估中 LPBF Peregrine 异常数据不在公开基准的五个 config 内；FDM 的 100 张评测样本、机器任务样本和 5 次 trial 的种子/抽样清单未公开；我还实测到训练语料与 melt-pool 基准存在确切 DOI 重叠。

本轮没有找到 2026-12-03/04 首次公开、同时通过全部硬门槛的智能制造数据集。AdditiveLLM2 是 2026-03/06 的“既往遗漏高质量增量”，日期必须按首次公开与版本修订分开记录。

交付前仅用既有仓库做核重：在 `2026-12-01-ai-mechanical-robotics-manufacturing` 下以 `AdditiveLLM2`、`2603.22017`、`10.57967/hf/8076`、`Additive-Manufacturing-Benchmark` 四组标识检索均为 0 命中，因此属于未交付增量；这一步不参与选题或事实判断。

## 建议主清单条目：AdditiveLLM2（有条件纳入）

### 1. 论文身份、日期与许可

- 论文：[arXiv 摘要页](https://arxiv.org/abs/2603.22017)；[v2 HTML 全文](https://arxiv.org/html/2603.22017v2)。
- 标题：*Domain Adapted Large Language Models for Additive Manufacturing*。数据卡仍保留旧题名 *AdditiveLLM2: A Multi-modal Large Language Model for Additive Manufacturing*，写索引时应以 arXiv v2 为准并把旧题名作为别名，避免误判为两篇论文。
- 作者：Peter Pak, Amir Barati Farimani（Carnegie Mellon University）。
- 首次公开：arXiv v1，2026-03-23 14:28:10 UTC；当前公开版本：v2，2026-06-08 22:41:31 UTC。Hugging Face “Published Jun 8”是 v2 时间，不能覆盖 v1 的首次公开日期。
- 论文 DOI：[`10.48550/arXiv.2603.22017`](https://doi.org/10.48550/arXiv.2603.22017)（arXiv/DataCite DOI，不是期刊 DOI）。论文许可：CC BY 4.0。

### 2. 可访问原始数据、版本、规模单位、许可

**训练语料 AdditiveLLM2-OA**

- 作者发布页：[dataset](https://huggingface.co/datasets/ppak10/AdditiveLLM2-OA)；固定 revision [`e4b36b8555f94886df3c263e2c772cb102ea23f4`](https://huggingface.co/datasets/ppak10/AdditiveLLM2-OA/tree/e4b36b8555f94886df3c263e2c772cb102ea23f4)。
- 创建 2026-03-19 16:07:36 UTC；最后修改 2026-03-25 13:38:07 UTC；数据 DOI [`10.57967/hf/8076`](https://doi.org/10.57967/hf/8076)。
- 26,746,587,835 bytes；45,985 行：`text` 1,704 篇全文、`images` 24,031 个图—图注对、`vit` 20,250 个图像/VLM 合成指令样本。
- 估算 token：文本 45,839,815，图像 11,468,779，总计 57,308,594；图像 token 是每 config 抽 100 张后的估计，不应写成精确全量计数。
- 来源范围：4 本开放获取制造期刊、截至 2026-02；三个 config 在 HF 都只有名为 `train` 的 split。
- 许可证：数据卡明确为 `other`，不是统一 CC BY。每篇论文/图像应按原文章许可逐项确认；不要整体镜像或声称可统一再分发。`vit` 的描述与对话由 GPT-OSS-120B 仅基于图注生成，也不是人工真值。
- 数据质量：对全 1,704 条 text 元数据核验得到 1,692 个唯一规范化 DOI，即 12 个重复 DOI 组各重复一次；训练/验证若按 token chunk 随机切分，重复文章与同文图像可能跨 split。

**Additive-Manufacturing-Benchmark**

- 作者发布页：[dataset](https://huggingface.co/datasets/ppak10/Additive-Manufacturing-Benchmark)；固定 revision [`c98eefe7bb5315023b38f2a7f79bb0f25fdba16c`](https://huggingface.co/datasets/ppak10/Additive-Manufacturing-Benchmark/tree/c98eefe7bb5315023b38f2a7f79bb0f25fdba16c)。
- 创建 2026-02-26 22:25:36 UTC；最后修改 2026-03-11 23:43:12 UTC。
- 12,579,012,020 bytes；2,928 行，五个公开 config：
  - general knowledge multiple choice：127；
  - general knowledge short answer：127；
  - melt-pool geometry：464；
  - AM machines：298；
  - FDM defects：1,912（Cracking 472 / Layer shifting 364 / Off platform 91 / Stringing 447 / Warping 538）。
- 数据卡仓库级许可：MIT。但课程作业/学生提交、Hu et al. 图像、机器产品图与 MeltpoolNet 派生数据的上游权利并未逐项映射到卡片；交付时宜保留官方入口，局部再分发只选经过审慎核验的小型表格。
- 所有五个公开 config 在数据卡都只有 `train` split；这是存储 split，不是论文评估划分。论文另有第六项 Peregrine LPBF anomaly task，但当前公开数据卡/文件树没有对应 config，故公开覆盖不完整。

### 3. 可核对的实际 AI 实验

- 基座：Gemma 3 12B（pretrained 与 instruction-tuned）、Qwen3-VL 8B IT、Gemma 4 31B IT。
- 三阶段训练：文本 DAPT → 图像 DAPT → 视觉指令微调（VIT）；LoRA rank 16、alpha 32，作用于 self-attention 的 q/k/v/o projections；每阶段 3 epochs；3× NVIDIA A6000；每阶段约 36 小时。
- 文本训练按 2,048-token chunk，95% train / 5% validation。论文没有说明是否按文章/DOI group 后再切分，也没有公开随机种子。
- 六类评估：127 道 AM 多选；127 道短答（GPT-OSS-20B 按 rubric 评分）；melt-pool 长/宽/深回归（RMSE，单位 μm）；100 张 FDM 缺陷图分类；AM 机器识别；Peregrine LPBF anomaly 多标签分类（F1）。每个阶段做 5 trials。
- 可核对结果：Gemma-3-12B-IT 的 AM 多选约从 88% 提高到 93%；VIT 版本在 LPBF anomaly 与 machine identification 最好，但 FDM defect 例外；仅 text-DAPT 的 melt-pool RMSE 最好，继续图像 DAPT/VIT 后 RMSE 反而升高；Gemma-4-31B-IT 的短答得分超过 75/127，而其他模型约 15/127；论文明确报告 image-DAPT 在 defect/anomaly 任务上会显著退化。
- 结果图没有公开逐 trial 数值表，正文多用“around/upwards”；主清单应保留近似符号，不要伪造更多小数位。

### 4. 留出、实验单位与泄漏审计

- **训练验证泄漏**：95/5 是 token chunk split；没有 article/DOI 分组说明。同一文章的连续文本、图、图注和合成问答可能进入两边，验证 loss 不能当作未见文章泛化。
- **基准训练污染（实测）**：固定 revision 的 1,704 个 OA text 元数据与 464 行 melt-pool 表做 DOI 规范化精确匹配，51 个 benchmark source DOI 中有 2 个也在 DAPT 训练语料；对应 18/464 行：
  - `10.1016/j.addma.2019.04.021`：14 行；
  - `10.1016/j.addma.2020.101084`：4 行。
  因而 melt-pool 结果不是完全未见文献评估。审计证据见 `additivellm2/doi_overlap_audit.json`。
- **工件/批次单位**：FDM 图像来自人为引入 5 类缺陷的打印过程，但公开数据卡不提供打印件 ID、build ID 或 machine/run 分组；论文只说从 1,912 张中给 LLM 100 samples，未给抽样清单。图像级随机抽样可能让同一工件/视频邻帧跨比较条件。
- **机器图像单位**：298 条机器目录记录，论文评分将 process 占 50%，manufacturer/name 各占余下权重；没有公开固定 test subset/seed。
- **Peregrine 单位**：按 layer image 做 anomaly F1，但公开 benchmark 缺该 config；无法核对 build-level 留出，邻层泄漏风险未知。
- **评分器偏差**：短答把 GPT-OSS-20B 同时作为 judge；论文未给人工一致性、judge seed/temperature，127 分不等同于客观准确率。

### 5. 复现性边界

公开了论文、两套数据、三阶段顺序、LoRA 参数、epochs、硬件/时长、主要任务和指标；足以复核“真实做过 AI 实验”。但截至核验时，作者的官方 HF collection 只有论文和两套数据，没有训练后权重；公开 benchmark 文件不含 Peregrine config；没有逐 trial 输出、固定 prompt 集、随机种子或 FDM 100 样本清单。论文引用了外部代码库，但按本任务规则不能把 GitHub 当作事实证据。因此评级建议：**数据公开 B+；实验复现 C；泄漏风险高**。

## 实际提取、清洗与校验和

为避免再分发许可证为 `other` 的 26.7 GB OA 训练语料，本轮没有镜像其全文或图像。只对 MIT 标记 benchmark 的两个小型表格做了固定 revision 抽取：

- [`additivellm2/general_knowledge_multiple_choice.cleaned.csv`](additivellm2/general_knowledge_multiple_choice.cleaned.csv)：127 行，SHA-256 `1f4755ad4aa1a8c131e1f598a5a75640af692c65a403eaa5cf5dc3450f2fb2dc`。
- [`additivellm2/melt_pool_geometry_prediction.cleaned.csv`](additivellm2/melt_pool_geometry_prediction.cleaned.csv)：464 行，SHA-256 `2731095e81bfe7841cb52ed2013ffe9ddf37d04a3f541c66435e72db50c24db8`。
- [`additivellm2/PROVENANCE.md`](additivellm2/PROVENANCE.md)：来源、固定版本、清洗规则、原始文件校验和、缺失值与重复检查。
- [`additivellm2/release_metadata.json`](additivellm2/release_metadata.json)：两套发布的 revision、时间、bytes、rows、license。

清洗只做字符串去空白、choices 的确定性 JSON 序列化、DOI resolver 规范化，并删除 melt-pool 表两个全空 `Unnamed` 导入列；未插补、未重标、未单位换算。短答 parquet 含 student submission 文本，尽管仓库卡标 MIT，本轮不把它作为再分发产物。

## 暂缓候选（不要进入主清单）

### CRAFT-AD：证据很强，但没有公开论文全文

- 官方记录：[Zenodo 21856512](https://zenodo.org/records/21856512)，DOI [`10.5281/zenodo.21856512`](https://doi.org/10.5281/zenodo.21856512)，创建/修改 2026-08-09，记录级 CC BY 4.0，无正式 version 字段。
- 官方包含可运行代码、Caxton 小数据、UCI SECOM/AI4I 获取脚本、固定 checksum 与结果 JSON；实际结果包括 preprocessing leakage 使 SECOM F1 从 0.034 跳到 0.992、跨域直迁移 F1 0.127/0、few-shot S→C k=5 ΔF1 −0.465（50/50 次为负）、AI4I L→M k=5 ΔF1 +0.496。
- 但是 README 只写 “Submitted to Journal of Intelligent Manufacturing”，没有可核对的公开论文/预印本 DOI 或全文。当前只能作为可复现 artifact/待发表研究，不满足主清单“公开研究正文 + 数据”组合。官方 zip SHA-256 `99b48312e3503c1c06b5b46de07767c22bd4777e0ac9ba419eb52d7170b9ea53`。

### CoinDefect6k：只有数据，无真实 AI 实验论文

- [Zenodo 18773634](https://zenodo.org/records/18773634)，v1.0.0，2026-02-25；6,003 张 512×512 RGB：train/good 4,243，test/good 1,061，test/bad 699；约 2.4 GB。
- 未找到与该固定 release 绑定、给出模型/指标/split 的公开论文，暂缓。

### SoliDAIR：数据已发，但缺固定 release 的 AI 结果闭环

- [Zenodo 22300180](https://zenodo.org/records/22300180)，v1，2026-09-04 创建、2026-09-18 修改；`production_data.csv` 约 137.7 MB，`simulation_data.csv` 约 50.5 KB。
- 发布说明面向 hybrid AI，但未找到以此 release 做实际训练/评估、报告 split 与指标的公开论文；暂缓。

### Digital Machining Database：数据库论文，不满足实际 AI 实验门槛

- DOI [`10.1016/j.mfglet.2026.07.065`](https://doi.org/10.1016/j.mfglet.2026.07.065)。可访问摘要显示是确定性数字加工数据库/仿真资源描述；未发现该论文内有可核对 ML 模型、基准和评估结果，暂缓。

## 交付建议

若主智能体纳入，建议把论文和数据拆成两个索引事实：

1. 论文首次公开 2026-03-23、v2 2026-06-08；
2. benchmark 创建 2026-02-26、更新 2026-03-11；OA 训练语料创建 2026-03-19、更新 2026-03-25。

同时必须在条目正文显式写出：`license=other`（训练语料）、MIT 只是 benchmark 仓库级声明、五个公开 config 全部只有 `train`、公开数据缺 Peregrine 任务、melt-pool 有 18/464 行对应的 2 个 DOI 与训练语料重叠。这样才符合“旧数据配新论文分开”“核对版本/留出/单位/泄漏”的要求。
