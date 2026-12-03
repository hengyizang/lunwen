# AI×机器人增量核验（上海 2026-12-04 02:45 轮）

## 结论

| 候选 | 结论 | 理由 |
|---|---|---|
| Praxis-1 / arXiv:2612.04352v1 | **不新增；对既有 P 条目作实质修正** | 论文、4 个权重和推理/微调代码可用（Apache-2.0），且有明确 AI 实验；但基础视频预训练语料未公开。新发现的 `praxis-1-eval` 元数据和 README 虽公开、标 Apache-2.0，实际原始文件下载返回 `401 GatedRepo`，不能写成无门槛可访问原始数据。旧 DROID 1.0.1 与 2026 新论文须分开标时。 |
| SomaWAM / arXiv:2612.04358v1 | **继续暂缓** | 实验充分，但作者项目页明确显示 **Code Soon**；796 h 训练语料、任务微调数据、处理后的 skeletal map / relation-code 标注、权重及许可包均无当前下载入口。 |
| RLE-Bench / arXiv:2609.34210v2 | **本轮不纳入** | 不是 12-04 新发/实质更新。公开仓库整体 MIT，任务源代码和生成资产可复现；但第三方数据各保留原许可，隐藏测试条件、参考资产与评分数据刻意不公开，不能表述为“完整公开原始评测数据”。 |
| EgoSteer-Egocentric | **建议修正既有 D141 的固定版本证据，不新增编号** | 截止 02:49（上海）官方数据仓库继续上传，revision 从既有记录更新为 `8e436e…`；文件数 9,284、`usedStorage` 1,543,371,247,192 B。八配置语义规模仍为 3,001,216 episodes / 974,544,367 frames，故是上传完成度/版本修正，不是新语义数据。许可仍为 `other`，不建议再分发原始样本。 |

本轮没有可独立新增且同时满足“新鲜度 + 实际 AI 实验 + 无门槛原始数据 + 明确许可/版本/划分”的机器人条目。

## Praxis-1 核验

- 论文：Runway, *Praxis-1: From Video Pretraining to Robot Control*, arXiv:2612.04352v1，2026-12-02 18:59:18 UTC。不要把 Runway 页面上的 “November 2026” 当成 arXiv 公开日。
- 模型/任务：27B MoE video-diffusion policy（约 3B active/token）与 action expert 联合预测未来视频和动作。
- 真实机器人基准：DROID 微调模型在 RoboLab-120 上 120 tasks × 10 trials = 1,200 episodes，555 successes，46.2%；FLUX 3 Action 42.9%。这只支持“最高 open-weight/world-action model”，不能写成总榜第一（闭源 agent 分数更高）。
- 公开模型：`runwayml/praxis-1-droid` 固定 revision `6bb70750663e53592cc38f46e531a5a01a12d291`，54,404,815,648 B，Apache-2.0；27.2B MoE + 0.3B action expert，15 Hz，24-step action chunk，10-D relative action。
- 公开评测集元数据：`runwayml/praxis-1-eval` 固定 revision `5cc7aa405dd63adad07ea6672e2507c36c944734`，`usedStorage=56,160,409 B`，227 files，Apache-2.0（其中 DROID backgrounds 仍为 CC BY 4.0 attribution）。README 给出三个 **test-only** config：
  - DROID：8 scenes（6 DROID 1.0.1 val episodes，4 labs），35 prompts，104 rollouts；
  - YAM Runway：56 scenes，262 prompts，886 rollouts；
  - YAM MolmoAct2：36 scenes，168 prompts，564 rollouts；
  - 合计 100 scenes、465 prompts、1,554 rollouts。评测的 inserted objects / prompts 是新生成，但 YAM backgrounds/rigs 在训练域内，且 README 明示 `yam_runway`、`yam_molmoact2` 均处于 Praxis-1 training domain；因此不是严格 dataset-identity / scene-independent 测试。DROID 场景来自旧 DROID val split，需检查训练时是否隔离同 episode/lab。
- **访问性修正**：未登录固定 revision 和 `main` 的 `rollouts.jsonl` 均返回 HTTP 401，`x-error-code: GatedRepo`。README 可公开读取不等于原始评测数据可无门槛下载。主清单应把 data availability 写为“gated/request access”，不要写“公开可直接下载”。
- foundation pretraining：网页/论文只称 large-scale/web video，没有可核对的 corpus manifest、规模、许可组合或训练 split；因此端到端训练不可复现。可复现的是已发布权重的推理、微调和部分评测协议。

官方入口：

- https://arxiv.org/abs/2612.04352
- https://runway.com/research/praxis-1-video-pretraining-to-robot-control
- https://runway.com/news/company-news/praxis-1-is-now-available
- https://huggingface.co/runwayml/praxis-1-droid
- https://huggingface.co/datasets/runwayml/praxis-1-eval

## SomaWAM 核验

- arXiv:2612.04358v1，提交 2026-12-02 18:59:51 UTC；arXiv DOI `10.48550/arXiv.2612.04358` 尚 pending registration，不应写成出版方 DOI。
- 方法：Wan2.2-5B world expert + Qwen3-VL-4B coding expert + 300M DiT action expert；796 h humanoid trajectory pretraining；21-keypoint torque-coloured skeletal supervision与 60-slot relation code；部署仅用 head RGB。
- SIMPLE：6 tasks × L0/L1/L2 × 100 trials = 1,800 episodes；96.7 ± 0.3% overall，L0/L1/L2 分别 98.7/97.7/93.8%；较 Ψ₀ +21.5 pp，较 GPT-6 Astra ICL +12.1 pp。
- 真实 Unitree G1 + Dex3-1：6 tasks，3 runs × 20 trials/task（360 trials）；76.3 ± 2.9% average progress，较 Fast-WAM +21.3 pp。零样本变化 77.1 ± 1.8%。
- 泄漏/外推：SIMPLE 按 randomization level 做测试，但作者页没有公开训练/验证任务清单或可审计 manifest；真实任务只有 6 个、单一 G1 embodiment，不能外推通用 humanoid performance。
- 数据与许可：项目页仅有 paper/demo/result，顶部明确 “Code Soon”；无原始 796 h corpus、微调数据、处理标注、权重、代码、固定 version、checksum 或 data license。故严格暂缓。

官方入口：

- https://arxiv.org/abs/2612.04358
- https://wang-yinxi.github.io/SomaWAM/

## RLE-Bench 核验

- arXiv:2609.34210v2（v1 2026-09-28；v2 2026-09-29），本轮截止前无新版本。
- 51 tasks、9 families、4 workflows、17 coding agents；实际评测覆盖策略训练、感知估计、机械设计、任务调试等。隐藏 scenes/seeds/embodiments/physical conditions 由 verifier 控制以防 benchmark overfitting。
- 公开部分：benchmark CLI、task specifications、environments、harnesses、verifiers、生成资产脚本，整体 MIT；不同 simulator datasets / weights 依 task family 准备，vendored robot models、datasets 与依赖各保留原许可。
- 不公开部分：隐藏测试条件、reference assets 与评分数据。这是防泄漏设计，不是缺陷，但意味着不能将 RLE-Bench 宣称为“完整 raw evaluation dataset”。因无 12-04 实质更新，本轮不作为增量。

官方入口：

- https://arxiv.org/abs/2609.34210
- https://rle-bench.github.io/
- https://rle-bench.github.io/blog/

## EgoSteer 版本修正

- 官方 API 固定 revision：`8e436ea7fa25489f660376dea7c338b41554ae65`，lastModified `2026-12-03T18:49:01Z`（上海 2026-12-04 02:49:01）。
- 9,284 siblings；`usedStorage=1,543,371,247,192 B`（API 计量，不应等同压缩下载大小）。
- 八配置规模未变：ego4d 584,042/13,770,599；egocentric_100k 1,952,994/869,292,000；egocentric_10k 194,225/47,860,714；egodex 147,588/37,061,953；epic_kitchens 108,077/4,936,621；holoassist 11,426/1,148,545；oakink2 887/169,881；taco 1,977/304,054（episodes/frames）。
- 许可标记仍为 `other`；因此只交付元数据/校验和，不复制数据。

## 核重与工件

- 在事实核验完成后才以本地仓库核重：既有 2026-12-04/0035-parallel 已记录 Praxis-1 和 SomaWAM；本轮不重复编号。
- Bi3（Zenodo 10.5281/zenodo.24715011）也已由既有 D88/P79/P80 交付，本轮不重复。
- 本目录仅保存官方 API 元数据、公开 README、论文 README 等证据，不保存 gated 原始数据。

关键工件 SHA-256：

| 文件 | SHA-256 |
|---|---|
| `praxis_eval_api.json` | `a6c7db0b0d9906f8c60293c5b598d8482148c57a7849b9616c4df855ffb27e72` |
| `praxis_eval_README.md` | `6281e90c785acf465b32db4a6581b5a1347718523aa7da906c3c2abb5aa6ee88` |
| `praxis_model_api.json` | `c4ad69bab21dd70b0b386f7d50f08a03b835d17b421d2c65f0207c809d44a708` |
| `egosteer_current_api.json` | `2f8083aead517f0fd600349f0ae1b6119693d0753e17e12850bc6efa11ca36f3` |
| `hf_robotics_latest.json` | `47819ea2936e7286577fc2a5a4c9d4eb413e65dce87d6c6c731121c15601692f` |
