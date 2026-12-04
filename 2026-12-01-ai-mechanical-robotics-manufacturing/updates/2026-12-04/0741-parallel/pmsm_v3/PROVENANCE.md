# PMSM v3 provenance

- 官方记录：https://zenodo.org/records/24275093
- 版本DOI：`10.5281/zenodo.24275093`
- 概念DOI：`10.5281/zenodo.22744389`
- 记录创建/更新：2026-11-16
- 许可：CC BY 4.0
- 配套论文：https://doi.org/10.3390/act15100539 （2026-10-14上线）

## 官方覆盖

Zenodo v3共7个文件、1,651,440,334 bytes。`Training_constantspeed.zip`为17,128,603 bytes，MD5 `1ee350d626aafc42ea4554e1380befec`；五个Monte Carlo 7z分卷约326.8 MB/份。完整文件名、字节数、官方MD5和直链保存在 `zenodo_api_record_24275093.json`。

基础ZIP已完整下载并核对MD5，含5800–7100 rpm的14个CSV。每个CSV为18,009行、12列：9,009行Nominal和九个故障类各1,000行，总计252,126行。ZIP仅用于隔离核验，未纳入仓库。

## 代表子集

`extract_representative.py`对每个转速和每个Operation类别分别取10个包含端点的等距原始行，共1,400行。`constant_speed_14x10x10_representative.csv`保留所有12个原始字段，并增加转速、来源文件和零基原始行号。精确原件和代表文件校验见 `extraction_summary.json`。

该子集只用于检查schema、类别、速度覆盖和清洗流程，不能代替论文的10-sample window averaging、按完整转速留出或五个Monte Carlo分卷。
