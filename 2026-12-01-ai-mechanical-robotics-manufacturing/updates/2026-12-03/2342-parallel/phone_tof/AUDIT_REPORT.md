# 23:42 轮交叉复核结论（上海日期 2026-12-03）

## A. 建议纳入：phone + ToF 机器人工作空间重建数据与复现包

- **官方记录**：<https://zenodo.org/records/24755681>；数据 DOI `10.5281/zenodo.24755681`。
- **时间/版本**：Zenodo `publication_date=2026-12-02`，API 创建 `2026-12-02T18:41:44Z`，版本 `1.0`。关联 Machine Vision and Applications 稿件仍是 manuscript；当前不能虚构论文 DOI 或把未来正式期号当发布日期。
- **规模/单位**：官方记录 11 个文件共 `9,342,222,281 bytes`。三次采集共 3304 帧：两次训练采集 1457+500=`1957` 帧，独立评估采集 `1347` 帧（其中 1342 帧有有效 ToF 深度）。原始分辨率 `3840×2160`，训练时缩放为 `960×540`。RGB/ARCore 手机位姿、OAK-D SR PoE 注册 ToF 深度（16-bit mm）、归一化幅值、玻璃/加载掩码均公开。
- **许可**：数据、元数据、数值输出 `CC BY 4.0`；作者代码 `MIT`；复用的 DN-Splatter 深度损失文件保留 `Apache-2.0`。
- **实际 AI 实验**：Splatfacto-depth/3D Gaussian Splatting，比较 colour-only、ungated depth、同覆盖率 random mask、amplitude gate 多个监督臂。主表中 primary support / all-valid ToF 的深度 MAE（mm）分别为：colour `131.7±6.0 / 367.6±4.7`；ungated `118.1±4.0 / 260.2±2.9`；random `118.2±3.3 / 262.8±1.2`；gate 0.15 `126.6±2.0 / 389.0±3.9`。因此“幅值门控必然提高几何精度”不成立；它只在特定 support 下可能改善，all-valid 指标反而明显变差。
- **划分/实验单位**：固定 session holdout：训练 `images/frame_00000..10499` 中实际 1957 帧，评估 `frame_20000..21346` 共 1347 帧；三种子 43–45并有重复训练。记录另含 MuSHRoom `vr_room`/`honka` 外部验证，但 MuSHRoom 原始数据沿用上游许可且未镜像。
- **泄漏/外推边界**：训练与评估是**同一机器人工作空间、同一设备链的不同采集 session**，不能表述成跨场景、跨站点或跨硬件泛化。相机位姿是 3304 帧联合 realignment；冻结快照明确含 held-out loop/ICP 边，故属于带测试采集位姿精化的 transductive geometry evaluation。README 声明训练初始化点云只由训练帧重建，降低了直接图像/深度进入训练初始化的泄漏，但不能消除上述同场景和联合位姿精化边界。
- **复现状态**：`verify_tables.py` 在本地通过 `2732 checks`；训练/评估代码 `compileall` 通过。数值包可复算表格/图，但 checkpoints 未随包发布，完整模型级重跑需按固定环境重新训练；本轮没有下载约 9.24 GB RGB/depth 原始三采集包，因此未声称完成 raw-data evaluator。

### 已提取和核验的官方文件

- `audit_2342/zenodo_24755681.json`：官方 API 快照。
- `audit_2342/phone_README.md`：SHA-256 `626ddb6bb1c5639629d6f2fdd81b5f46d0c94772cdb841aa90c583e6662180ed`。
- `audit_2342/phone_mva_numeric_reproduction.zip`：`3c22199eb5a8ac78c8a3b2d204957e9fc7c667e4748ce3f901cfdf52dfff66e0`；官方 MD5 `38459a2612173fd2565e71007e607324`。
- `audit_2342/phone_scan13m_split_poses_metadata.zip`：`92a1984d707772d65d2eabeee6a597b5e444b20091affe37e8b8343c826ccf44`；官方 MD5 `b83e5fd7ebe28280ad21ed70665ca1a5`。
- `audit_2342/phone_mva_training_code.zip`：`bd088e71cbe610d0b23570eca9403ca9e6d0daa9ad33bcc0c776b6976d5600ef`。
- `audit_2342/phone_mva_evaluation_code.zip`：`48893afc4c4c11bd3118b2feca02956937b506c6ea3fa66698a8daa8e38924e6`。
- `audit_2342/phone_MANIFEST.sha256`：`835ae75b63bbb03928e7e13df51a724429fc8a5f34bddfb27077cff6c1963f46`。
- 解包目录：`audit_2342/phone_numeric/`、`phone_meta/`、`phone_train/`、`phone_eval/`；共 525 个文件。

## B. 明确排除：uNAS Zenodo 记录（包内容与描述不匹配）

- 官方记录：<https://zenodo.org/records/24753337>，DOI `10.5281/zenodo.24753337`，2026-12-02，CC BY 4.0，单个 `uNAS-master.zip` 124,547 bytes（MD5 `9b79cfd3f788fcf593f8c33962e630dd`；本地 SHA-256 `488b908aed7852f4a2c80556be895b082a0e29e1512bf6c972bc490b092d6f17`）。
- 记录描述声称在 LCIR/highD/exiD 上做五次训练和 STM32 编译，但归档实际是通用 μNAS 代码，README/配置/源码中没有 LCIR/highD/exiD 数据适配器、划分、结果表或板上测量；静态全文检索无这些关键词。
- 资源类型标作 Dataset，实际只含代码；metadata `version` 为空。缺乏可在此固定包内核对的 lane-change AI 实验与对应原始数据，**不进主清单**。路径：`audit_2342/uNAS-master.zip`、`audit_2342/uNAS_extracted/`、`audit_2342/zenodo_24753337.json`。

## C. 暂不纳入：当日 rotor fault 论文

- 官方论文：<https://www.mdpi.com/2075-1702/14/12/1445>，DOI `10.3390/machines14121445`，实际在线日期 2026-12-03（不是只按未来期号推断）。
- 优点：ResNet1D–Transformer+FiLM；MaFaulDa/CWRU；先按 acquisition record/file 做 70/10/20 再切窗，五折也按 record，避免重叠窗跨分区；报告 99.34% 常规准确率、CWRU 83.44%、跨转速 89.12%、未见故障严重度 77.78%。
- 阻断点：论文未提供代码；MaFaulDa/CWRU 官方页面未明确可再分发许可证。原始数据可下载不等于许可已核清。按本项目“许可+可复现实验信息”硬门槛，本轮只列候选，不进主清单。

## D. 去重/无新增

- Bi3 + TRACER 已存在为 D88/P79/P80，且先前批次已做完整 ZIP Range、split 与 participant-pair 修正；本轮不重复交付。
- RoboLoc-G v3 已在 22:32 批次明确因无实际 AI 基准而拒绝；本轮不重复。

