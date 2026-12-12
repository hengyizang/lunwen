# FACET 论文与实验审计（2026-12-12 16:19 Asia/Shanghai）

## 收录决定
新增 P264；不新增 D 编号。FACET 是机器人数据过滤与多模态标注工具链，不是新的原始机器人数据集。其主要可访问实测源数据 ABC-130K 已由既有 D459 登记；论文另评估 AgiBotWorld、RoboTwin、ABC-Sim，保留各自官方来源与许可，不将四套数据合并成一个数据集。

## 论文身份与日期
- Yu Liu 等，*FACET: An Efficient Toolkit for Robotics Dataset Filtering and Multimodal Annotation*。
- arXiv:2612.08839 v1；首次提交 2026-12-05（UTC），论文PDF首页日期 2026-12-08；本次未发现v2，不将PDF日期误写为首发日。
- DOI：10.48550/arXiv.2612.08839（arXiv/DataCite标识，不是期刊DOI）。
- 类型：技术报告，28页、13图、11表；截至本次检索未核实同行评审出版信息。
- 一手入口：https://arxiv.org/abs/2612.08839
- 官方代码入口（论文提供）：https://github.com/Sage-PhysicalAI/FACET
- 项目主页（论文提供）：https://sage-physicalai.github.io/FACET-HOMEPAGE/

## 可核对AI/算法实验
FACET将数据过滤（DFP）与多模态标注（DAP）解耦，提供10种过滤方法、10种标注产品。标注产品包括Depth Anything 3、TransNormal-2、SAUGE/SAM ViT-B/MatchED、FreeFlow、DINOv2 ViT-B/14、CLIP ViT-B/16、Qwen3-VL+SAM 3.1、FLORA TempSeg/Captioner，以及相机位姿和末端轨迹估计。

1. 过滤覆盖实验：ABC-130K 3,586小时/387.33M帧，过滤22.46%，保留2,781小时/300.32M帧；AgiBotWorld 2,622小时/283.15M帧，过滤13.65%，保留2,264小时/244.50M帧；RoboTwin 112小时/6.08M帧，过滤10.69%；ABC-Sim 413小时/44.55M帧，过滤11.04%。
2. 速度实验：6,400条ABC-130K episodes上，两级并行过滤相对单进程16.8×；该计时排除数据准备、排队和上传。AgiBotWorld子集CLIP最快配置相对one-in-flight参考配置3.43×。论文也明确不同节点计时未完全隔离调度模式影响。
3. 标注速度：8类节点在四数据源上做in-flight配置实验；CLIP平均speedup 2.46×、光流1.96×、DINOv2 1.38×，其余节点增益较小。
4. 下游策略实验：Fast-WAM/RoboTwin，四种密集几何/运动辅助目标（depth、normal、edge、optical flow）相对基线在C2C与C2R两种设置均有正向描述性差异。C2C基线SR 70.56%，光流73.08%（+2.52个百分点）；C2R基线4.24%，光流5.32%（+1.08个百分点）。DINOv2、末端轨迹、subtask语义在C2R为负向，CLIP两设置均略低于基线。

## 数据来源、规模、版本与许可
- ABC-130K：与既有 D459 对应，官方数据卡标 Apache-2.0；本论文使用的ABC-130K实验子集为6,400 episodes用于16.8×过滤速度实验，覆盖表的全源规模为3,586h/387.33M frames。不能将FACET过滤后的2,781h误称新数据集。
- 其他实验源：AgiBotWorld、RoboTwin、ABC-Sim，分别保留原发布方数据版本、许可与使用条件；FACET论文未为这些源统一授予再分发许可，本批不镜像、不打包、不重新许可。
- FACET代码/工具：论文提供代码仓库链接，但论文正文未声明该仓库的软件许可证；本批不推定Apache/MIT。
- 数据集版本：论文没有给出四个源数据的统一不可变snapshot hash。ABC-130K关联D459既有版本记录；其余源的论文实验快照未全部固定，复现时必须记录实际commit/manifest与episode清单。

## 划分、泄漏与可复现性风险
- 过滤覆盖和吞吐量是数据管线测量，不等同于模型准确率或独立样本泛化。
- RoboTwin下游策略研究明确为single-seed；所有变体使用相同评估场景，每个variant仅一次训练，因此报告只能视为描述性结果，不能证明跨seed稳健增益。
- 同一源episode的派生视频帧、深度、法线、光流、DINO/CLIP特征、实例掩码、subtask标签都必须继承同一episode split。论文以episode_index/frame_index和source-frame映射保持来源对齐；复现时不能随机拆帧。
- 训练策略实验使用相同场景比较变体，不应把同一场景下的配方对照误称为跨任务、跨物体或跨工厂holdout。
- 标注质量本身没有在全语料上用独立人工真值抽样估计。论文明确指出深度尺度依赖checkpoint、法线/边缘编码近似、光流视频压缩、目标跟踪可能漏检；相机位姿只在held-out frames评估拟合质量。
- 复现代码入口可访问，但本轮未运行环境、未下载原始机器人数据、未提取子集、未计算本地SHA-256。

## 本轮边界
不创建D编号、不复制D459、不声称下载成功。正式新增仅P264；原始数据由官方来源获取并按其各自许可证使用。
