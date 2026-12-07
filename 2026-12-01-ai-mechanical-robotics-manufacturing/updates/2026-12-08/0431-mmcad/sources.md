# MM-CAD 来源与证据

1. Wiley出版方页面（论文身份、作者、DOI、First published日期、Early View）：https://onlinelibrary.wiley.com/doi/abs/10.1111/cgf.70523
2. IIT Madras作者项目页（数据规模、模态、split、模型、实验表、限制与许可）：https://exanos.github.io/MMCAD/
3. 官方Hugging Face数据卡（可访问性、记录数、文件结构、分片manifest、SHA-256、许可说明）：https://huggingface.co/datasets/exanos/MMCAD
4. Wiley DOI：https://doi.org/10.1111/cgf.70523

核验重点：
- 项目页明确MM-CAD:A=33,816；MM-CAD:B报告192,626，实际资产192,625。
- HF当前总行数226,442、总文件约203GB。
- 项目创建的衍生资产CC BY-NC 4.0；底层几何的上游许可异构。
- B检索验证集N=19,263，trimodal R@1=45.91；d=128 R@1=45.50。
- 数据单独首次上传日期/语义版本号未标注；只记录论文First published 2026-08-13和本次2026-12-08核验快照，不推断HF发布日期。
