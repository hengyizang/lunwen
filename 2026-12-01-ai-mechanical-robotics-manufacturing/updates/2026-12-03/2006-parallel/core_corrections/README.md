# 20:06 上海轮：D111–D115 / P98–P102 独立日期与版本复核

本包只记录需要主线程判断的实质纠错。选题与事实核验来自出版方、Zenodo、Mendeley Data、Hugging Face 固定页面及 arXiv 公开记录；本地核心表仅在公开事实核验完成后用于定位字段。

## 建议合并的纠错

### D111：Zenodo v1 的公开日期不能用草稿创建日或后续元数据修改日代替

Zenodo 固定记录 `10.5281/zenodo.20807885` 当前明确显示：

- `Published November 16, 2026 | Version v1`；
- Technical metadata `Created June 23, 2026`；
- Technical metadata `Modified November 24, 2026`；
- 单文件 `Dataset.xlsx` 50.2 kB，MD5 `01e6668f7076129fe7bf13ab79482267`；
- CC BY 4.0；资源类型在页面上是 `Publication`。

Zenodo 官方生命周期说明指出：记录在草稿完成并执行 publish 后才成为公开 record，DOI也在 publish 时注册；发布后元数据可以修改，但文件与PID不能修改。因此：

- `2026-06-23` 是技术创建/草稿时间，不应作为首次公开日；
- `2026-11-24` 是元数据 Modified，不是新版本发布日期；
- v1 的首次与版本公开日都应为 `2026-11-16`；
- `version_or_revision` 应承认落地页明确的 `v1`，同时可保留 fixed record 号。

官方证据：

- https://zenodo.org/records/20807885
- https://help.zenodo.org/docs/deposit/about-records/

### P100：补记出版方次日的 Updated Version of Record

MDPI Version Notes 明确列出：

- 2026-08-12 16:54 CEST：PDF `Version of Record`；
- 2026-08-13 11:15 CEST：PDF `Updated version of record`；
- 2026-08-13 11:18 CEST：HTML updated。

现有主表的 `primary_date=2026-08-12` 正确，但 `revision_date` 为空，应补为 `2026-08-13`。

官方证据：https://www.mdpi.com/1424-8220/26/16/5118/notes

### P101：恢复正式题名中的逗号

arXiv v1 的正式题名为 `SPARC: RoboCup Standard Platform for Autonomous Rescue Competition with Initial Datasets, Software, and Simulation Environments`。主表当前漏掉 `Datasets`、`Software` 后的逗号。提交日 `2026-11-11` 与 v1 标识保持不变。

官方入口：https://arxiv.org/abs/2611.15443v1

## 已核验但无需修改

- D112：Mendeley v6 为 2023-02-08、DOI `10.17632/ztmf3m7h5x.6`、CC BY 4.0；现值正确。
- D113：固定 revision `2c6d3752...` 的首次提交 2026-11-25、更新时间 2026-11-27、44,976,734,170 bytes；许可边界仍应分开写输入/标注 CC BY 与生成视频供应方条款。现值正确。
- D114：Zenodo/Dataset Catalog 的 depositor issued date 2026-09-27、固定记录 created 2026-10-13、CC BY 4.0；现有两日期分列可保留。
- D115：Zenodo 页面为 Published/Created/Modified 2025-09-03、Version v1、CC BY 4.0、单ZIP 11.3 MB；现值正确。
- P98：Version of Record 2026-11-18，2026-11-19为更新版PDF/HTML；现有 primary/revision 分列正确。
- P99：Nature Version of Record 2026-11-16；现值正确。
- P102：MDPI Published 2026-03-06；现值正确。

## 风险边界

本轮只纠正元数据，不重写已经完成的AI实验、划分或泄漏审计。D111的工作簿内容没有因11月24日元数据修改而形成新文件版本；把Modified当作version release会制造不存在的v2。
