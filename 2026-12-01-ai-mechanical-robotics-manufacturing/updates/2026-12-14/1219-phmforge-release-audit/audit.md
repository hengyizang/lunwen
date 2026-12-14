# PHMForge：NeurIPS 2026正式发布与数据质量审计补充

**审计日期：** 2026-12-14 12:19 Asia/Shanghai  
**既有编号：** P264 / D476（沿用，不重复创建）  
**方向：** AI × 机电一体化 / 智能制造 / 预测与健康管理

## 1. 论文身份与时间

- 题名：*PHMForge: Evaluating LLM Agents on Industrial Prognostics through MCP-Native, Algorithm-Grounded Tools*
- 作者：Yusheng Li, Tianjun Feng, Yunfeng Chen, Chun-Yi Tsai, Yihan Sun, Dhaval Patel, Kaoutar El Maghraoui, Shuxin Lin, Ayan Das。
- arXiv：2604.01532；v1首次提交2026-04-02；之后版本更新，NeurIPS 2026 Evaluations & Datasets Track论文页/IBM Research出版页日期为2026-12-06。不得把会议/出版页日期误写为论文首发日。
- DOI：10.48550/arXiv.2604.01532（arXiv DOI）。
- IBM Research出版页：https://research.ibm.com/publications/phmforge-evaluating-llm-agents-on-industrial-prognostics-through-mcp-native-algorithm-grounded-tools

## 2. 可核对的AI实验

- 99个SME撰写场景，覆盖8类工业资产；39个MCP-native工具封装已发表PHM算法，包括C-MAPSS、ISO 10816、Arrhenius电池容量衰减模型及时间序列预测模型。
- 评估3种agent框架与6种LLM骨干；最强配置在完整99场景上pass@1为80.8%。
- 以文本RAG替代可执行MCP工具的架构消融，在锂电池RUL任务上pass-all-3由5/5降为1/5（100%降至20%）。该对比支持“数值预测需要执行算法工具”的结论，不表示所有RAG都不适用。
- 30个旋转设备/航空发动机场景的分层SME标注样本，Krippendorff’s alpha pooled 0.75，分维度约0.58–0.86。24个锂电池场景由另一组标注者评分，单独报告，不与前述样本合并解释。
- 论文称全套评估API成本约USD 20–50，依模型骨干而异。

## 3. 数据版本与范围

### Hugging Face场景数据

- 官方入口：https://huggingface.co/datasets/ibm-research/PHMForge
- 数据卡许可：CC BY 4.0，仅适用于场景文件。
- 一个test split；99个scenario records。
- configs：all=99；rotating_aero=75；lithium_ion=24。
- 5类任务：Health Analysis 39、RUL Prediction 20、Fault Classification 20、Safety/Policy 13、Cost-Benefit 7。
- 数据包不包含原始传感器数据，也不包含完整MCP服务器实现及评测harness；源数据各自保留原许可。
- 数据卡引用底层来源包括NASA C-MAPSS、NASA PCoE Li-ion、CWRU、FEMTO/PRONOSTIA、IMS、XJTU-SY、HUST、MFPT、Paderborn等。使用时需分别引用原始来源，不能把PHMForge场景包的CC BY 4.0扩张到这些数据。

### Harbor可执行任务封装

- 官方入口：https://hub.harborframework.com/orgs/phmforge/datasets/phmforge/3
- Version 1.0.2 / Revision 3，发布2026-11-07。
- 123 Harbor tasks，内容hash前缀86a2a13…a210。
- 123 = 75个原场景 + 24个电池场景各自两种措辞；不是123个独立场景。
- 旧版1.0.0 / revision 1于2026-11-05发布，内容hash前缀53ec9d0…0c3f。

## 4. 关键质量限制与复现建议

HF数据卡披露61/99个场景带非空known_issue：
- 33个场景的ground truth为泛化范围/占位信息（分类、成本收益、安全策略及FEMTO RUL等）。
- 10个RUL场景的问题文本与实际source_dataset不一致。
- 9个航空发动机健康场景存在ground-truth矛盾。
- 另有9个电池场景存在重算发现的ground-truth/specification问题。

论文报告的主要结果按发布时完整场景集评分。后续复现应至少同时报告：
1. 全部99场景的原始可比结果；
2. 按known_issue字段排除或分层后的敏感性分析；
3. 各任务类别、资产来源、模型骨干和agent框架的分层结果。

不要把99个专家场景称为99条独立传感器记录；场景会复用底层公开数据集与设备来源。也不要把HF Parquet viewer行数当作独立场景数。完整论文工具执行不能仅靠HF场景文件复现，需取得对应MCP服务、算法依赖、版本配置和评估器。

## 5. 下载与再分发状态

本轮未下载约1.95GB完整HF/Harbor数据包，未提取或清洗子集，未计算本地SHA-256。仅确认作者发布页和版本化Harbor记录。由于场景包许可与上游传感器数据许可不同，本轮不复制任何原始传感器文件。

## 6. 准入结论

保留既有P264/D476，不新建重复编号。此次属于正式发布版本与数据质量字段的实质补充，不构成新数据集。研究价值高，但known_issue覆盖率较大，复现时必须进行质量分层；数据包不含完整执行环境是主要可复现性缺口。
