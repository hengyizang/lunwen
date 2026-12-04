# 硬件编码多模态人工感知数据审计

- 论文在线日：2026-11-25；Science Advances期号日2026-11-27；DOI `10.1126/sciadv.aek1093`。不把12月校方新闻日作为首发。
- Zenodo v1：2026-09-26，DOI `10.5281/zenodo.22972999`，CC BY 4.0，共69.7 MB。本批完整保存6.8 MB `raw.zip`、官方README和64 kB代码快照。
- `raw.zip`平台MD5 `bf60da1166dfbc0117eb8a8600cb37ae`，本批SHA-256 `8d168b12b9bd96751428d0daed85d8c8aca1905eabef6ce4112acaa971fbdedf`；压缩包内2,563 entries（2,550 files）、21,283,584 uncompressed bytes。

主分类为8类×3独立device×10日期×每组合10 trials=2,400条；按日期10-fold，每折1天test、1天validation、8天train。三通道CWT(96×256)准确率95.46%，单混合通道71.83%。另有150条motorized external test和90条contact-position test，不参与训练/验证/调参。

日期完全隔离，但三个device均跨train/val/test，不是device-held-out；对象/装置重复。独立motorized/contact-position测试提供更强条件变化证据。采样约50 Hz，传感器幅值为arbitrary units。Zenodo只明确数据CC BY；代码快照内若无独立LICENSE，不把数据许可扩写为代码许可。
