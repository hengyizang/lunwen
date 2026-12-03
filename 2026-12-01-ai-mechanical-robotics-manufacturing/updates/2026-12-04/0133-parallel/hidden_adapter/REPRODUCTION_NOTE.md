# Hidden Adapter 复现说明

- 原始研究使用2016 Paderborn Bearing DataCenter（CC BY-NC 4.0）；本目录没有复制受限原始信号。
- `domain-adaption-v1.0.0.zip` 来自 Zenodo `10.5281/zenodo.24744534`，版本1.0.0，CC BY 4.0，2,958,939 bytes。
- 本轮解压后执行作者 `reproduce_tables.py` 与 `check_against_expected.py`，26/26张预期表匹配。
- ZIP SHA-256：`b9c1bc2e943740c6c6c664f137ee05616b18675b180c86bbe73a53c78a061b2d`。
- 该工件包含结果CSV、日志、数据清单和分析脚本，不包含AdaTime/Paderborn数据本体；因此可以复核论文表格，不能据此重跑约19,700个训练模型。

