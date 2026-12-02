# 2026-12-02 23:50（上海）AI × 智能制造增量

本批新增 PCB-IND（D60 / P58）：真实量产 PCB 外层蚀刻 AOI 缺陷检测数据。选题和事实只来自 Scientific Data/PMC 正文、Zenodo 官方记录与实际下载的官方 v4 压缩包；GitHub 仅用于交付前核重与写入。

## 结论

- 数据首次公开：2025-12-19；当前交付版本：v4，2026-04-24；论文上线：2026-06-27。三种日期分别记录。
- 官方 v4 含 4,789 张 300×300 ROI、8 类缺陷，官方声称 5,932 个实例。逐文件审计发现 YOLO 有 5,932 条原始标注行，但其中 1 条为零高度框；YOLO 有效框、COCO annotation 和可解析 VOC object 均为 5,931。
- 官方 8:1:1 划分为 3,833/478/478 张图。没有跨集合逐字节相同图，也没有同批次同侧、序号差 1 的跨集合对；但 54 个 BatchID 横跨 train/val、63 个横跨 train/test、8 个横跨 val/test，共 125 个批次和 1,233 张图涉及多集合。该划分不能证明跨生产批次泛化。
- 三份图像副本（YOLO/VOC/COCO）逐字节一致；标注语义却有两个反例：`5799_t_038` 的 YOLO/VOC 含零高度框而 COCO 省略，`6194_b_017.xml` 是 249 字节 NUL 文件，而 YOLO/COCO 对应标注有效。
- 论文真实训练了 11 个检测器。YOLOv8n 的 mAP@0.5 最高（0.762），YOLOv8l 的 mAP@0.5:0.95 最高（0.581）；RT-DETR-r18 precision 最高（0.806）。论文公开 RTX 4090 24 GB、PyTorch 2.3.1 和统一划分/配置，但未在出版方正文给出 epoch、batch size、optimizer 或随机种子，因此复现等级为“部分可复现”，不能把“统一配置”理解为配置已完整披露。

## 本批文件

- `candidate_review.csv`：候选取舍与原因。
- `datasets_added.csv` / `papers_added.csv`：追加到核心索引的 D60 / P58。
- `pcb_ind/model_results.csv`：论文表 6 的 11 个模型结果。
- `pcb_ind/release_audit.json`、`batch_split_audit.csv`、`cross_split_adjacent_sequences.csv`、`annotation_anomalies.csv`：官方 v4 的可复核审计。
- `pcb_ind/representative_images/`：CC BY 4.0 的 16 张确定性代表子集（每类各 1 张 train、1 张 test）及原始 YOLO 标签，共 22 个框。
- `pcb_ind/representative_annotations.csv`：子集框、来源批次、文件大小和图像 SHA-256。
- `pcb_ind/analyze_pcbind.js`：从完整官方包重建审计的脚本。
- `pcb_ind/official_metadata_clean.json`、`official_file_inventory.csv`、`ATTRIBUTION.md`：版本、文件、许可和归属。
- `SHA256SUMS`：本批所有文件（该清单自身除外）的 SHA-256。

## 复核命令

```bash
node pcb_ind/analyze_pcbind.js /path/to/PCB-IND_v4_extracted pcb_ind/rebuilt_audit
sha256sum -c SHA256SUMS
```

完整官方包不重复上传；本批只重分发许可允许的最小代表子集和派生审计表。完整包入口：<https://doi.org/10.5281/zenodo.19723114>；论文：<https://doi.org/10.1038/s41597-026-07684-4>。
