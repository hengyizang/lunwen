# AI × 机器人增量候选：PhysiOmniDuplex-Bench

## 纳入结论

**建议纳入，但必须标为“服务机器人交互的受控视听回放评测”，不能写成真实机器人闭环控制基准。** 论文比较了五个实时多模态服务并给出多类量化实验；公开数据集可匿名访问，含固定修订、原始媒体、病例 JSON、评分材料和许可。论文也明确说明当前不覆盖轨迹跟踪、导航等低层运动控制，物理机器人闭环执行仍是未来工作。

## 版本与来源

- 论文：*PhysiOmniDuplex-Bench: A Benchmark for Embodied Interactive Agents in Real-World Physical Environments*，arXiv:2611.40424v1，首次公开 2026-11-30 04:38:42 UTC。arXiv DOI 写法为 `10.48550/arXiv.2611.40424`；未发现期刊出版方 DOI，不以未来期号充当发布日期。
- 数据：Hugging Face `AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench`；仓库创建 `2026-11-26T09:20:07Z`，最近修改 `2026-12-01T07:34:39Z`；本审计固定到修订 `fd7b058c771c852b0493cd1af450b426ae48d774`。
- 官方入口：<https://arxiv.org/abs/2611.40424>；<https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench>
- 固定修订入口：<https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/fd7b058c771c852b0493cd1af450b426ae48d774>

## 数据规模与单位

- 1,507 个 interaction sessions：198 个真实环境会话、659 个专门采集场地会话、650 个模型生成会话。
- 四大类、14 个任务族：感知、主动服务、全双工交互、任务导向交互。
- 固定修订清点到 7,837 个文件：3,547 JSON、2,542 MP4、1,506 Markdown、236 WAV、1 CSV、5 个无扩展名文件。
- `real_robot_raw_audio_video` 含 130 个受控机器人录制会话，10 场景 × 13 配置；每会话左右鱼眼视频各一份和 8 通道 WAV 一份，共 390 个原始媒体文件，官方数据卡称约 38.06 GB。论文给出这 130 会话合计 3.21 小时；视频 1920×1536、约 30 fps，音频为 8 通道、16-bit PCM、16 kHz。
- 其余数据并非全由机器人采集：529 个采集场地会话由 AI 眼镜录制；650 个会话由模型生成。这一构成必须保留，不能把 1,507 全部称为“机器人实录”。

## 可核对的 AI 实验

五个受测服务为 Qwen3.8 Omni Flash Realtime、Doubao Seed Realtime 1.3.0.0、Gemini 3.8 Live、GPT-Realtime-2.1（Azure deployment）和 MOSS Live 1.0。

- 目标定位：每系统 100 会话，IoU≥0.5 命中率分别为 Qwen 3%、Doubao 81%、Gemini 32%、GPT 20%、MOSS 59%。
- 说话人感知：同一 130 段录制以原始/降噪音频重复回放；原始音频的 mapped-speaker accuracy 最高为 MOSS 81.1%，GPT 80.6%。
- 全双工：Qwen server-VAD 的请求 timely-audio response rate 为 72.3%；Gemini 已观察回复的 median first-audio latency 为 1.03 s。论文同时报告非请求误响应、用户停顿误响应和中断取消信号率。
- 语境约束：每系统、每回放条件 400 会话，五项 0–3 分量表；但论文明确说本节 0–3 重评分的 judge 仍待核验，不能把该表当成完全定稿结果。

## 划分、泄漏与复现审计

- 数据集是公开 evaluation-only benchmark，未定义 train/validation/test 划分；因此不存在可直接复用的独立训练集。后续研究若调参或提示工程使用公开样本，必须另设封存 holdout，并按会话/场景/来源分组，不能按帧随机切分。
- 100 个 object-perception 会话来自公开 AgiBotWorld2026；650 个会话为模型生成。受测服务的训练语料不可见，无法排除对公开来源或生成模型风格的污染。
- 部分均值只对“有可评分回复”的会话计算，各模型的有效分母可能不同；Table 5 的配对覆盖尤其不均（论文指出 GPT 仅 1 个可配对样本、MOSS 11 个）。横向比较需同时报告分母和缺失回复处理。
- 论文给出 2 fps 送帧、音频采样率、VAD 阈值/静默时长、流式接口、wind-down、任务量表和聚合规则，公开数据含病例 JSON、媒体与评分材料，可复现输入和离线评分流程。
- 精确服务级结果仍受商业 API 漂移、提供方默认采样和专有 turn detection 影响；论文只报点估计，置信区间与配对统计仍列为 planned analysis。GPT-OSS-120B 用于多项自动评分，而语境约束重评分 judge 待核验，是当前最重要的复现风险。

## 许可与本地代表子集

官方数据卡声明代码和数据采用 **CC BY-NC-SA 4.0**。本目录仅保存固定修订的官方元数据、完整文件名清单、官方 README、映射 CSV，以及 18/21 个病例叶目录各一个确定性 JSON 代表样本；未再分发 38.06 GB 原始媒体。使用时须署名、限非商业用途并以相同许可共享。

- `inventory_summary.json`：固定修订文件类型与目录清点。
- `official_metadata.json`、`inventory.json`：官方 API 元数据与完整文件名清单。
- `public_sample/`：20 个实际下载文件，共 123,915 bytes（18 个 JSON + README + CSV）。
- `sample_manifest.json`：抽样规则、路径和字节数。
- `SHA256SUMS`：本目录审计文件的 SHA-256。

## 本轮拒收

- SAGE-LabBench：有论文和模型结果，但未核到公开原始数据入口/许可，暂缓。
- RobotZero：公开页写代码/模型将发布，当前不满足可复现与可访问数据要求。
- RoboLoc-G v3：数据修复本身明确，但关联论文没有实际 AI 基准实验，仅做机械测量/校准验证，不进主清单。
- RoboEscape：候选确定后核重，已在既往 D89/P81，不作为新增。
- Bi3：候选确定后核重，已在既往 D88/P79，不作为新增。
