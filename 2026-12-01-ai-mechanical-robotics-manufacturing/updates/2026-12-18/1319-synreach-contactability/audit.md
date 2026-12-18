# SynREACH — embodiment-conditioned motion-inducing contactability

**状态：** 合格的新增机器人研究/数据集候选；暂不分配正式 P/D 编号，待主索引并发编号冲突消解后登记。  
**论文首次公开：** 2026-12-15，arXiv:2612.24500v1。  
**数据发布：** Hugging Face 官方数据卡当前可访问；页面未明确首次公开日期或不可变数据revision。  
**作者：** Chiel de Dood, Albert Gassol Puigjaner, Kostas Alexis（NTNU Autonomous Robots Lab）。  
**论文 DOI：** 10.48550/arXiv.2612.24500（arXiv-issued DOI）。  
**论文：** https://arxiv.org/abs/2612.24500  
**数据：** https://huggingface.co/datasets/ntnu-arl/synreach  
**代码/生成流程：** https://github.com/ntnu-arl/synreach

## 研究与数据内容

SynREACH是Isaac Sim / Isaac Lab生成的机器人—物体接触数据，研究给定物体几何和机器人形态时，哪些物体表面点可被机器人特定身体部位接触并诱发物体运动。论文统计为385个物体、4种机器人、1,540个object–embodiment样本；Hugging Face数据卡现行描述则写386个对象、22类。两处对象数不一致，可能反映论文截稿后数据更新或统计口径差异；登记时不将两者合并成未经核实的唯一数字。

四种机器人：ANYmal-C、Unitree H1、Ridgeback-Franka、Clearpath Jackal。对象类别包括家具、灯具、雕塑、厨房用品、工具、桌面器具等。HF数据卡提供：
- `contact_data/`：原始接触轨迹、接触力、接触前机器人状态和接触后物体6-DoF位移；
- `dataset_merged/`：跨机器人语义身体部位合并后的点云标注；
- `dataset_unmerged/`：保留各机器人link级传感器身份的点云标注；
- 每个处理点云约2,048–15,000个表面点；以约3,000 points/m² Poisson-disk采样。
- 原始接触生成的物体表面接触区域经1 cm位移阈值、空间密度过滤、2.5 cm点映射、30°法线容差及局部连通域过滤后形成标签。

**许可：** Hugging Face数据卡声明BSD-3-Clause。论文页面的CC BY许可属于论文，不替代数据卡许可。对象USD资产及其来源/上游许可应逐项核对；在核对前不将外部资产包或第三方模型作为可再分发数据镜像。

## 可核验AI实验

任务：输入归一化物体点云、物体公制尺度及机器人形态描述，预测：
1. 每个机器人身体部位对应的motion-inducing接触mask；
2. 每个物体点的主导身体部位类别；
3. 接触引起的平移方向和旋转轴方向。

比较四类基线：
- PointRefer-E（改造自PointRefer/LASO，使用冻结RoBERTa文本编码器）；
- Text（PointNet++ + RoBERTa自然语言机器人描述 + cross-attention）；
- Index（PointNet++ + learned robot-ID embedding + cross-attention）；
- URDF（Transformer编码机器人link/joint运动学结构 + cross-attention/FiLM）。
另有去掉embodiment conditioning的Object-only消融。

训练80 epochs，联合优化focal/IoU mask损失、身体部位交叉熵及平移/旋转方向cosine损失。测试集为15%对象级留出：59个未见对象、236个object–robot样本。最佳结果：
- Index：mask IoU 0.650、FPR 0.028、方向误差25.01°、旋转轴误差42.28°；
- PointRefer-E：身体部位分类准确率0.710（最高），mask IoU 0.625；
- Object-only：IoU 0.539、FPR 0.190、分类准确率0.241，说明忽略机器人形态会损害接触区域和身体部位预测。
论文报告全体测试样本汇总指标；未提供按embodiment/类别分解的数值表（称可能在接受后补充）。

## 划分、泄漏与复现风险

HF数据卡说明train/val/test按object_class分层并按对象留出；同一对象的四种机器人样本必须进入同一分区，避免相同几何跨机器人泄漏。页面提供70/15/15、seed 42的重建命令。实际复现应固定HF数据revision、对象清单、USD资产revision、Isaac Sim/Isaac Lab版本和随机种子，并检查分割symlink是否完整。

主要限制：
- 数据为合成刚体、地面放置情境；交互以push为主，不覆盖抓取、拉动、协同操作或不同支撑表面。
- 论文统计385对象，HF卡写386；必须先核对实际metadata.csv唯一object数。
- HF数据卡显示viewer仅3行预览，不能将其误解为完整样本规模。
- 论文称代码更多实现细节可能在接收后发布；当前论文可复现描述较充分，但训练脚本/固定权重/环境版本仍需复核。
- BSD-3-Clause适用于数据仓库声明的内容；对象资产第三方许可需单独追踪。

## 处理决定

纳入研究候选与数据集候选审计；不下载/镜像大规模数据，不提取子集，不声称已做SHA-256或独立复现实验。正式P/D编号暂缓，避免与当前大量开放并发PR的编号冲突。
