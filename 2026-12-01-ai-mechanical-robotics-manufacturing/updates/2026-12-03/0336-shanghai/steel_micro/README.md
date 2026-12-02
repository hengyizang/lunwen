# D64 原始数据提取、清洗与切分审计

## 固定来源

- Zenodo DOI：<https://doi.org/10.5281/zenodo.19851246>
- 页面发布时间：2026-04-28，Version v1；技术元数据 Created/Modified 为 2026-05-26，两种口径分别保留。
- 官方文件：`Dataset + Metadata.zip`，301,907,090 bytes，MD5 `4fc9b0567c218e9e5290985da4d62a74`。
- 许可：CC BY 4.0。

## 本批实际取得的内容

执行环境对 301.9 MB 单文件下载很慢，因此没有把不完整 ZIP 冒充原件，也没有上传 301.9 MB 全包。脚本读取 ZIP 尾部中心目录，然后对所需成员做官方 URL byte-range 下载：

- `raw/Dataset_Patches_Microscope_Metadata.xlsx`：官方完整元数据，310,843 bytes，SHA-256 `f93390ad66c549ebb9e0305fcae8a665027fe71b3f8eab78c3d83cc77d94a7ea`；
- `representative_images/`：覆盖 3 个 microscope ID、所有可用倍率和两类相的 14 张 PNG；每个压缩成员解压后核对 ZIP CRC32；
- `official_file_inventory.csv`：从中心目录解析出的 5,558 项，含 5,327 PNG、2 个 XLSX 条目和 229 个目录项；
- `cleaned/metadata_clean.csv`：完整 5,327 行，未删除记录，仅统一固定排序并转为 UTF-8 CSV；
- `cleaned/group_multiplicity.csv`：228 个物理补丁组及其成像变体数；
- `cleaned/audit.json`：计数、分布和建议 split group；
- `representative_manifest.csv`：代表图来源、配置、大小与 SHA-256。

14 张代表图刻意集中选取每个 `(MicroscopeID, Magnification, Phase)` 单元中的首条记录，用于观察同一材料/补丁在成像域变化下的差异；它们不是训练子集，也不应用于估计模型精度。

## 复现

```bash
python clean_and_audit.py \
  --xlsx raw/Dataset_Patches_Microscope_Metadata.xlsx \
  --tail /path/to/last-1MiB-of-official-zip.bin \
  --output .
```

脚本要求 ZIP 尾部 1 MiB，因为中心目录位于 `[301237881, 301907068)`。脚本会固定选择代表图、按官方 URL range 下载、验证 CRC32，并重建全部审计表。完整 ZIP 的平台 MD5只引用 Zenodo；本批没有声称对未完整下载的全包重新计算 MD5。

## 分组键解释

- `SampleIDHarm`：20 个钢样 A–T；适合作为新材料泛化的主分组。
- `(SampleIDHarm, Phase, PatchID)`：228 个材料–相–物理补丁组；适合阻止同一配准位置跨训练/测试。
- `ID`：474 个成像配置标识，不是独立材料试验。
- `MicroscopeID` 与 `Magnification`：用于跨域/跨倍率测试；不能替代材料或 ROI 分组。

在独立图像 80/20 假设下，一个含 `m` 个变体的物理补丁组跨集合概率为 `1 - 0.8^m - 0.2^m`。结合实测多重性分布，理论期望约 225.26/228（98.8%）的物理补丁组跨 train/test。由于论文未发布实际 split manifest，这个数字是风险量化，不是对作者具体随机划分的反演。

