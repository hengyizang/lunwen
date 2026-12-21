# 一手来源与证据清单

1. arXiv论文（v1首次提交 2026-11-02）：  
   <https://arxiv.org/abs/2611.03168>  
   证据：作者、摘要、数据来源、采集硬件、策略清单、rollout数、标签分布、局限性和split风险。

2. arXiv论文PDF：  
   <https://arxiv.org/pdf/2611.03168>  
   证据：12任务、7策略逐项成功/次优/失败统计，以及数据访问说明。

3. 官方Hugging Face集合：  
   <https://huggingface.co/collections/armnet/armnetbench-v01>  
   证据：单臂、双臂LeRobot v3.0与RoboMeter三种数据导出入口。

4. 官方单臂SO-101数据卡：  
   <https://huggingface.co/datasets/armnet/armnetbench_v01_lerobot_so101>  
   证据：Apache-2.0、v3.0、2,499 episodes、1,127,881 frames、8 tasks、20fps、相机与状态/动作字段、标签定义。

5. 官方双臂SO-101数据卡：  
   <https://huggingface.co/datasets/armnet/armnetbench_v01_lerobot_bimanual_so101>  
   证据：Apache-2.0、v3.0、1,219 episodes、743,964 frames、4 tasks、20fps。

6. 官方RoboMeter导出：  
   <https://huggingface.co/datasets/armnet/armnetbench_v01_robometer>  
   证据：Apache-2.0；三相机行式导出；同一episode可能有三行，不能把row数当episode数。

7. 单臂数据版本历史：  
   <https://huggingface.co/datasets/armnet/armnetbench_v01_lerobot_so101/commits/main>  
   证据：v1.0最终数据卡/检查点链接修正时间。HF main可变，复现需固定tag或commit。

8. 原始基准论文：  
   <https://arxiv.org/abs/2607.24481>  
   证据：ArmnetBench v0.1的原始基准背景；与11月“Rollout then Recycle”数据说明论文分开引用。

9. 许可依据：  
   官方单臂、双臂和RoboMeter HF数据卡 front matter 均声明 Apache-2.0。不得把该许可扩展到模型权重、第三方示教来源或上游软件。
