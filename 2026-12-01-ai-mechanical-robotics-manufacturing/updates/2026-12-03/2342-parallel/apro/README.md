# APRO 固定修订与代表任务审计

## 来源、版本和许可

- 数据：<https://huggingface.co/datasets/Kyunnilee/APRO>
- 固定修订：`61aec21c9abb289e7da04ad11a7d67c245b57462`
- 提交历史：2026-11-30 19:43 初始提交，20:03 上传数据，20:15 补 MIT 许可，22:45 加论文输出；日期来自发布页提交历史。
- 论文：*Measuring Agentic Physical Reasoning*，arXiv:2612.03204v1，2026-12-02 首次提交。
- 许可：数据卡标记 MIT；论文网页为 arXiv 的非独占许可，二者不能混写。

## 原始规模与实际 AI 实验

APRO 是公开的模拟器评测集，共 480 个 item、11 个任务，覆盖 MuJoCo、Isaac Sim 和 OmniGibson。发布页列出 12 个数据 config，是因为低层工具操作按 Sharpa/Franka 两个 embodiment 分开。完整数据页显示约 800 MB；所有 config 只有公开 `train` split，实质上是 evaluation-only 集合，不是训练集。

论文评测 4 个闭源和 2 个开权重 VLM：Gemini 4 Argon、GPT-6 Sol、Gemini 3.8 Flash、Claude Opus 5.5、Qwen3.5-27B、Qwen3.5-9B。R1/R2 比较物理属性推断和给定既往试验后的预测；R3 让模型生成动作或机器人 API 代码进行最多十轮交互。六模型 R1 平均准确率在逐步给出 oracle evidence 后由 49.2% 升至 63.1%；交互任务中 Gemini 4 Argon 十轮内跷跷板成功率 96%，GPT-6 Sol 推箱达到 100%，但多数模型主动获取信息仍明显弱于直接得到物理参数。

## 本批实际提取

- `raw/R1-1.parquet.part000`–`part002`：固定修订中的完整 R1-1 cup-capacity 任务按字节无损分卷；重组后17,287,374 bytes，50/480 个 item，MIT；SHA-256 `9e467a748ea79f3943c74e81ca3f4df9513aa5cce943474840f3db1e3e6f2184`。批次根目录的 `reassemble_artifacts.py` 可恢复原Parquet。
- `derived/r1_1_manifest.csv`：50 个唯一 item 的难度、答案、步骤数和图像名清单。
- `derived/sample_R1-1_s001/`：一个 item 的两张原始 PNG 和完整五步 evidence ladder，作为可直接检查的代表样本。
- `derived/inventory.json`：字节数、哈希、难度与步骤统计。
- `extract_apro_subset.py`：从固定 parquet 重新生成上述清单与样本并检查 ID 唯一性。

## 划分、实验单位和泄漏风险

- 实验单位是场景 item，而不是同一 item 的 evidence step；同一场景的逐步证据是配对条件，不能当独立样本扩充有效样本量。
- 发布包没有 train/validation/test 或隐藏测试集；答案、模拟器参数和 `scene` 均公开。论文首次评测仍可核对，但此后模型可能接触公开答案，未来分数必须注明污染风险。
- R1/R2 的同一 item 会在多个 evidence condition 下重复请求；统计应按 item 配对或 bootstrap item，不能把请求次数当独立场景。
- 三个模拟器和两种机器人 embodiment 仍是合成环境；工具操作每任务仅 10 个 item，不能外推为真实机器人可靠性。
- API 模型和服务版本会漂移；公开 reasoning traces 有助于核对论文输出，但不能保证日后调用逐字复现。

## 一手证据

- arXiv v1：<https://arxiv.org/abs/2612.03204>
- 学术全文：<https://arxiv.org/html/2612.03204v1>
- 作者项目页：<https://kyunnilee.github.io/blog/2026/apro/>
- 数据卡与文件：<https://huggingface.co/datasets/Kyunnilee/APRO/tree/61aec21c9abb289e7da04ad11a7d67c245b57462>
- 数据提交历史：<https://huggingface.co/datasets/Kyunnilee/APRO/commits/main>
