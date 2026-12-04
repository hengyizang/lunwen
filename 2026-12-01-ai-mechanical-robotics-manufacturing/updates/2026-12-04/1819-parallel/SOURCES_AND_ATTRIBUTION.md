# 来源、归属与再分发

## D213 / P203

- 论文出版方：MDPI，<https://www.mdpi.com/2504-2289/10/12/416>，DOI `10.3390/bdcc10120416`，2026-12-03。
- 数据发布方：UCI Machine Learning Repository，<https://archive.ics.uci.edu/dataset/179/secom>，DOI `10.24432/C54305`。
- 数据归属：McCann, M. & Johnston, A. (2008), *SECOM*。UCI页面声明CC BY 4.0。
- 本批再分发：`secom_clean_representative_200.csv.gz`从完整官方包抽取，含源序中的前13条失败与前187条通过记录并恢复源顺序；只添加稳定列名并拼接标签/时间戳，未插补、缩放、删列或改标签。完整原包已校验后保留UCI入口。
- 论文代码许可未明确，本批没有镜像论文代码。

## D214

- 数据固定版本：Garciandia-Irisarri, U.; Sumper, A.; Bullich-Massagué, E. (2026), <https://doi.org/10.5281/zenodo.24785173>，v1.0，CC BY 4.0。
- 软件固定版本：同作者，<https://doi.org/10.5281/zenodo.24785618>，v1.0.0，MIT。
- 本批再分发：只镜像214,912-byte MIT软件ZIP，以及CC BY 4.0的README、字典、manifest和Zenodo API元数据。15个Parquet共约5.02GB，保留官方入口而不镜像。
- 日期口径：Zenodo元数据`publication_date=2026-12-03`，record实际`created=2026-12-04`；两者不是同一含义。关联论文仍为submitted/unpublished。

## D215

- 发布方：Mendeley Data / Imam Abdulrahman Bin Faisal University，Ali Alqarni (2026)，<https://data.mendeley.com/datasets/27xts4ddtx/1>，DOI `10.17632/27xts4ddtx.1`，v1，CC BY 4.0。
- 本批再分发：`audit/`内训练、消融、盲测代码和结果从完整官方包逐字节抽取；`data__representative_200.csv`按每种材料的Case 6前50行及Cases 1–5各前10行抽取。完整官方包已校验后保留Mendeley入口。
- 关联稿只有稿号`RINENG-D-26-26016`，本批没有把投稿状态写成已发表论文。

## 发现与交付边界

选题和事实未以既有GitHub或本地资料为来源。GitHub仓库只用于查重、保存上述一手来源工件和更新索引。大文件未镜像时，主清单明确写出官方入口、固定版本、文件数、字节数和覆盖范围。
