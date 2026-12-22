# Audit — Enhanced-piFNO / SIFBench follow-up

审计日期：2026-12-23（Asia/Shanghai）
分类：AI × 机械 / 断裂力学 / 裂纹前沿SIF代理模型
决定：候选补充；不纳入正式主清单；不新增P/D编号。

## 论文元数据
- Yu Liao, Kun Cui, Jingcong Li, Li Guo, Runze Li.
- *Multi-source data-driven prediction of crack-front stress intensity factors using Enhanced-piFNO*.
- Scientific Reports, DOI 10.1038/s41598-026-75809-1.
- 首次在线：2026-10-28；Received 2026-03-30；Accepted 2026-10-09。
- 出版方标注 Article in Press / early version；不要将未来卷期或后续Version of Record替代首次在线日期。

## 模型与实验
Enhanced-piFNO包含angular positional encoding、low-order 1D spectral mixing、residual identity updates及mechanics-based regularization。比较对象包括DeepONet和标准FNO，但依数据源不同而变化：
- 自建压气机叶片有限元模拟：Enhanced-piFNO vs DeepONet。
- DIC反演SIF：Enhanced-piFNO vs standard FNO。
- SIFBench所选场景：Enhanced-piFNO vs DeepONet。

论文报告：
- DIC分组验证：Mode I R²=0.9977，Mode II R²=0.9986。
- SIFBench：所选b/t=0.5 TT-CC三种载荷的NMAE最低；对应b/t=0.05 bearing案例normalized L2 error最低。
- 叶片模拟：在部分Mode-I/II案例中降低显示误差峰值。

这些数值不能外推成所有载荷、材料或裂纹几何上的泛化证明。

## 三种数据源分开审计
### A. 作者自建压气机叶片FE
- Q235钢；叶片长110 mm；初始半圆表面裂纹半径1 mm，距叶根20 mm。
- ANSYS Workbench–FRANC3D耦合；约150,000 elements；global size 2 mm、local crack size 0.5 mm。
- 固定叶根；离心载荷、750 Hz正弦气动载荷及耦合载荷路径。
- 每条载荷路径20个裂纹扩展步、名义增量0.1 mm、每步177个裂纹前沿点。
- 数据未公开，论文称可向通讯作者合理申请；许可未明确。
- 按同一裂纹路径的时间顺序评估，前19步预测第20步；不能将同一路径的点或步随机分散。

### B. DIC-derived SIF labels
- 上海交通大学提供位移点云；steps 1502–1601；约1,750 nonuniform 3D points/step。
- 清洗删除无效/不完整行、移除刚体平移；没有插值或通用sigma clipping。
- 通过Williams-field拟合反演SIF；按裂纹条件和载荷类型分组分配到互不重叠的train/validation/test。
- 原始点云和派生标签未公开；许可未明确。
- 论文称ROI敏感性测试覆盖45°/60°/75°及多个候选半径；有效点至少10，报告CV低于5%。这只是反演参数敏感性，不覆盖相机标定/采集重复性等完整实验不确定性。

### C. SIFBench selected public cases
- SIFBench原始论文arXiv:2506.01173，首次公开2025-06-01；其数据是既有公开FE benchmark，不是本研究新发布数据。
- 约5 million configurations、37 scenarios；single-crack约1.6M、twin-crack约3.3M。
- 本论文只选部分场景；固定8:1:1 train/validation/test。
- 论文未在本次可核实材料中列出所选subset的完整样本ID manifest，因此复现需按论文表格和SIFBench原始case定义进一步核对。
- SIFBench原始许可须以其官方发布记录为准；不能从本文CC BY-NC-ND 4.0推断数据许可。

## 复现性结论
- 论文Data Availability：本研究生成/分析的数据因持续研究使用不公开，可向通讯作者合理申请；SIFBench公开benchmark可从原始来源获得。
- 本轮未发现作者公开训练代码。
- 因此只能独立复现SIFBench所选公开部分，不能完整复现三来源实验。
- 论文为CC BY-NC-ND 4.0；不对未公开原始数据赋予再分发许可。
- 本轮未下载、提取、清洗或镜像原始数据；未计算SHA-256。

## 收录决定
候选补充，不进正式主清单。原因：虽然模型实验可核对，且SIFBench公开，但两项关键数据源不公开、训练代码未公开，无法完整复现论文的多源主张。该条适合作为既有SIFBench和机械断裂研究的后续方法记录，不应被标为全量公开数据集条目。
