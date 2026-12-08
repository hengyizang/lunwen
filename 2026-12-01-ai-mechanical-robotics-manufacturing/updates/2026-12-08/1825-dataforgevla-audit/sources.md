# DataForgeVLA 审计来源

1. arXiv v1全文（首发2026-11-25）：https://arxiv.org/abs/2611.34287v1
2. HTML全文，数据构造、筛选、数据格式、split和实机实验：
   - https://arxiv.org/html/2611.34287
3. 官方数据集： https://huggingface.co/datasets/mws-physical-ai/dataforgevla-340
4. 核心证据位置（arXiv HTML）：
   - §3.1–3.4：105个真实种子、视频生成、动作恢复、VLM质量门
   - §4：340 episodes、32,340 frames、46D/13D差异、MIT、仅train split
   - §5：GR00T N1.6、20,000步、合成16/20 vs 真实18/20
   - §6：小样本、单物体、无消融及生成/动作提取代码复现限制
5. 数据平台首次日期与论文首发日期分开保留：核心D08数据记录日期2026-11-18；论文P07 arXiv首发2026-11-25。
