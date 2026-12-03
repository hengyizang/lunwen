# LangFabric（智能制造）增量核验与原始数据审计

## 结论

LangFabric 是可进入主清单的高质量增量：其 2026-11-22 发布的 Scientific Data 数据论文提供了真实纺织生产线上的图像—文本—像素掩膜配对数据，并报告了可核对的单模态、多模态及跨数据集 AI 实验。原始数据已实际下载并校验；同时发现一项应在核心索引中显式记录的实质性数据字典问题：论文宣称的 `D1`–`D12` 文件名编码与下载包内文本语义并不一致，590 个缺陷样本中 545 个按论文映射会被错误解码，且 `D2` 对应两个语义、`D12` 与 `D2` 部分重复。因此复现实验应以 `.txt` 语义字段为准，不能直接按文件名 `D*` 解码类别。

## 公共证据与时间版本

- 数据论文：Yan-Qin Ni et al., “LangFabric: A Language-Annotated Multimodal Fabric Dataset for Fabric Defect Detection”, Scientific Data，DOI `10.1038/s41597-026-08651-9`；收到 2026-04-10、接受 2026-10-23、首次公开 2026-11-22。论文入口：<https://www.nature.com/articles/s41597-026-08651-9>；可检索全文 PDF：<https://www.nature.com/articles/s41597-026-08651-9_reference.pdf>。
- 原始数据：Figshare DOI `10.6084/m9.figshare.31878400`，当前 Version 2，发布时间 2026-04-09 09:21 UTC；Version 1 为 2026-03-28。入口：<https://figshare.com/articles/dataset/LangFabric_A_Language-Annotated_Multimodal_Fabric_Dataset_for_Fabric_Defect_Detection/31878400>。
- 原始包：`LangFabric.zip`，1,100,367,352 bytes；Figshare supplied/computed MD5 均为 `761e2a5d3b1430d22d58f8a37cd8b0aa`。本次实际下载后 `md5sum` 相同。
- 许可：Figshare 页面与论文均标注 CC BY 4.0；允许使用、分发与修改并要求署名。论文正文自身也是 CC BY 4.0。
- 论文状态：2026-11-22 是可引用的 Article in Press 首次公开日，不能把未来卷期或最终排版日误当首次公开日。

## 规模与实验单位

- 6,384 个配对样本，16 种纹理；每个图像为 1024×1024 JPEG，并有对应结构化文本。
- 590 个缺陷图像另含 590 个 1024×1024 PNG 像素掩膜；5,794 个正常图像无掩膜。下载包实测计数与论文一致。
- 12 个缺陷语义类别，类别极不平衡：仅 3 个 oil-stain、10 个 warp-direction，正常样本占 90.76%。每张图约覆盖 2.5 cm×2.5 cm、约 32 μm/pixel；采自工业空气喷气织机连续生产过程。
- 基本实验单位应是单张图像；但采集来自连续织物生产，论文未提供卷号、批次、相邻帧或拍摄时间标识，无法构造严格的 roll/session-grouped 留出。

## 可核对的实际 AI 实验

1. 跨纹理留出：训练纹理 T1–T8、测试 T9–T16；反向再做一组。UniNet（RGB）与 ProLearn（RGB+Text）沿官方训练协议运行。论文 Table 4 报告：
   - UniNet：两方向 Accuracy 0.9268/0.8816，F1 0.5622/0.5203。
   - ProLearn：两方向 Accuracy 0.8600/0.9160，F1 0.8853/0.9122。
2. 跨数据集：AA-CLIP 在 LangFabric 训练后直接在外部 AITEX 与 VisA 测试；AITEX AUROC/AP 94.50/95.98，VisA AUROC/AP 87.51/83.43。
3. 文本质量：GPT-4.1、GPT-5.2、Gemini 3.1 Flash、Gemini 3.5 Flash 对图像—结构化语义一致性评分；这是质量验证，不应与下游缺陷检测成绩混为一谈。
4. 复现信息：论文称全部结果代码可用，Python/PyTorch；实现入口为作者公开代码页。核心清单可以保留该入口作为复现入口，但事实与选题证据应继续引用论文和 Figshare，而不是代码托管页。

## 划分与泄漏/混杂风险

- 优点：主实验按纹理组留出，而非对同纹理图像随机切分，能够测试未见纹理迁移；跨数据集测试也能降低同源重复泄漏。
- 风险 1：连续生产图像没有 roll/session/group ID，无法排除相邻或重叠视野跨训练与测试；论文没有声明按织物卷、拍摄批次或时间隔离。
- 风险 2：缺陷类别与纹理高度纠缠。许多缺陷语义只出现在单一纹理，模型可能利用纹理背景推断标签；反向跨纹理实验的标签支持也不完全对称。
- 风险 3：类别极端不平衡使 Accuracy 高估实用性；应优先看 F1、AUROC/AP、每类召回和按纹理/批次报告的结果。
- 风险 4：文件名数据字典错误。论文第 Data Records 节宣称 `D1=oil stain … D12=cut`，但包内文本语义的实测映射见 `code_to_semantics_audit.csv`。如果按文件名编码训练多类模型，会制造系统性标签噪声。

## 本次实际提取与清洗

- 下载并校验完整 Version 2 原始包；未改动原始内容。
- 生成 4.3 MB 的 `LangFabric_representative_subset.zip`：每个 12 缺陷语义各取 1 个原始 JPEG+PNG+TXT 三元组，并为 16 种纹理各取 1 个正常 JPEG+TXT，共 68 个原始文件；保留原目录结构。
- 子集选择以 `.txt` 实际语义为准，避免论文所述 `D*` 映射错误；其中原始文本的 `line` 对应论文语义 `cut`。
- 子集内逐文件 SHA-256 收录于 `MANIFEST.sha256`；包内另含 `PROVENANCE.md`；子集 ZIP SHA-256：`f259a78fe8ed78681ad6e4bb47d940fced5fe0505ab178212be022d15c5af4c3`。
- `code_to_semantics_audit.csv` 记录论文映射与实测文本映射；590 个缺陷文本全部审计，若严格采用论文映射，545/590 不一致。

## 建议索引措辞

“旧数据新论文”需分开标示：Figshare v2 数据发布于 2026-04-09；同行评议 Scientific Data 数据论文首次公开于 2026-11-22。主条目应使用 2026-11-22 作为论文公开时间、2026-04-09 作为数据版本时间，并附加醒目的 `filename-code warning`。复现实验应从 `.txt` 中解析语义标签；在作者发布修订前不要把 `D1`–`D12` 解释为论文列出的固定类别映射。
