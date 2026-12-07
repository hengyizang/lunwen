# CADWorld：200项机械CAD长流程基准审计

- 审计日期：2026-12-07（上海时间）
- 新增编号：D223 / P209
- 论文：Dong et al., *CADWorld: Computer-Use Benchmark for Long-Horizon Computer-Aided Design*, arXiv:2609.16251 v1，首次提交 2026-09-14。
- 官方论文：https://arxiv.org/abs/2609.16251
- 作者项目页：https://cad-world.github.io/
- 原始任务数据：https://huggingface.co/datasets/Zihan1004/CADWORLD
- 固定核验快照：HF main commit fa02aa0；data/tasks.jsonl commit 474b1a4；examples commit 727dd8f（2026-12-07核验）。

## 数据与许可
HF 数据卡标记 Apache-2.0；仓库文件页显示总计约162 MB。核心任务表 data/tasks.jsonl 为1.6 MB，200行；examples目录23.6 MB；另有fixtures、逐任务JSON、指令图和FreeCAD参考资产。论文统计200项任务、11类工作流、183个知识点；122张指令图，100项含前置状态。类别包括 Sketch 63、Part 77、Assembly 25、CAM 15、FEM 3、Appearance 3、Cloud point 3、Macro 3、Measure 3、Mesh 3、TechDraw 2。

本轮没有把源任务表或FreeCAD资产复制进用户仓库：虽然官方数据包标记Apache-2.0，但该包约162 MB且包含大量二进制参考资产；本次运行未能成功取得完整原始文件字节用于合法子集的逐字节抽取与校验。因此只保留官方固定入口和文件版本，不伪称已制作本地子集或SHA-256。后续若可成功下载原始任务表，可抽取每类代表任务并记录源文件与子集校验和。

## AI实验核验
论文主实验在完整200任务上比较7个computer-use agent：GPT-5.4 CUA 17.5%，Opus4.8 CUA 16.0%，Kimi K2.6 7.5%，OpenCUA 1.5%，Holo 3.1 0.5%，Qwen3.6 0%，MiniMax M3 0%。单次专家参考通过率87.0%，仅作为一位专家的一次参考轨迹，不是工程师群体统计。另有跨11类分层抽取的60任务受控子集，最高成功率25.0%。每项任务最多100次GUI动作；用保存的原生FCStd及任务专属可执行检查器判定，要求所有检查通过。

作者项目页当前另列14个agent及最高41.5%的扩展运行；这不是论文中7-agent主表的同一结果快照，不能合并排名。项目页说明扩展模型有赞助评估，报告时须标注模型、harness、预算和基准版本。

## 划分与泄漏风险
HF 数据卡只有一个 test split，200行；未见公开训练或验证split。任务、指令、参考图和资产已公开，因而对后续模型存在预训练/开发阶段污染风险。应将本批次任务快照视为公开基准，而非未来模型不可见的盲测集。论文使用FreeCAD GUI、Ubuntu VM与Docker/QEMU；执行接口限制为截图观察和GUI动作，排除直接FreeCAD脚本及文件系统访问；终端模式是另行抽取的50任务消融，不混入主结果。

## 交叉核验
- arXiv全文确认首次提交日期、任务数、实验协议和论文主表。
- 作者项目页确认当前扩展评测、任务类别与运行注意事项。
- Hugging Face数据卡确认Apache-2.0、200行test split。
- Hugging Face文件页确认162 MB总包、1.6 MB任务JSONL、23.6 MB examples目录及提交快照。
- 本轮未使用既有GitHub清单作为选题或事实来源；GitHub只用于既往编号核重与本次交付。

## 交付限制
本轮未附代表性子集文件及SHA-256，因为运行环境无法下载完整原始文件字节。D223登记的是可访问官方原始任务包，而非声称已镜像数据。
