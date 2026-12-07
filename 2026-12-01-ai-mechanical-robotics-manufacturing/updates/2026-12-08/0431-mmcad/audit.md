# MM-CAD 增量审计（2026-12-08 04:31 Asia/Shanghai）

## 收录决定
新增 D233 / P220。数据与模型实验可访问，作者项目页与Hugging Face均明确发布完整数据目录及验证协议；但本轮**不下载、不镜像、不制作子集**，因为项目衍生资产为 CC BY-NC 4.0，且底层几何资产许可按来源异构，需逐项检查。

## 论文身份与日期
- 标题：MM-CAD: A Multi-Modal CAD Dataset and Benchmark for Cross-Modal Geometric Learning
- 作者：Anush Bharathi, Ananthakrishnan A, Ramanathan Muthuganapathy（IIT Madras）
- DOI：10.1111/cgf.70523
- 出版方 First published：2026-08-13；Computer Graphics Forum Early View / SGP 2026。
- 数据页没有单独给出独立的首次上传日或语义版本号；不能把2026-08-13直接当作HF上传时间。本批仅记录2026-12-08核验快照。

## 数据覆盖
- MM-CAD:A：33,816模型，来自11个既有CAD基准。33,816 renders；32,001 point clouds；31,616 meshes；25,026 contour sketches；1,814 Canny sketches；2,996真实look-and-draw手绘；1,073 traced sketches；22,684 human text annotations。split 27,048/3,376/3,392。
- MM-CAD:B：由ABC约百万模型语料经MAAS选择，报告192,626条；实际可用源资产192,625条。192,625 STEP B-Rep、10K point clouds、三层文本；129,679 photorealistic synthetic images。split 173,363 train / 19,263 validation。
- HF统计：226,442 rows、约203GB。大型tar shards提供逐shard SHA-256 checksums；本轮没有下载文件，故不另报本地hash。
- ShapeNetV2 meshes因上游许可不允许再分发而排除；其允许的派生模态仍在A中。

## AI实验
五个编码器共享d=768 Matryoshka空间（128/256/512/768）：
- Text：EmbeddingGemma-300M
- Sketch：ViT-Base
- Photoreal image：SigLIP-Base
- B-Rep：BRepFormer
- Point cloud：DGCNN

trimodal text+sketch+image在MM-CAD:B验证集（B-Rep gallery，N=19,263）取得R@1/R@5/R@10/R@25 = 45.91/70.29/77.86/85.91；d=128时R@1=45.50。单模态R@1：text 15.42、sketch 32.69、image 33.20。作者还报告Gemini 3 Pro结合FeatureScript构建序列的grounded caption消融优于仅render输入；blind human rating中Very/Extremely Accurate占85.7%。

## 划分与泄漏风险
- A：按模型记录划分27,048/3,376/3,392；同一UID的render、mesh、point cloud、sketch、caption必须整体分组。
- B：173,363 train / 19,263 validation；检索评估在B验证集上进行。
- A上训练的ReCon++与sketch模型参与B的MAAS筛选/注释流程；这是数据构建依赖，不等同于B检索模型在验证集训练，但需要在独立复现实验中审查。
- 应检查A/B间跨基准几何重复、同源模型衍生版本及近重复UID；不能按模态文件随机切分。
- 项目页未在本轮确认完整训练随机种子、固定环境镜像和所有上游benchmark的逐条许可清单内容。

## 许可与再分发
项目创建的annotations和derived assets为CC BY-NC 4.0；代码MIT。底层几何资产按各来源条款，ABC/Onshape亦有独立限制。不可将整个203GB仓库统一标为CC BY-NC 4.0后再分发。此次不提取、不上传任何数据文件，仅登记官方入口与范围限制。

## 官方入口
- 项目页：https://exanos.github.io/MMCAD/
- HF数据：https://huggingface.co/datasets/exanos/MMCAD
- 出版方：https://doi.org/10.1111/cgf.70523
