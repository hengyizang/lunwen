# AI × 机械增量复核（2026-12-03 上海）

本目录只保存官方 Zenodo 固定版本归档、机构元数据与独立审计结果；没有修改主仓库。候选发现和事实核对来自出版方、Harvard Dataverse、CWRU 机构页、OEDI 与 Zenodo。GitHub/本地材料只在候选成立后用于核重，未用于选题。

## 建议收录 1：故障诊断 + 校准 + XAI + LLM（论文与软件/结果包均新增）

- 论文：Yelmen et al., *Uncertainty-Calibrated Fault Diagnosis with XAI-Grounded LLM Explanations*, Sensors，2026-11-26，DOI `10.3390/s26237478`。
- 固定软件版本：Zenodo v1.0，version DOI `10.5281/zenodo.24284078`，concept DOI `10.5281/zenodo.24284077`；2026-11-16 发布；MIT。
- 原始数据：
  - TEP：Harvard Dataverse V1，DOI `10.7910/DVN/6C3JR1`，2017-07-06；4 个 RData，ZIP 约 1.3 GB；52 过程变量、20 故障类、每组 500 次模拟运行；自定义条款为公共领域奉献并要求署名，不应简单写成默认 CC0。
  - CWRU：CWRU Bearing Data Center，0–3 hp、12/48 kHz、DE/FE/BA 振动；机构页没有可核对的明确再分发许可，因此本目录不复制原始 `.mat`。
- AI 实验：XGBoost、1D-CNN、KAN、LSTM、Logistic Regression；温度缩放、选择性预测、Integrated Gradients；GPT-5 Mini、Qwen3.5-9B、DeepSeek-V4.1-Flash-1017、GLM-5.3-Flash 生成解释。
- 规模/划分：TEP 60 点窗口、步长 10、36,000 训练窗/7,500 测试窗，按 simulation run 分组；CWRU 1024 点窗口、步长 128、7,259/3,066 窗，按同一 0 hp 记录内的时间段切分。五模型比较为 5 folds × 5 seeds。
- 论文主要结果：TEP XGBoost macro-F1 `0.9160±0.0008`（五个 fold-level seed means）；CWRU 1D-CNN `0.9976±0.0032`，但这是同记录内时间切分。0 hp 训练迁移到独立 3 hp 记录时，3 通道 1D-CNN macro-F1 降至约 `0.515`。
- 解释实验：官方归档含 1,296 条 model-condition 记录（1,232 回答、64 系统级 abstention）。本地重算 clean EA@1：TEP Plain `0.3854` → XAI-Grounded `0.9792`；CWRU `0.3000` → `1.0000`。这证明模型遵循给定归因，不证明物理根因正确；论文的错误排序对照也显示 LLM 会忠实跟随错误排名。
- 校准：TEP clean ECE `0.0181→0.0133`；70% coverage 风险 `0.0148`，但加噪后校准大幅恶化。
- 泄漏/泛化审计：主 CWRU train/test 在同一录制内，不能当独立轴承泛化。归档中的旧 window-level fold 审计显示每 fold 有 70 个验证窗与训练窗共享原始样本（约 4.8%）；修订后的 `fold_data` 在原始信号分段后才建窗，消除此交叉。即使“leakage-free”，不同 seeds 复用 folds、扩展训练段跨 folds 重叠，统计上仍非独立重复。
- 复现边界：代码、所有 1,296 LLM 记录、结果表、图和病例均在固定 Zenodo 包中；完整重跑仍需约 1.3 GB TEP、CWRU 原始文件、GPU 环境及 OpenAI/Together API，托管模型会随服务变化。

### 已下载并验证

- `xai_llm_v1.0.zip`：2,124,745 bytes；MD5 `6f5d50884309e7e556f26a498e1b0590`（与 Zenodo 一致）；SHA-256 `f8761e5070f827ee47bf168efb0ea59f996e0222daae582b758d611c17fad9d1`；113 项、解压 4,601,387 bytes；ZIP CRC 通过。
- `audit_results.json`：从原始 CSV/JSON 独立重算记录数、clean explanation metrics、TEP 模型指标、CWRU cross-load 五种子均值以及 overlap 诊断。

## 建议收录 2：MS‑VibMambaNet（新增论文，关联已有 D55）

- 论文：Said et al., *Leakage-Resistant Multi-Sensor VibMamba Network for Interpretable Gearbox Fault Diagnosis Under Variable Load Conditions*, Eng，2026-12-01，DOI `10.3390/eng7120679`。
- 数据：OEDI submission 623，2018-06-02 首发、2025-10-08 更新；20 个源记录（healthy/broken-tooth 各 10）、0–90% 十个负载、四传感器、官方 ZIP 35.05 MB、CC BY 4.0。主仓库已存在 D55，因此只应新增论文并关联 D55，不能新增重复数据集。
- 模型/评测：multi-scale convolutional tokenizer + sensor attention + bidirectional selective state-space；主结果 accuracy `0.981`、F1 `0.982`、ROC-AUC/PR-AUC `0.997/0.997`、Brier `0.021`、ECE `0.018`；LOLO F1 `0.977±0.004`，ROC-AUC `0.994±0.003`。相对 CNN–BiLSTM–GRU 仅 +0.003 F1/+0.002 ROC-AUC；0.91M 参数、2.8 ms/window（基线 1.42M、5.4 ms）。
- 关键限制：只有 20 个文件，LOLO 仍为同台架；2000-window 主分析不同于透明示例的 404-window 子集；出版方明确说未提供源文件分配清单、prediction ledger、权重、main segmentation settings、校准成员、硬件与 timing protocol。故建议标记“论文可收录、精确复现不完整”，不要把其 `leakage-resistant` 当成已由公开工件独立验证。
- 官方 OEDI ZIP 在当前环境被策略返回 HTTP 403；没有改用镜像，也没有伪造哈希。由于 D55 已记录这一阻断，本轮不重复制作数据工件。

## 拒收/暂缓

- `10.3390/s26227161`：实际 AI 实验充分，但数据可用性仅“向作者申请”，不满足可访问原始数据硬门槛。
- `10.1016/j.ijmecsci.2026.112238`：出版方当前页日期为 2026-12-01，但首次公开约 2026-10-26；实验室 bearing 原始数据和完整复现包未核到公开入口，暂缓。
- `10.1016/j.compeleceng.2026.111483`：当前期次较新，但首次公开为 2026-09-22；未核到固定复现归档，且不是本轮高质量最新增量。

## 官方入口

- Sensors 论文：https://doi.org/10.3390/s26237478
- Zenodo 固定版本：https://doi.org/10.5281/zenodo.24284078
- TEP：https://doi.org/10.7910/DVN/6C3JR1
- CWRU：https://engineering.case.edu/bearingdatacenter/download-data-file
- Eng 论文：https://doi.org/10.3390/eng7120679
- OEDI：https://data.openei.org/submissions/623
