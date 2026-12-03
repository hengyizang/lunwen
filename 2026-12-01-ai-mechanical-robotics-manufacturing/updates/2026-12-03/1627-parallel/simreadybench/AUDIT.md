# SimReadyBench 独立核验（2026-12-03）

## 结论

可进入主清单，但应标为“2026-10-20 首次公开、2026-11-18 HF 数据仓最新提交；官方项目页 2026-12-03 更新”，不能标成 12 月 2–3 日首次发布。它只有数据集 DOI `10.57967/hf/11156` 与软件引用，未找到论文 DOI。

## 日期、规模与固定版本

- 首次创建/提交：`2026-10-20T04:40:46/47Z`；DataCite 注册：`2026-10-20T23:14:53Z`。
- 当前仓库：`5ecafa8612a5d16d83869587a1018bf5e3d75d00`，`2026-11-18T03:31:13Z`。
- 项目页响应头 `Last-Modified: 2026-12-03T07:31:30Z`；仅证明页面部署/修改，不证明 HF 数据同日变化。
- 99,085 个文件，逻辑大小 47,951,307,652 bytes；HF `usedStorage` 24,142,979,714 bytes，口径不同。
- Dataset Server 为 14,113 行/26 configs/61 splits；这是重叠投影之和，不是独立样本数。`tasks/nv100` 100 行；`references` 125 行（NV100 100 + NV25 25）。
- 数据卡版本 `1.0.0`；DataCite `version=5540253`，必须分开记录。

| 层 | 固定值 |
|---|---|
| HF repository | `5ecafa8612a5d16d83869587a1018bf5e3d75d00` |
| NV100 payload | `c56694fe51cda7833bea4a0e4b6e6ae255f72182` |
| NVIDIA source | `nvidia/simready-assets@f4860aa0c75607adb50a78bf96e77510bffc040f` |
| evaluator / reference set | `2.2.0` / `nv100-v1` |

榜单 JSON 另有 results source `9b4845481387d2ba5f84ad2e7314b754e0c16416`、cost source `988adfa176c7e788164a8c4d07f32d5c59bf6018`、benchmark source `71bc6cbc6e6001aec9a71667f2c60f7aa72aa6af`；它们不是当前 repository 或 payload SHA。

## 许可

- 数据卡顶层标签为 MIT，但 README 明确写的是 benchmark code MIT。
- NVIDIA source assets 明确保留 CC BY 4.0 与归属要求。
- DataCite `rightsList` 为空。
- 不得把整个 48 GB 仓库笼统写成 MIT。本包保留两份许可证原文，代表结果已删除 reference/candidate 图像，只留下官方元数据与数值字段。

## AI 实验与 split

`leaderboard.json` 有 13 个模型/推理强度/harness/CAD 配置：11 个配置对 100 对象各做 3 次，2 个早期 CAD 配置各做 4 次，共 4,100 final slots、4,127 executions（含额外重试）。

- ChatGPT 6.2 Astra low + Codex：formal `99.5652`、visual `59.0795`、kinematic `5.3548`。
- DeepSeek V4.1 Flash + Terminus 2：`86.3243 / 35.3649 / 0.0524`。
- NVIDIA Nemotron 3.5 Super VL + Terminus 2：`76.6861 / 21.5210 / 0.00499`。
- 四个配置 formal 达 100，正式合规指标饱和；视觉最高约 59、运动学最高约 5.35，不能把 formal 100 解释为完整重建成功。

这是公共 benchmark/test 集，无 train/validation/private holdout。相同 100 对象用于所有配置，适合配对比较，但在 NV100 上调参再报告同一 NV100 会过拟合。任务输入、参考图和源资产均公开，预训练污染无法排除；协议虽把外部检索/导入 USD 判为失败并要求完整 trajectory，仍不能替代密封留出集。模型、harness、推理强度与 CAD skill 是混杂因素，跨行差异不能全部归因于模型。

## 复现

Linux x86_64、Python 3.12、Docker Engine/Compose、Harbor `0.24.0`；agent 4 CPU/8 GiB，verifier 4 CPU/16 GiB；64 authoring turns、最多 5 次正式反馈；评估器 `2.2.0`；几何每对象 65,536 个表面采样，运动学 17 个确定性 probe states，Blender 4.3.2 CPU Cycles 256 samples。成本字段混有 Harbor 报告值与估算值，不能当作已核验发票。

## 官方来源

- https://huggingface.co/datasets/hcltech-robotics/simreadybench
- https://hcltech-robotics.github.io/simreadybench/
- https://datasets-server.huggingface.co/size?dataset=hcltech-robotics/simreadybench
- https://api.datacite.org/dois/10.57967/hf/11156

完整 13 行与 measured/eligible 覆盖见 `leaderboard_summary.csv`；机器可读日期、规模、版本与许可分层见 `metadata_snapshot.json`。
