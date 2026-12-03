# 数据发布页独立扫描报告（上海 2026-12-04 04:28 批）

## 结论

本子任务没有发现应新增主清单编号的数据集，但确认了 **D139 SimSure-100K 的实质 revision 增量与一项规模口径修正**，建议主控以“修订既有条目”交付：

- 既有固定 revision：`a7e484df4163182fa480ad1bc8e35a19c6c99d41`（上海 2026-12-04 01:37:16）。
- 截止线前最后 revision：`42ce6800d5c5aee4d792f15aee5d52511e5364a0`（上海 02:38:56）。
- 本轮固定 revision：`62e35f8f4904d5a37c5b127dd73ed053cea5964d`（上海 04:23:51）。
- 上海 02:45 后共有 4 个提交（03:09:53、03:40:58、04:11:53、04:23:51），不是榜单缓存噪声。
- 截止线后新增 **611 条视觉源文件 placement**：GRScenes/`grutopia` +226，`objaverse_art` +256，`simready` +129；其余五源记录集合不变。没有删除或覆写旧 placement。
- `index.parquet` 仍为 85,879 行、22 列；39 个对象的 `has_grasps` 从 false 改为 true（Objaverse 37、PhysXVerse 2），对象数、许可计数、articulated 数不变。新文件 SHA-256：`d37b6f6e2b0800ec794359cafb2f2ef10fd4a712806d66ec5a61c858cc2a3e80`。
- **规模口径修正**：HF API `usedStorage=221,535,286,616` 是含历史 LFS 对象的仓库占用，不能冒充当前 revision 文件树。对 head 的 194 个 live files 逐一按 LFS pointer `size` 加总，当前 live tree 为 **191,727,395,716 bytes**（其中 100 个 LFS 对象 191,720,392,260 bytes，非 LFS 7,003,456 bytes）。官方 UI 的“192 GB”与此一致。既有 D139 的 `221,162,555,325 bytes` 应改为 history/usedStorage 或从当前树规模字段移除。

## D139 的 AI 实验证据仍成立

一手论文为 arXiv:2612.04156v1（2026-12-02 首发；不要把未来期号当发布日期）。实际 AI 证据包括：

- Qwen2.5-VL-7B + LoRA 布局/物理属性模型与 1.3B TRELLIS.2 part generator；训练用 22,127 个 articulated 对象；850 个 held-out 对象测试。作者移除与测试对象 Chamfer distance <0.015 的 4,460 个训练对象，并排除测试对象的 UniPhys counterpart，但**未公开精确 22,127/850 ID manifest**，跨源近重复与预训练污染仍不能完全排除。
- 图生 3D：joint accuracy 19%，最佳基线 8%；verified outputs 117/850，对照 PhysX-Omni 50、URDF-Anything+ 4、PhysForge 11。
- 机器人任务：三项任务各 300 对象 × 20 expert tries；每项 30 held-out objects × 10 episodes。interaction-profile 策略 task success 为 45% / 18% / 11%，SimSure-category 为 23% / 9% / 4%，UniPhys-category 为 23% / 3% / 5%；论文给出按对象 bootstrap 的置信区间。

官方入口：

- 作者项目页：https://sjauhri.github.io/simsure/
- 数据：https://huggingface.co/datasets/3dailab/SimSure-100K
- 固定 revision：https://huggingface.co/datasets/3dailab/SimSure-100K/tree/62e35f8f4904d5a37c5b127dd73ed053cea5964d
- 论文：https://arxiv.org/abs/2612.04156v1
- 全文：https://arxiv.org/html/2612.04156v1

## 实际提取与清洗

从官方固定 revision 下载并核验：

| 文件 | 规模 | SHA-256 | 说明 |
|---|---:|---|---|
| `raw/.../index.parquet` | 7,747,269 B | `d37b6f6e2b0800ec794359cafb2f2ef10fd4a712806d66ec5a61c858cc2a3e80` | 85,879 对象的逐对象许可/来源/分片索引 |
| `raw/.../simsure_sample.tar` | 20,317,184 B | `9b85f69cc5baa3486bea702396c01406e91a35d33b3a4d0b0db98c7fe5fdcdce` | 官方 15 对象样本，覆盖六种 sim profile |
| `extracted/.../simsure_ccby_sample_9objects.tar` | 13,702,144 B | `c0148d5e00f7f919b9e8fd6fa3c4d61768ecb52ede715578c40d8ba104488e40` | 从官方样本中只保留 9 个 CC-BY-4.0 对象；原路径与原始文件不改，需署名 |
| `extracted/.../ccby_sample9_manifest.csv` | 小型清单 | `b3893780b33cae6063a5791f17c5e2f0632ba208bca044548124c04e89f67a9e` | 保留 source、upstream_id、upstream_license、license、质量与分片字段 |

发布仓只提供作者新增的碰撞体、关节、质量、材料、摩擦、静止姿态、grasp 与 metadata；visual meshes/textures 仍应从上游源库按 placement 恢复。不得把本样本描述成完整视觉资产包。

## 其余候选

- **Neso-18K**：官方 HF API 当前仍为 `68c367810eb45a50b61722440dd9f293f9b1e8f2`，`lastModified=2026-12-03T06:39:05Z`，`usedStorage=45,228,277,177`；提交顶端仍只是数据卡措辞/arXiv 链接。与 D134 固定 revision 完全相同，榜单“约 1 小时更新”是索引显示噪声，无语义/文件增量。
- **EmbodiVerse**：主控复核 SHA 仍为 `26f5ecc5...`、`lastModified=2026-12-03T16:36:55Z`，与 02:45 批已审计状态一致，无本轮增量。
- **HubEgo-100K Release 3**：30,120 h / 216,372 episodes / 3,251,983,067 frames，CC BY 4.0；但论文只实验 v1.0，并明确把 benchmark 留给以后，不能满足“该数据版本有实际 AI 实验”的硬条件，继续暂缓。
- **DexUnison**：论文有 100 tasks / 9,000 demos 与策略实验，但作者页仍为 `Code & Data Coming soon`，没有可访问原始包/许可；本地核重后确认早先已暂缓。
- **APRO**：有 480 items/11 tasks 与六模型实验，但本地核重后已是 D133/P120，不新增。

## 文件位置

- `candidate_inventory.csv`：纳入/修订/暂缓库存。
- `raw/SimSure-100K-62e35f8/`：固定 revision 的官方元数据、索引和样本原件。
- `extracted/SimSure-100K-62e35f8/`：许可筛选后的代表性子集与清洗清单。
- `diff/`：旧/截止线/新 revision 的 LFS pointer 与视觉 placement 差分材料。

