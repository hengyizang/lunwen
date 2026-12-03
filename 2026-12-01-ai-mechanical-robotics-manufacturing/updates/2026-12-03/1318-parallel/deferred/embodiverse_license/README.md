# AI × 机器人新候选：EmbodiVerse-100 v1.0.0

## 决策

**延期，不进入主清单。**

EmbodiVerse 的论文实验与公开仿真包都是真实、可核对的高价值增量：论文于 2026-12-02 首次公开，作者同日发布了 100 个 L1 任务环境。但固定 release 的许可元数据和包内条款彼此冲突，且公开范围只有论文完整基准的一部分。应等待作者给出明确的公共数据/代码许可，或替换包内仍写着“内部测试”的条款后再纳入。

本轮没有使用 GitHub 作为选题或事实来源。事实依据为 arXiv 全文与元数据、作者机构在 Hugging Face 的数据页、固定 tag、manifest、checksum 和实际下载的官方 task/core archives。

## 时间、版本与范围

| 项目 | 核验结果 |
|---|---|
| 论文 | *EmbodiVerse: Benchmarking General Physical Intelligence for Open-World Embodiments* |
| 论文版本 | `arXiv:2612.04362v1`，2026-12-02 18:59:55 UTC 首次提交；截至本轮只有 v1 |
| 论文 DOI | `10.48550/arXiv.2612.04362`；arXiv 页面当时标为 DataCite pending registration，不是期刊 DOI |
| 论文许可 | CC BY-NC-SA 4.0；仅适用于论文，不等于数据包许可 |
| 数据仓库 | `MirroS-Lab/EmbodiVerse`，created `2026-11-24T09:54:16Z`，lastModified `2026-12-02T13:44:45Z` |
| 固定 release | `v1.0.0` / commit `e3cedaeea7ac848bf30f7d9ba584c2f07deee99c`，CHANGELOG 日期 2026-12-02 |
| 审计时 main | `70ae53bf7383ac8cca4e10d8fe40fd353cc5487e`；关键 metadata 与 v1.0.0 内容哈希相同 |
| 论文完整范围 | 1,000 tasks / 143 embodiments / 5 domains；含 nominal、单一 disruption、组合 disruption |
| 当前公开范围 | **EmbodiVerse-100：100 个 L1 tasks / 100 个不同 embodiments，仅 nominal base condition** |
| 未公开范围 | EmbodiVerse-500、完整 1K、12-task disruption configurations 与作者评测 rollouts |

不能把论文的 1,000 tasks / 143 embodiments 写成公开下载规模。当前官方数据页只发布 100 个 L1 task shards。

## 实际 AI 实验

论文使用统一 MCP 接口让 foundation-model agents 闭环读取图像/状态、发出直接控制、生成并执行代码，或调用训练策略；独立 evaluator 在每个 control step 后按内部仿真状态判断成功/失败。

- EmbodiVerse-100：10 个模型在 100 个 nominal tasks 上评测。GPT-6.2 Astra 47.0%、GPT-6.2 Sol 40.0%、Gemini 4 Neon 36.0%、Claude Fable 5.2 34.0%、GPT-6 Astra 32.0%、Claude Opus 5.5 29.0%、Gemini 4 Carbon 20.0%、DeepSeek-V4.1-Flash 5.0%、GLM-5.3-Flash 5.0%、Grok 4.7 3.0%。
- EmbodiVerse-500：GPT-6 Astra 29.2%、Claude Opus 5.5 28.6%、DeepSeek-V4.1-Flash 6.8%、GLM-5.3-Flash 4.0%。
- EmbodiVerse-Disruptions：12 tasks，每任务 7 个单维与 3 个组合 disruption，即每模型 120 个 task-condition pairs。单维条件 GPT-6 Astra 34.5%、Claude Opus 5.5 35.7%；组合条件二者均 25.0%。
- 论文另对可兼容桌面任务做 Dream-1 与 Poke-Aurora 的定性零样本 WAM 实验：Poke-Aurora 在简化 pick-and-place 中 5 次成功 2 次，完整多步任务均失败。该小实验不能与 100-task agent 主表混成同一评测。

论文把一个 episode 定义为一次 task attempt。主结果按 100/500 个不同 task 汇总，但没有公开重复 seed、同任务多次 rollout、置信区间或逐 episode 结果；因此统计单位应写成 **task-model episode**，不是“每任务多次独立重复”。

## 固定 release 数据审计

`manifest.json` 与官方 `SHA256SUMS` 的 100 个 task archive 哈希全部一致，另有一个共享 core archive：

- 100 tasks / 100 unique embodiments。
- domain 分布：Engineering 39、Transport 28、Services 26、Agriculture 6、Science 1。
- 所有 task 均为 `L1`、`task_version=1.0.0`、`updated_at=2026-12-02`、`breaking_eval=false`。
- 100 task archives：122,514,702,711 bytes。
- core archive：6,357,929 bytes。
- 当前 binary archives 合计：122,521,060,640 bytes = 114.106630 GiB，与数据卡约 114.1 GiB 一致。
- HF API `usedStorage=122,527,418,514` bytes；这是存储计量值，不应代替当前 manifest 文件和。
- manifest 声明 163,640 个加密 asset files，解密后 plaintext assets 合计 121,230,712,867 bytes。

### 实际下载的最小 task shard

为检查真实包结构，下载固定 tag 下最小的 `E135-T101.tar.gz`（Align Bar）：

- 27,909,887 bytes。
- SHA-256 `8cd717c692346704ce8c82784fb2adf1cc3863715351a76c3062cb143f639b3e`，与 release manifest 完全一致。
- 65 个 tar members；36 个加密 assets，manifest 声明解密后 27,586,175 bytes。
- 公开 ID `E135-T101` 映射到内部 ID `E5420-T2000`。
- L1 config 固定 `seed: 0`；task definition 明写当前 frozen version **无随机化**。
- task 内 README 明写该打包验证“未运行 agent rollout”且“无真实 agent 成功”。这不否定论文的聚合模型实验，但说明公开 shard 自身没有附带论文评测轨迹或逐模型成绩证据。

由于许可不明确，core 和 task 原始 tar 只用于本地审计，随后已删除；交付仅保留官方入口、manifest、checksums、文件清单、许可文本与派生审计结果，没有再分发受限资产。

## 许可阻断

这是当前不能纳入的直接原因：

1. Hugging Face 数据卡写的是 `license: other`，没有公共 SPDX 许可。
2. `embodiverse-core.tar.gz` 根目录实际包含的 `DATA_LICENSE.txt` 标题为 **“Release Pilot — Internal Test Terms v2”**，限定“仅供项目组指定同事进行非商业、内部测试”，并明确“本包不是公开发行版，不构成对所有第三方素材公开发布权限的确认”。
3. 同一条款还写明，对任务代码和资产没有统一另行指定公共开源许可；第三方资产只能按各自上游许可。
4. task shard 有第三方 notice，但 notice 不能替代整个数据包的明确授权。

因此，“作者称 open-source”与实际许可文件不一致。可以保留官方链接并做事实审计，但不能据此合法再分发代表 task shard，也不能在主清单里写成 MIT/Apache/CC 之类的明确开放许可。

## 划分、seed 与泄漏风险

- 这不是训练/测试数据集；作者用现成 foundation models 作闭环 agent evaluation，因此没有传统 train/dev/test split。
- EmbodiVerse-100 是 EmbodiVerse-500 的嵌套子集，二者不是两个独立测试集；100-task 与 500-task 成绩不可当作独立重复实验合并。
- 代表 task 的 L1 场景固定 seed 0 且无随机化；CHANGELOG 也提到 frozen L1 default seed。论文没有公布重复 seeds 或场景扰动抽样，无法估计同一 task 的随机方差。
- 作者评测发生在公开 release 前后同一时间窗，公开污染对该批模型结果应较低，但论文没有审计闭源模型训练语料，无法证明这些模型未见过相关机器人、现实任务描述或内部开发材料。
- release 公开后，task instruction、固定场景、action schema 和 evaluator code 可被针对性优化；未来排行榜必须记录模型 cutoff、是否访问 release、prompt/harness 版本和 task-level rollouts。
- 公开 100 tasks 每 embodiment 仅一个 task，embodiment 与 task 基本一一绑定。不能据此分离“陌生 embodiment 泛化”和“陌生 task 泛化”。

## 复现信息与缺口

优点：公开 shard 包含固定 seed、task instruction、action schema、仿真时限、success evaluator、Isaac Sim/Newton 依赖锁和文件级 SHA-256；论文列出各模型 harness 与 reasoning effort。

缺口：没有作者评测的逐 episode trajectories、模型 API snapshot、实际 prompts/context、retry 规则或 task-level score table；EmbodiVerse-500 与 Disruptions 也未公开。因此目前能复现公开 100-task 环境结构，但不能独立复算论文所有主结果。

## 一手入口

- arXiv v1：<https://arxiv.org/abs/2612.04362v1>
- arXiv HTML 全文：<https://arxiv.org/html/2612.04362v1>
- 官方数据页：<https://huggingface.co/datasets/MirroS-Lab/EmbodiVerse>
- 固定 v1.0.0：<https://huggingface.co/datasets/MirroS-Lab/EmbodiVerse/tree/e3cedaeea7ac848bf30f7d9ba584c2f07deee99c>
- 官方数据 API：<https://huggingface.co/api/datasets/MirroS-Lab/EmbodiVerse>
- 官方 refs API：<https://huggingface.co/api/datasets/MirroS-Lab/EmbodiVerse/refs>

## 作者需要修正后才能纳入的事项

1. 为 core、task code、第一方 assets 和第三方 assets 给出清楚且相容的公共许可矩阵。
2. 删除或替换公开包内的内部 pilot 条款，并说明 `license: other` 的实际含义。
3. 公开至少 EmbodiVerse-100 的逐 task 评测日志、模型/harness snapshot、失败判据和重试信息。
4. 明确每个模型是否每任务仅一次 attempt；如有随机性，发布固定 seed 列表与重复试验。
5. 将论文 1K/500/Disruptions 的“完整基准规模”与当前可下载 100-task L1 subset 持续分开标注。
