# CADBench provenance and license boundary

- 作者数据页：https://huggingface.co/datasets/DeCoDELab/CADBench
- 数据DOI：`10.57967/hf/8666`
- 固定revision：`7cf5b3ec195228e4342cfa534d25662d36e96cbc`
- HF API：创建2026-02-21，最后修改2026-06-10；当前逻辑下载80,229,154,806 bytes，解包103,734,295,182 bytes；六split各3,000对象。
- 论文：https://arxiv.org/abs/2605.10873v2 （v1 2026-05-11；v2 2026-06-18）

HF API的`usedStorage=650351759824`包含仓库/Xet历史，不等于当前逻辑数据大小；主清单使用数据卡的`download_size`和`dataset_size`，两种口径均保存在 `hf_api_fixed_summary.json`。

论文Appendix D明确这是复合许可集合，而不是单一开放许可证。Fusion 360只许可非商业研究；Objaverse还需逐对象检查CC许可。因此本批不下载或再分发任何CAD/mesh/image原件，只保存作者入口、固定revision、规模/split摘要与 `license_matrix.csv`。

六个split全部公开，评测答案/对象也可访问；它们不构成隐藏测试。B/F/E/A按B-rep face count分层，M/O按嵌入多样性抽样；五种输入模态共享同一个CAD对象ID，任何统计推断都应以对象为实验单位。
