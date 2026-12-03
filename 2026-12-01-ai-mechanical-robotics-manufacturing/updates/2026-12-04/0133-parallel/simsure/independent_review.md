# AI × 机器人增量检索报告（2026-12-04 上海日期）

## 结论

本轮确认 1 个值得纳入主清单的新数据集/论文组合：**SimSure-100K / SimSure: Towards Behavior Guarantees for Interactive 3D Assets**。它有真实 AI 训练、基准与机器人策略实验，也已有作者项目页和两个官方 Hugging Face 数据仓库。仓库在 2026-12-03 出现首次公开及后续实质更新，符合本轮优先时间窗。

但交付时必须把论文统计与公开仓库统计分开写，因为两者当前不一致：论文称 104,904 个资产、26,076 个 articulated 资产；两个实际发布仓库合计为 106,687 个资产、24,652 个 articulated 资产。不能自行解释或把两组数字混写。

另有一个高相关但暂不合格的候选 AfterMath，见文末。

## 建议纳入：SimSure-100K

### 官方一手入口

- 论文：<https://arxiv.org/abs/2612.04156>
- 全文：<https://arxiv.org/html/2612.04156v1>
- 作者项目页：<https://sjauhri.github.io/simsure/>
- 官方 HF collection：<https://huggingface.co/collections/3dailab/simsure>
- 公开部分：<https://huggingface.co/datasets/3dailab/SimSure-100K>
- 需接受源数据条款的部分：<https://huggingface.co/datasets/3dailab/SimSure-100K-terms>

### 日期、版本与 DOI

- 论文 v1：2026-12-02 16:51:41 UTC；arXiv 页面显示 `Submitted on 2 Dec 2026`。
- DOI：`10.48550/arXiv.2612.04156`，arXiv 页面仍标注 DataCite registration pending；没有期刊 DOI，不应推断未来期号。
- 数据发布卡 changelog：`v1 (2026-12-03): first release`。
- 公开仓库核验时最新 revision：`a7e484df4163182fa480ad1bc8e35a19c6c99d41`，提交记录显示 2026-12-03 17:37 的 “Add more visual placements”。该时刻晚于本轮优先界线 17:33 UTC 四分钟，但 HF UI 没有在该视图明确时区，交付时宜表述为“HF 提交页显示 17:37”，不要擅自补 UTC。
- 建议固定上述 revision，并在元数据中同时记录数据卡版本 v1。

### 论文口径（不要与仓库口径混同）

- 输入来源：8 个公开 3D 数据集，共 145,316 个源资产。
- 去除跨来源 replicas 后：104,904 个通过验证的资产。
- 其中 articulated：26,076 个；movable joints：45,020 个。
- 每个资产具备 joints、masses、materials、colliders 和 interaction profile；论文称提供 MuJoCo MJCF 与 Newton USD 两种形式。
- MuJoCo 通过的 refined assets 中有 97% 同样通过 Newton；发布以 MuJoCo verdict 为准。

### 实际官方仓库口径

#### 公开仓库 `SimSure-100K`

- 85,879 个对象；19,585 个 articulated；总文件大小 192 GB。
- 许可元数据为 `per-asset`，并非一个统一数据集许可证。
- 许可计数：CC-BY-4.0 60,238；CC-BY-NC-SA-4.0 13,387；CC-BY-NC-4.0 12,083；CC0-1.0 171；合计 85,879。
- 来源计数：Objaverse 36,725；UniPhys-40K 13,730；GRScenes 12,546；Objaverse authored joints 12,242；PhysXVerse 5,838；NVIDIA SimReady 2,105；Artiverse 1,721；Palatial 972。
- 发布的主要是 SimSure 新增内容，而非源 visual meshes/textures：colliders、joints、masses、materials、friction、rest poses、grasps 和 metadata。视觉资产需按索引从上游源数据重建。
- `index.parquet` 字段包括 `id, source, license, commercial_ok, category, articulated, total_mass_kg, has_grasps, shard, offset, length`。
- shards 每个约 1,000 个对象，约 0.5–6 GB；另有 15-object、约 20 MB 的 sample tar，覆盖相关来源与 6 种 simulation profile。
- 每个对象有 shard/offset/length，可用 HTTP Range 只取单个对象。

#### 条款仓库 `SimSure-100K-terms`

- 20,808 个对象；5,067 个 articulated；46 GB。
- 其中 ShapeNet terms 16,033；3D-FUTURE terms 4,775。
- 来源计数：UniPhys-40K 17,955；PhysX-Mobility 1,605；Artiverse 1,248。
- 需登录 HF 并分别接受 ShapeNet 或 3D-FUTURE 源条款；仓库卡片说明不得把这里当成新增统一许可证。
- 只保留官方入口，不应代用户绕过 gate，也不应再分发其中内容。

#### 必须显式记录的发布差异

- 两个仓库合计：106,687 个对象、24,652 个 articulated 对象。
- 论文：104,904 个对象、26,076 个 articulated 对象。
- 差异为仓库对象数多 1,783，articulated 少 1,424。官方页面当前没有给出足以核对的 reconciled mapping；应标为“未解释的 release-vs-paper 差异”。
- 论文说数据集有 45,020 个 movable joints，但公开卡片没有对应总 joint 数，不能把论文 joint 数当作仓库实测统计。

### 可核对的 AI 实验

#### 1. 资产行为测试/修复基准

- 单位：200 个资产，由人基于 renders 与 simulation traces 标注。
- SimSure verdict：precision 88%、recall 96%、F1 92%。
- 对比的 PhysX-Bench 与 NVIDIA SimReady specification precision 为 48–51%；PhysX-Bench AUC 0.52–0.56。
- 在全部 145,316 个资产上，经过 refinement 后总通过率从 36% 提升到 80%；articulated 从 7.5% 提升到 74%。

#### 2. 单图生成可仿真 articulated 资产

- 模型：Stage 1 为 Qwen2.5-VL-7B + LoRA rank 64 的 layout/physical-property 模型；Stage 2 为 fully fine-tuned 的 1.3B TRELLIS.2 latent-flow transformer，生成 shape、Articulation Field、Collider Field。
- 训练单位：22,127 个 articulated SimSure-100K 对象，不含验证对象。
- 训练信息：layout 3,885 steps + 2,590-step continuation，batch 16、2 GPUs；part generator 约 58K steps，batch 16、AdamW、4×GH200。
- 测试：850 个 held-out articulated 对象，覆盖 121 类；其中 137 个来自最难的 SimReadyCentral/Palatial 来源。
- 指标：joint accuracy 19%，对比最好 image-only baseline 8%；verified outputs 117，对比最好 baseline 50；给定 GT parts 时 joint accuracy 65% vs 7%，verified 466 vs 53。
- 数据消融：改用 UniPhys-40K 训练后 verified outputs 从 117 降至 31。

#### 3. 机器人任务生成与策略学习

- 任务：Franka tabletop pick-and-place、Franka tabletop open、RBY1 mobile open；全部在 MuJoCo。
- 每个资产池同预算：300 objects × 20 expert tries = 6,000 rollouts。
- 策略：diffusion policy + CLIP image encoder；每个任务在 30 个 held-out 对象测试。
- 交互 profile 采样的可行率：95% / 64% / 99%；SimSure category baseline 为 79% / 39% / 55%；UniPhys category baseline 为 52% / 7% / 38%。
- 策略 task success：45% / 18% / 11%；SimSure category baseline 为 23% / 9% / 4%；UniPhys category baseline 为 23% / 3% / 5%。
- 这里的实验单位是任务池、专家尝试、held-out object 与 policy rollout，不应写成“106K robot trajectories”。

### split、泄漏风险与可复现性

- 公开 HF viewer 只有一个 `train` split；这只是仓库存储 split，不是论文评测划分。
- 论文的 image-to-3D 实验 split 是 22,127 个训练对象与 850 个测试对象，但公开 `index.parquet` 字段中未见 split 字段，数据卡也没有给出可直接复建这一精确划分的 manifest。
- 去泄漏：从训练中删除与测试对象 Chamfer distance < 0.015 的全部对象，共 4,460 个；test 中没有 UniPhys-40K counterpart，因为发布的 UniPhysGen 权重见过全部 UniPhys-40K。
- 风险仍包括：8 个上游来源间的复制/近复制、同一家族数据被拆到公开与 terms 仓库、视觉外观需从上游恢复，以及当前 paper/release 统计不一致。
- 可复现有利项：公开文件真实可下载；索引含 byte ranges；MJCF 可直接进 MuJoCo；项目代码支持校验/重建视觉资产并导出 USD/Newton；论文给出训练 steps、batch、优化器、硬件与主要阈值。
- 可复现缺口：论文精确 train/val/test ID 未在数据卡暴露；terms 仓库受 gate；部分 baseline 权重/实现依赖论文外部资源。

### 合法再分发建议

- 不要打包整个 15-object sample 直接交付；先读取每个对象的 `license`、`commercial_ok`、source 与 attribution。
- 可优先选 CC0-1.0 或 CC-BY-4.0 对象做代表性子集；必须保留对象级归属、源 URL、版本、实际字节数与 SHA-256。
- 对 CC-BY-NC、CC-BY-NC-SA 以及 terms 仓库内容，仅保留官方入口和覆盖说明，除非交付明确满足其用途、署名、相同方式共享或源协议要求。
- 数据卡明确说明发布主要为派生模拟标注/碰撞体等，源 visual meshes/textures 不在仓库内；子集说明必须避免宣称包含完整原始视觉资产。

### 本地/既有交付核重

- 候选确认后才执行本地核重。
- 在主目录中搜索 `SimSure`、`2612.04156`、`SimSure-100K`，唯一命中是旧批次的 arXiv discovery XML；主清单、索引、正式条目中没有命中。
- 因而应视为**未交付的新候选**，不是对既有条目的重复。

## 暂不纳入：AfterMath

- 论文：<https://arxiv.org/abs/2612.04328>
- 作者项目页：<https://aftermathwm.github.io/>
- 有明确 AI 世界模型实验：54,372 clips；论文划分 51,510 train / 2,862 validation，并有手机人类动作和 I2RT YAM 机器人各 50 个 OOD 样本。
- 但项目页目前只链接论文、代码与 HF 模型，没有发布精确的 54,372-clip 过滤后训练语料、derived tracks 或 split manifest；数据来自 9 个上游数据集，许可也混杂。
- 因此目前不能满足“可访问原始数据 + 精确版本/规模/许可/split + 可复现”的主清单门槛，建议留在 deferred。

## 推荐主智能体交付方式

1. 增加一条 dataset 与一条 paper 记录；数据条目以“公开 release v1”统计为主，另设 `paper_reported_scale` 字段。
2. 固定公开仓库 revision `a7e484df4163182fa480ad1bc8e35a19c6c99d41`。
3. terms 仓库只列官方入口、gate、条款覆盖与 46 GB 规模，不下载不再分发。
4. 若有时间做代表性原始子集，只从公开仓库中筛 CC0/CC-BY，保存对象级许可证/归属与 SHA-256；否则保留 15-object sample 官方链接即可。
5. 在风险栏突出 `paper 104,904 vs release 106,687` 和 `paper articulated 26,076 vs release 24,652`，并注明论文 split manifest 尚未随数据卡发布。
