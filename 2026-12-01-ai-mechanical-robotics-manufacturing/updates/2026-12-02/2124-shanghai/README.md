# 2026-12-02 21:24（上海）AI × 机械增量

本批新增 **HiTopAI Dataset（D57）** 与其正式期刊论文 **P55**。事实来源为 Communications Engineering / Nature Portfolio 正式论文、arXiv 首发记录、DataCite DOI 注册元数据与 Figshare 官方 DOI；GitHub 仅用于核重和交付。

## 为什么进入主清单

- 数据实际公开：DataCite 将 DOI `10.6084/m9.figshare.33472327` 标为 findable Dataset，Created/Issued/Updated 均为 2026-09-09，总大小 234,587,534 Bytes，rights 字段为 CC BY 4.0。
- AI 实验明确：U-Net 对结构拓扑图进行像素级区域分割，最长构件与最复杂节点在 21,944 对测试样本上的平均 IoU 分别为 0.58 和 0.45。
- 协议可核：109,722 对，论文报告 70%/10%/20% 训练/验证/测试；BCEWithLogitsLoss、Adam 5e-4、dropout 0.15、最多 1,000 epochs。
- 时间分离：arXiv v1 为 2026-01-15；数据 DOI 为 2026-09-09；正式期刊上线为 2026-11-10，未把未来卷期或数据日冒充论文首发日。

## 关键审计结论

论文先对每个基础拓扑进行 90°/180°/270° 旋转及水平/垂直镜像，形成六个变体，再叙述对 109,722 对做随机 70/10/20 划分。论文没有说明按原始 TopoDiff 拓扑 ID 分组；因此同一基础结构的几何等价变体可能跨训练、验证和测试，泄漏风险标为 **critical**。109,722/6 可推得约 18,287 个基础拓扑，但这是由论文总数和“六变体”推算，不冒充作者直接发布的独立样本数。

另有两个复现边界：

1. 方法段一处写 early stopping 基于“test loss”，紧接着又说用 validation set 监控；本批将其记录为术语矛盾，不能据此断言实际使用测试集调参。
2. DataCite rights 字段是 CC BY 4.0，但摘要叙述又写“strictly for academic, educational, and research purposes”。这一额外用途限制与标准 CC BY 口径存在张力，商业再利用前应向作者或 Figshare 澄清。

本轮 Figshare HTML 和文件下载入口在云浏览器返回 403，因此没有伪造文件清单、原始文件校验和或代表性原始样本；保存的是 DataCite 可核元数据、论文实验表和更严格的分组划分建议。

