# 2026-12-04 01:33–01:45（上海）官方数据发布扫描

本轮先扫描 Zenodo、Mendeley Data 与 Hugging Face 的最新记录；候选确定后才对既有主清单做 DOI/题名核重。未修改主仓库。

## 建议纳入：EgoSteer-Egocentric（实质完成/扩充中的公开版本）

- **官方入口**：<https://huggingface.co/datasets/EgoSteer/EgoSteer-Egocentric>；关联论文 arXiv `2607.09701`，作者项目页 <https://ego-steer.github.io/>。
- **本轮实质更新**：HF 仓库创建于 `2026-09-21T03:27:05Z`，作者新闻把数据发布写为 2026-09-23；当前移动主分支 commit `ebdc4cb39ab3d729548e57cd19a69ce9577a4017` 在 `2026-12-03T17:35:24Z`（上海 12 月 4 日 01:35:24）继续上传。此前搜索缓存仍显示 1,544,579 episodes/399 GB；当前 README 与完整树已经是 **3,001,216 episodes**、**974,544,367 frames**、8 个源数据集，完整树 **7,436 files / 964,613,873,207 bytes（898.37 GiB）**。HF API 的 `usedStorage=1,283,762,961,205` 是仓库计费/历史口径，不应替代当前树逐文件求和。
- **内容**：74 维双手 wrist/fingertip 状态与 next-frame action、30 Hz、相机位姿/内参、hand-presence 与自由文本指令。七个子集只发布标签/源帧索引，需用户自行按上游条款取得视频；`egocentric_100k` 当前直接包含 456×256 H.264 RGB。按各 `meta/info.json` 求和为 9,023.56 小时。
- **版本边界**：无固定 tag/语义版本，必须固定上述 commit。论文模型使用 **12 源/9.6K 小时**；当前公开包仅 8 源/约9,023.6小时，且 README 明示 EgoVerse、HOT3D、H2O、FPHA 不在本次 release（其中 FPHA/H2O 因条款不允许转发派生标签）。因此当前公开包不能单独完整重建论文 9.6K 训练语料，旧论文与新数据版本必须分列。
- **许可**：总卡为 `license: other / per-dataset-see-readme`。TACO/OakInk2 标签 CC BY-SA 4.0；EgoDex 标签 CC BY-NC 4.0（源视频 CC BY-NC-ND）；HoloAssist CDLA-Permissive 2.0；EPIC-KITCHENS 与 Ego4D 标签 CC BY-NC 4.0（Ego4D 源视频为自定义协议）；Egocentric-10K/100K 标签 CC BY 4.0、源媒体 Apache-2.0。不能把整体写成统一宽松许可。
- **可核 AI 实验**：EgoSteer 为 Qwen3-VL-2B backbone + flow-matching action expert + DINOv3 world-model objective。3K/6K/9.6K 预训练后在同一实机数据 post-train，10 任务各10随机 trial，平均成功率 `40% / 43% / 60%`，scratch 为30%；同一10任务 EgoSteer-9.6K 为74%，Being-H0.5 39%，π0.5 22%；四个高难任务 DAgger 模型62.5%，普通 fine-tune 22.5%。论文还给128/96张 A800、steps、batch、学习率等训练配置。
- **划分与泄漏/混杂**：公开8个 config 都只有 `train`，没有冻结的 source-media/group train/val/test manifest。随机按 episode 切分会让同一 `source_media`、同一场景/人员的相邻片段跨集合；应至少按源数据集+`source_media`分组。3K/6K/9.6K 的10任务实验每任务仅10次，百分点以10pp为分辨率，未给独立模型 seed/CI。数据规模实验还把9.6K训练步数提高到160K（3K/6K为100K）并改变GPU/global batch，数据量与计算量混杂；两外部基线还存在分辨率、action representation和部署优化差异。
- **复现边界**：代码、两套模型权重、训练超参数与当前数据公开，但缺论文12源完整数据、固定3K/6K/9.6K样本清单、每模型随机seed和逐trial outcome，属于“方法与大部分数据可访问、论文主数字不能字节级重建”。
- **本地核重**：候选确定后检索现有 `datasets.csv`、`papers.csv`、阅读笔记与更新目录，未发现 `EgoSteer`、`2607.09701` 或相同数据条目。

### 当前固定提交的子集库存

见 `egosteer_inventory.csv`。行数来自每个子集的官方 `meta/info.json`，文件数/字节来自固定 commit 的完整 tree API；8 子集恰好合计 3,001,216 episodes、974,544,367 frames。

## 暂缓：SUDA-400K

- 当前 commit `a0ab41d74b99d88096732ab229054ee4e736ed5c`，更新时间 `2026-12-03T17:34:37Z`；HF API `usedStorage=389,577,713,573` bytes，gated/manual。
- 卡称201,361组有风/无风配对、402,722条动力学序列；视觉子集从16,397条无风路线渲染三种光照，计划49,191段；明确要求排除 `official_holdout.json`，旧hash split可能含官方测试路线。
- **暂缓原因**：未声明许可证，访问为manual gated；当前卡还使用“计划生成”，无法把49,191视作已完成数量；关联 SUDA-Bench 的固定模型成绩/论文实验尚未在本轮一手页闭合。保留官方入口：<https://huggingface.co/datasets/AmurBear/SUDA-400K>。

## 排除：`MrBlue300632/calvin_rerobot`

- 2026-12-02创建并在本轮后持续逐episode上传，当前 API 已有至少51.1 GB/100,000+ sibling条目。
- 无 README、无许可证、无版本说明或独立AI实验；属于非机构账号对旧 CALVIN 的重打包/持续镜像，不能作为选题或事实来源，排除主清单。

## 其他仓库扫描结论

- Zenodo 12月3日新记录中 VISSSlib testdata-v0.6 是云/气象成像软件测试数据，不属于本项目四方向实际AI实验。
- 先前可见的 ExtremeDrivingIRL、RoboSimReady、NavOCR 已由00:35批次纳入；本轮不重复。

## 可交付小文件

- `egosteer_inventory.csv`：本轮派生的8子集版本/规模/许可库存，不含受限媒体或原始手部标签。
- `checksums.sha256`：派生库存与本报告的 SHA-256。

