# 2026-12-03/04 数据仓库增量复核（data_scan_0035）

## 建议纳入：ExtremeDrivingIRL（机器人 / 自动驾驶）

- 新发布：Zenodo 2026-12-03；数据原始 DOI `10.21227/2kn3-7t54`（IEEE DataPort）；Zenodo 镜像 DOI `10.5281/zenodo.24283333`，CC BY 4.0。
- 数据：2022–2025 年真实比赛/演示采集；20 个原始记录、4 个处理后文件、3 个事件的漂移标签；原始数据合计 1,191,037 行，24/36 列，100/150/190 Hz，GPS 约 8 Hz；处理后数据 230,237 行 × 61 列；标签 190,775 行（-1/0/1）；主 ZIP 159,474,550 B，MD5 `543b56c61f9f955c989ed25fe45546fe`。
- 实际 AI 实验：
  - IEEE Access 2026，DOI `10.1109/ACCESS.2026.3679032`：LSTM+MLP/时序预测，提前 200 ms 预测进入漂移，跨驾驶/漂移状态准确率 94.4%，并跨不同赛道评估。
  - Robotics and Autonomous Systems 2026，DOI `10.1016/j.robot.2026.105692`：K-means + Voronoi 稳定边界，车辆+驾驶员特征区分漂移/非漂移准确率 96.8%。
  - IEEE COINS 2025，DOI `10.1109/COINS65080.2025.11125774`：LSTM+MLP 漂移概率预测。
- 复现：记录附原始/处理数据、特征与事件清单、传感器校准/换算 Python 代码说明；模型训练代码未在 Zenodo 记录中单独列明，需在条目中如实注明。
- 划分/泄漏：数据按事件、年份、赛道与两套 driver–vehicle configuration 聚集；不得随机按时间行/重叠窗切分。建议 event/track-grouped holdout，且报告跨 configuration 泛化；同一连续记录的相邻样本进入两侧会造成强时间泄漏。
- 一手入口：
  - https://zenodo.org/records/24283333
  - https://doi.org/10.21227/2kn3-7t54
  - https://doi.org/10.1109/ACCESS.2026.3679032
  - https://doi.org/10.1016/j.robot.2026.105692
  - https://doi.org/10.1109/COINS65080.2025.11125774
- 核重：公开发现后才检索本地交付目录；无命中。

## 暂缓：Paderborn 跨轴承泄漏审计论文

- Zenodo 2026-12-03，DOI `10.5281/zenodo.24774108`，PDF CC BY 4.0；对旧 Paderborn 数据做真实 RF/SVM/1D-CNN/双模态融合/RAD-Net 实验。
- 数据/实验规模：6 个物理轴承、480 个 MAT 运行；每通道 122.9M 原始采样点；7,200 个不重叠 4096 点窗口。随机窗 99.65–99.85% Macro-F1；严格跨轴承 17.76–22.47%；6 折 LOBO pooled accuracy RF 1.88%、SVM 7.71%、1D-CNN 0.31%；健康误报 77.58–99.08%。
- 分割明确：train K001/KA04/KI04 2,880 窗；validation 同三轴承另 720 窗；test K002/KA15/KI14 3,600 窗；5 seeds（42/123/456/789/999）；零重叠窗口。
- 暂缓理由：论文声称代码/模型/统计包已归档，但当前 Zenodo 记录只有 PDF，且文字仍写“URL/DOI 将在投稿时注册”；无法核对代码与运行产物。另论文引用的 Zenodo 旧数据镜像 `10.5281/zenodo.15845309` 标 CC BY 4.0，但 Paderborn 官方页明确原始数据为 CC BY-NC 4.0，许可冲突；应以官方许可为准，不再分发镜像数据。
- 一手入口：
  - https://zenodo.org/records/24774108
  - https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter
  - https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter/data-sets-and-download
  - https://doi.org/10.36001/phmconf.2016.v8i1.2294

## 暂缓：2026 BioBuzz Movement Benchmark v1

- HF 创建 2026-12-03，commit `e362bd1560335a1a15ab47587298d532d9f4c4dc`，CC BY 4.0；262,144 个固定仿真移动，parquet 17,377,300 B（LFS SHA-256 `8d8baa0278c203f47a192fccf7de318fa49679ba786026ffa546298d10a63cef`），附仿真/评分/示例控制器。
- README 报告全量实验：Pedro+A* 成功率 98.68%，Bizzare Pathing v3（RL 神经策略）99.23%，并按类别报告碰撞/越线等指标。
- 暂缓理由：RL 模型、训练代码、训练数据和逐回合结果未提供；“Verified”只有作者声明；无论文/机构实验报告可独立核对。基准全部是公开 train split，若模型针对固定 262k moves 调参会泄漏；应增加隐藏或版本隔离 test。
- 入口：https://huggingface.co/datasets/Reedy-Creek-Robotics/2026-BioBuzz-Movement-Benchmark

## 排除/重复

- IVY-DMO：`https://zenodo.org/records/24779869` 描述声称含代码、场景、拆分、种子与结果，但已发布记录当前文件列表为空；原始数据不可访问，排除。
- RoboLoc-G v3：`https://zenodo.org/records/24752871` 是实质数据修正，但本地已交付记录明确以“无实际 AI 基准”拒绝，重复排除。
- Reactive Labs 三套 Harbor 机器人任务：任务/隐藏 verifier 可访问，但未发现已发布模型成绩或论文实验，排除主清单。
- cryo-FIB hackathon 3：`https://zenodo.org/records/24786597`，169 张 SEM、每图 3 个模型预测+1 个人工校正标签，CC BY 4.0；尚无公开提交结果/排行榜且第二组 169 张评估图未公开，暂不纳入。

## 本轮下载校验

- 仅提取合法小型文档代表子集，不改主仓库。文件位于 `data_scan_0035/extreme_driving_irl/`。
- PDF 论文 `zenodo_24774108/JSRT_2026_0035_DOI_Stamped.pdf`：SHA-256 `114b1677bf1a24dc033b1aecb74c30804cb7456154dff577d03a2d61b05a67e2`。
