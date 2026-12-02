# 2026-12-02 16:40（上海）增量：LUSITANOv2 产线织物缺陷基准

本轮轮换到 **AI × 智能制造**，新增 D52/P49。事实来源为 Zenodo 版本化数据页、官方发布文件和期刊全文；GitHub 仅用于核重与交付。

## 实质增量

- LUSITANOv2 v1 于 2026-09-23 公开，包含 25,120 张 4096×1024 RGB 线扫图像、18,557 个缺陷框；37.6 GB，CC BY 4.0。
- 数据采自实际运行的葡萄牙织物生产线。配套论文在 2026-09-24 上线，实际比较 YOLOv12n、Faster R-CNN、RT-DETR-L 和九种单类异常检测器，并做分辨率和跨数据集零样本实验。
- RT-DETR-L 的测试 mAP@0.5 为 0.610；YOLOv12n 为 0.592。单类方法最佳为 SuperSimpleNet，图像 AUROC 0.72。
- 本批实际下载官方 457,000 字节标签包并逐行解析。其 SHA-256 与官方清单一致：`b878d857886f11c09cbbabd448f3125ed6ba6e5ca9f1ec95e17ff2de23909c0b`。

## 新发现的复现风险

1. **时间分区交错。** 12,654 个有缺陷标签文件名带毫秒时间戳。相邻时间差不超过 1 秒的 6,634 对中有 3,029 对跨 train/val/test；按相邻间隔≤1秒成段时，1,300 个段混合多个分区、覆盖 6,725 个标签文件。76 个采集日中 72 日同时进入三个分区。
2. **单类别发布仍含多类别ID。** 官方 `dataset.yaml` 只声明类别0，但标签包有 68 行类别1、16行类别2，分布于69个文件；另有3个零面积框。清洗后有效框为18,554，与论文几何统计一致。
3. **风险解释边界。** 时间邻接强烈提示相邻产线帧/同材料程序跨分区，但仅凭文件名不能证明它们是同一物理缺陷或同一布卷。更严格复现应按布卷、生产批次或至少连续时间块分组留出。
4. **旧README未完成。** 官方小型 README 仍写着“选择最终许可/补最终引用”的占位语；本批以 Zenodo 记录的 CC BY 4.0 和 DOI 为准，同时原样保留该不一致。

## 文件

- `datasets_added.csv` / `papers_added.csv`：主索引增量。
- `candidate_review.csv`：四个较新候选及未进入核心的原因。
- `lusitanov2/model_results.csv`：检测、分辨率、迁移和单类异常结果。
- `lusitanov2/label_split_audit.csv`：标签文件、类别ID和零面积框复算。
- `lusitanov2/temporal_split_audit.csv` / `closest_cross_split_pairs.csv`：时间泄漏风险。
- `lusitanov2/label_anomalies.csv`：全部87条需处理的标签行。
- `lusitanov2/representative_clean_labels.csv`：实际提取的代表性原始/清洗标签。
- `lusitanov2/audit_labels.py`：确定性重建脚本。
- `lusitanov2/official_*`：官方小型元数据原件。

## 官方入口

- [数据 v1](https://doi.org/10.5281/zenodo.22150068)
- [论文 DOI](https://doi.org/10.3390/electronics15194403)
- [期刊全文](https://www.mdpi.com/2079-9292/15/19/4403)

本批不镜像37.6 GB图像，只保留官方入口、校验和、合法的小型标签证据与清洗结果。
