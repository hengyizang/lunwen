# 多材料逆向设计数据与代码审计

- 正式论文：Nature Communications，2026-11-30，DOI `10.1038/s41467-026-79592-5`；首次公开是 Research Square v1（2026-02-20，`10.21203/rs.3.rs-8760116/v1`）。
- 数据：Zenodo v1，2026-08-27，DOI `10.5281/zenodo.22125381`，CC BY 4.0。完整两个文件均保存。
- 平台 MD5：CSV `4f71184e2dff2146c0dea4104ef2293e`；Python `f5e9a562f3f7b60afc9ba2a09a63aaee`。

## 实际 AI 证据

论文以 3×3×3 二相体素和 FEA 曲线训练 forward surrogate 与 inverse generator；报告 forward `R²=0.9874`、inverse `R²=0.9707`，HCC 两案例 NRMSE `0.03150/0.04655`，并做 PLA/TPU FDM 与 Instron 压缩展示。

## 实际文件复核与不可隐藏的差异

1. 论文声称 8,000 个唯一 FEA 样本，方法写 70/30 随机划分，结果又称 2,000 个“new test cases”。官方 CSV 实际为 **6,839 行×49列**，去除 80 个完全重复行后仅 **6,759 个唯一行**。
2. 第1列恒为0；随后为21个应力点和27个体素位。作者脚本用48个列名读取49字段，pandas会把恒0列隐式作为索引。
3. 发布脚本只取 `min(1000, len(data))` 的前1,000行，并以 `validation_split=0.2` 训练 forward model；它不实现论文的8,000样本/2,000测试协议。生成阶段还需要未发布的 `test.csv` 和训练权重。
4. 因此公开工件可核数据和网络结构，但**不能逐字节复现论文主表**。无环境锁、seed、训练权重；物理验证未披露重复试件数/误差条，UAV护罩是设计/仿真展示。

`representative_unique_200.csv` 从去重后数据按硬相体素数排序并等距抽取；脚本可重建。
