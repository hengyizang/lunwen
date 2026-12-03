# APRO / *Measuring Agentic Physical Reasoning* 独立复核

## 结论

**建议纳入，但必须以“公开、模拟器驱动、仅评估的机器人 VLM 基准”纳入，不能写成真实机器人数据集，也不能把 Hugging Face 的 `train` 标签解释为训练划分。**

该候选满足主清单的最低硬条件：有可核对的 6 个 VLM 实验、480 个公开评价 item、可访问的作者数据发布页、固定版本、明确的 MIT 元数据、逐任务规模、闭环模拟器执行以及公开的模型输出。其主要边界是：所有 gold/scene 均公开、没有隐藏测试集；11 个概念任务被包装为 12 个 config；6 个主模型并未形成“6 模型 × 11 任务”的完整矩阵；实验完全在模拟器中；代码/环境和商业 API 版本不足以保证逐比特重现。

## 1. 论文时间与标识

- 题名：*Measuring Agentic Physical Reasoning*
- 作者：Heekyung Lee、Zirui Wang、Fiona Ryan、David M. Chan、Trevor Darrell、Yutong Bai；论文署名机构为 UC Berkeley。
- 标识：`arXiv:2612.03204v1 [cs.CV, cs.RO]`，无 DOI。
- arXiv PDF 页眉明确写 **2 Dec 2026**；arXiv 新论文列表/外部索引在 2026-12-03 出现。主清单应把 2026-12-02 作为 v1 首次提交/公开日期，不得把 12 月 3 日列表日期或任何未来会议期号当作正式出版日。
- 论文公开入口：[arXiv 摘要](https://arxiv.org/abs/2612.03204)；[PDF](https://arxiv.org/pdf/2612.03204)。

数据发布时间早于论文：作者 Hugging Face 仓库初始 commit 为 `8210c727…`，时间 2026-11-30 19:43:43 UTC；数据上传为 20:03:48 UTC；MIT 元数据为 20:15:12 UTC；指定复核 revision `61aec21c9abb289e7da04ad11a7d67c245b57462` 于 2026-11-30 22:45:14 UTC 加入论文输出。在上海时间均为 2026-12-01。故应标为“数据首次公开 2026-12-01（上海日期）；论文 v1 2026-12-02”。

## 2. 480 items、11 tasks 与 12 configs 的核算

论文 Table 1、作者数据卡和 Hugging Face Dataset Server 的行数一致：

| Regime | 概念任务 | Config | Items |
|---|---:|---:|---:|
| R1 推断物理属性 | 4 | R1-1…R1-4 | 4×50 = 200 |
| R2 从经验预测 | 3 | R2-1…R2-3 | 3×50 = 150 |
| R3 主动物理交互：平衡、推动 | 2 | R3-1、R3-2 | 2×50 = 100 |
| R3 低层工具操控 | 1 | R3-3-sharpa、R3-3-franka | 10+10 = 20 |
| R3 高层工具操控 | 1 | R3-4 | 10 |
| **合计** | **11** | **12 configs** | **480** |

因此“11 tasks / 480 items”属实；“12 configs”也属实，并不矛盾。差异来自同一个 R3-3 低层工具任务在 Sharpa 与 Franka 两种 embodiment 下各有一个 config。不能把它描述成 12 个独立任务。

R1/R2 每行包含 `answer`、渐进证据 `steps` 和嵌入图像；R3 没有静态 `answer`，由模拟器执行 episode 后计分，行内 `scene` 保存重建场景所需的隐藏参数。模拟器覆盖 MuJoCo、Isaac Sim 和 OmniGibson；真正的闭环动作实验主要在 MuJoCo 中运行。**这是真实执行的 AI-模拟器实验，不是物理机器人硬件实验。**

## 3. 数据版本、体量与许可

固定 revision：[`61aec21c9abb289e7da04ad11a7d67c245b57462`](https://huggingface.co/datasets/Kyunnilee/APRO/tree/61aec21c9abb289e7da04ad11a7d67c245b57462)

- 12 个 Parquet：合计 **689,859,353 bytes**。
- `paper_outputs/apro_paper_outputs.zip`：**110,543,607 bytes**；LFS SHA-256 `96d16d0bda3a19321eda1e25fe6343436a7c0a2fd773e2c1157e056fdabe72a9`。
- 全 revision 可见文件合计 **800,409,085 bytes**（约 800.4 MB，763.3 MiB），共 15 个文件：12 Parquet、输出 ZIP、README、`.gitattributes`。
- Dataset Card、Hub tags 均声明 **MIT**；任务类别为 visual-question-answering / robotics，语言为 English，规模标签为 `n<1K`。

许可边界：MIT 是作者数据仓库的明确元数据，可作为再利用许可记录；但论文和数据卡没有逐项列出 Isaac Sim / OmniGibson 场景资产的来源与第三方资产许可清单。若实际再分发嵌入图像，应保留作者归属与 revision，并把“第三方模拟器资产的逐项 provenance 未给出”列为许可审计残余风险，不能由一个顶层 `license: mit` 自动推断所有上游资产均无额外条件。

公开核验入口：

- [作者数据卡](https://huggingface.co/datasets/Kyunnilee/APRO/blob/61aec21c9abb289e7da04ad11a7d67c245b57462/README.md)
- [固定 revision 文件树](https://huggingface.co/datasets/Kyunnilee/APRO/tree/61aec21c9abb289e7da04ad11a7d67c245b57462)
- [Dataset Server splits](https://datasets-server.huggingface.co/splits?dataset=Kyunnilee%2FAPRO)
- [Dataset Server info](https://datasets-server.huggingface.co/info?dataset=Kyunnilee%2FAPRO)
- [Hub revision metadata API](https://huggingface.co/api/datasets/Kyunnilee/APRO/revision/61aec21c9abb289e7da04ad11a7d67c245b57462)

## 4. 六模型实验是否真实、是否完整

论文主实验确实评价了 6 个 VLM：

1. GPT-6 Sol
2. Gemini 4 Argon
3. Gemini 3.8 Flash
4. Claude Opus 5.5
5. Qwen3.5-27B
6. Qwen3.5-9B

R1/R2 的 7 个任务对这 6 个模型均给出逐任务结果。例：R1 cup capacity 的 images-only 分数为 40/48/34/50/24/30%；加入全部 oracle evidence 后分别变为 82/72/64/84/62/54%。论文报告六模型 R1 平均准确率由 49.2% 升至 63.1%（+13.9 points）。R2 push prediction 中，论文称所有模型在足够 prior trials 下达到 90% 峰值，但 seesaw 上增加 trial 并不总能提高表现。

R3 是真正闭环的模拟器实验：模型生成 JSON 动作或 Python robot-API 代码，执行、观察反馈再调整。工具任务 Table 4 报告每种机器人/控制接口 10 个任务：例如 Sharpa 高层 skills 下 Gemini 4 Argon / GPT-6 Sol / Qwen3.5-27B / Qwen3.5-9B / Claude Opus 5.5 分别完成 8/6/1/0/8 个；Sharpa 低层 joints 为 6/0/0/0/4。论文还指出失败后的下一次尝试只有 15–26% 取得进展。

但是必须修正两个容易误写的点：

- **不是六个模型都跑了全部 11 个任务。** R1/R2 为 6 个主模型；R3 principle-discovery 只运行两种 proprietary + 两种 open-weight；tool manipulation 为 5 个模型，Gemini 3.8 Flash 不在该表。
- 附录另列 DeepSeek-VL2，但它是补充比较，不属于论文所称六模型主均值。

R1/R2 主表使用 Gemini 2.5 Flash 作为文本 judge 处理格式差异，同时附录提供 exact-match 与 10,000 次按 50 个 item bootstrap 的 95% 区间，减轻但不能消除 judge 依赖。

## 5. Split 与“evaluation-only”判定

Dataset Server 显示 **12 个 config 都只有一个名为 `train` 的 split**；没有 `validation` 或 `test`。数据卡示例也使用 `split="train"`。

这里的 `train` 是 Hugging Face 数据装载的结构标签，不是论文的训练集：

- 论文始终称其为 480 个 **evaluation items**；
- 被测模型没有在 APRO 上微调，实验是直接推理/API 或本地 vLLM 运行；
- 全部题目、答案、场景隐藏参数与图片均公开；没有隐藏测试服务器或 private holdout。

主清单应写：**“only split exposed by HF: train; intended use: evaluation-only; no official train/validation/test partition.”** 不得把 480 条拿来训练后仍在同一 480 条上报告 APRO 分数，也不得根据这 480 条选择 prompt/超参数后把成绩称为独立测试结果。

## 6. 重复、统计单位与污染风险

### 已知的结构性重复

- R1 的同一个 item 有 4–5 个 evidence step；这些请求共享场景、答案和大量相同图像，只是逐步加入 simulator 参数。它们是**配对条件**，不是 4–5 个独立样本。
- R2 的同一 item 在不同 step 中逐步加入同一 setup 的 earlier trials；同样不是独立样本。
- R3 工具操控把同一组 10 个高层任务跨 Sharpa joints、Sharpa skills 和 Franka joints 等接口比较；这些是跨 embodiment/control-interface 的配对任务，不能把 30 次运行当成 30 个独立任务语义。
- 论文的 bootstrap 单位是每任务 50 个 item，而不是 evidence step；这是正确方向。R3 工具实验每接口只有 10 个任务，比例变化一个任务就是 10 个百分点，证据精度有限。

作者未公布跨 config 的图像/场景近重复哈希审计，数据卡也没有 duplicate manifest。因此除上述设计内重复外，不能断言不存在模板、资产或物理参数上的近重复。

### 污染风险

- 对论文当前报告而言，APRO 数据在 2026-11-30 UTC 才公开、论文两天后提交，直接背题污染对这些已完成运行不太可能，但商业模型训练截止和具体 checkpoint 未披露，不能形式上证明零污染。
- 所有 gold、prompts、scene JSON 与图像现已公开；未来模型、检索增强系统或人工 prompt 调优很容易接触。APRO 没有私有 holdout，因而未来成绩的训练污染风险很高。
- 基准使用通用 MuJoCo / Isaac Sim / OmniGibson 资产和常见物理任务；模型可能已见过相似模拟器资产或任务模板。即使没见过 APRO 行，也存在任务族/资产层面的相似性污染。

## 7. 代码与复现边界

论文首页明确链接并声称公开 evaluation code、dataset 和 paper reasoning traces：

- 数据：[Kyunnilee/APRO](https://huggingface.co/datasets/Kyunnilee/APRO)
- 代码（仅作为论文声明的复现入口）：[Kyunnilee/apro](https://github.com/Kyunnilee/apro)
- 作者项目说明：[APRO project/blog](https://kyunnilee.github.io/blog/2026/apro/)

可复现优势：

- 固定数据 revision、12 个任务文件、公开 gold/scene、完整 paper outputs ZIP；
- 论文给出主 prompts、judge prompt、robot API、Qwen3.5 本地推理参数（temperature 1.0、top-p 0.95、top-k 20、presence penalty 1.5、max 32,768 tokens）及 R3 接口说明；
- R1/R2 可从公开回答重新算 exact-match，R3 可由模拟器执行评分。

不可忽略的边界：

- 数据卡中的命令仍写 `git clone <code repo>` 占位符，数据 revision 没有绑定 code commit、容器镜像或依赖锁文件；固定数据不等于固定执行环境。
- proprietary 模型经 OpenRouter 调用，论文给出模型名但没有 provider route、API snapshot 或模型 checkpoint hash；后续同名端点可能变化。
- Qwen3.5 使用随机采样，但论文没有报告按固定 seed 的多次独立推理；95% bootstrap 反映 item 抽样不确定性，不是解码重复性。
- Isaac Sim 只在参考文献中明确为 6.0.1；MuJoCo、OmniGibson、GPU/CUDA/vLLM 精确版本和完整硬件环境在论文中没有形成可锁定清单。
- R3 需要完整 simulator、robot API 与资产；HF 数据本身不能单独重放闭环实验。MIT 数据和输出 ZIP足以审计输入/已有输出，但不等于一键重现实验。
- 商业模型输出可核验但不可本地重现；因此整体复现等级应标 **“公开数据、输出与评估代码；静态评分高度可复核，闭环与商业 API 结果部分可复现”**。

## 主清单建议措辞

> APRO（arXiv:2612.03204v1）是 2026-12-02 首次公开论文对应的模拟器驱动机器人 VLM 评价套件；固定 HF revision `61aec21…` 含 480 evaluation items、11 概念任务/12 configs、约 800.4 MB（含 110.5 MB 论文输出），MIT。论文对 4 个 proprietary 与 2 个 open-weight VLM 做了 R1/R2 静态/渐进证据和 R3 闭环模拟执行实验，但并非六模型覆盖全部任务。HF 仅暴露名为 `train` 的结构 split，实际是 evaluation-only、无官方 val/test 或隐藏 holdout；同 item 的 evidence steps 与跨 embodiment 工具任务是配对重复，未来模型存在显著公开基准污染风险。实验完全在模拟器中，不是实物机器人验证。

