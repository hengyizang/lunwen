# L-PBF NoCTUS/SVM/RF 工件审计

来源：[Zenodo 10.5281/zenodo.24811619](https://doi.org/10.5281/zenodo.24811619)，2026-12-04 05:45 UTC首次公开，CC BY 4.0。

- `Supplementary Code and Data.zip`：6,193,524,730 bytes，平台MD5 `49280da93b7b5825b3048bb18ab90432`；未镜像进Git。
- `README.md`：3,581 bytes，平台/本地MD5 `f1b4032800c8e782adc0f9ba6f233727`。
- 工件含四个已执行notebook、原始/预处理数组、NoCTUS/SVM/RF模型、预测、校准、超参结果与requirements；Python 3.12.2、seed 42、RTX 4070/i7-12700F/64GB。
- 开发集6个试件×115保留层=690图，按层80:20拆分后旋转增广；相邻层跨分区会抬高开发val。最终12个物理试件/1,590层完全独立于开发试件，是更可信的外部单位。
- 最终CNN-BCE报告accuracy 99.47%、balanced accuracy 87.71%、macro-F1 91.38%、mIoU 85.22%、ROC-AUC 99.23%，POD a90/95为432.9µm。像素数和层数不当作物理重复数。

Zenodo元数据要求引用associated publication，但未提供可核文章DOI；因此本批只建数据/软件记录D205，不虚构P条目。
