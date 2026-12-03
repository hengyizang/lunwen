# D90/P98候选纠错：AI4I温度预测的泄漏受控复核

## 结论

建议把2026-11-18公开的论文 *Leakage-Controlled Evaluation of CNN-LSTM Models for Process Temperature Forecasting and Soft Sensing in Machining* 作为新论文记录绑定既有D90，而不是新建数据集。旧数据是2020年公开的AI4I 2020；新论文DOI为`10.3390/machines14111375`。论文、完整实验代码、作者结果和数据均由出版方提供，构成对D90非常实质的实验补充。

## 实际AI实验

- 数据：10,000条合成铣削记录；论文不用故障标签，而把原生行序视作温度随机游走的顺序索引。
- 任务E（soft sensing）：10条记录窗口仅使用空气温度、转速、扭矩、刀具磨损和产品Type，预测下一条的工艺温度。
- 任务A（autoregressive forecasting）：在E的输入上加入历史工艺温度。
- 模型：LSTM、GRU、CNN-LSTM、CNN-LSTM-Attention；比较持久性、空气温度+训练偏移、线性回归、300树RF及MLP。深度模型5个seed。
- 主划分：按行序70/15/15，窗口长10、预测跨度1；代码以 `G=T+h-1=10` 在相邻分区间各排除10个候选窗口，得到6993/1488/1489个窗口。本包逐窗口核验三组覆盖的原始记录交集均为0。
- 随机对照：6993/1498/1499个重叠窗口随机拆分。它不是合格留出，而是定量展示泄漏。

## 关键结果

任务E中CNN-LSTM-Attention在随机拆分达到R² `0.899±0.006`，改用时间顺序+purge后降至`0.305±0.089`。时间顺序下10步线性回归MAE为`0.426 K`、R²为`0.530`，优于所有深度模型；移动块bootstrap区间仍有重叠，论文没有把差异夸成确定性胜负。

任务A加入历史目标后，持久性MAE为`0.0537 K`；论文在1–30记录跨度均未发现深度模型胜过持久性。卷积与注意力没有带来稳定收益，却把训练成本提高到普通LSTM的约2.4倍。

## 本地独立审计

`audit_ai4i.py`只读取出版方补充材料的文本/CSV，不加载不安全的pickle。它重建两种划分、逐记录检查交集、提取作者结果，并按官方 `analyze.py` 所述对无需早停的表格基线用训练+验证窗口重拟，独立复现10步线性回归。结果：

- 随机拆分LR：MAE约0.602 K、R²约0.744；
- 顺序purge LR：MAE约0.426 K、R²约0.530；
- 随机拆分的1499个测试窗口中，几乎全部与训练窗口共享原始记录；顺序purge为0。

机器可读输出位于`derived/audit_summary.json`、`derived/split_audit.csv`与`derived/paper_results.csv`。

## 可复现性、许可与边界

出版方File S1给出NumPy网络、精确反向传播、超参筛选、五种子主实验、四折rolling-origin、purge-gap sweep、2×2×2消融、HAC Diebold–Mariano检验、2000次移动块bootstrap、结果文本和完整数据。所需依赖仅NumPy、Pandas、SciPy、scikit-learn和Matplotlib；完整实验约数小时CPU。

AI4I数据和出版方文章/补充材料均按CC BY 4.0开放。这里保留出版方补充包中全部代码、结果文本和513,889-byte CSV；大型pickle和图像未重复保留，完整8,092,579-byte补充ZIP仍从出版方入口获取。

限制：AI4I是合成数据，不是实体机时序；没有真实时间戳，预测跨度只能写“记录”而不能写秒；温度生成器不含真实负载相关热惯性。因此本结果证明评估协议会改变结论，不证明模型可部署到真实机床。

还存在一个可复核的文稿/代码表述差异：正文敏感性段把默认 purge gap 写成 `G=9 (T+h-1)`，但 `T=10,h=1` 时该式为10，且主实验 `experiments.py` 实际以 `G=10` 分割。本包以可执行代码和作者结果中的6993/1488/1489窗口为准，并在候选核心记录中明示这个 off-by-one 表述风险。

## 证据入口

- 出版方全文：<https://www.mdpi.com/2075-1702/14/11/1375>
- 出版方补充材料：<https://www.mdpi.com/article/10.3390/machines14111375/s1>
- 固定补充ZIP：<https://mdpi-res.com/d_attachment/machines/machines-14-01375/article_deploy/machines-14-01375-s001.zip>
- UCI原始数据：<https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset>

GitHub和既有本地资料只在以上公开证据完成后用于确认D90已存在；它们未用于发现或事实取证。
