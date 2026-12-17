# 一手来源与核验记录 — HandsOn P211 / D225（2026-12-17）

1. 作者论文，arXiv:2610.26765 v1：  
   https://arxiv.org/abs/2610.26765  
   支持：作者、首次提交日期2026-10-19、5种机械臂/6种手/约200资产、66任务、18,000示范、Core-50/Transfer-16定义、模型比较和实验结果。

2. 作者数据集发布卡：  
   https://huggingface.co/datasets/Cyan666/HandsOn-Datasets  
   支持：PhysX/Wuji1 18,000 episodes、6,053,555 frames@30Hz、train/validation及session数量、MIT声明、数据schema、split说明、privileged state supplement和两项Newton增量的规模与筛选口径。

3. 数据卡固定文件视图（README）：  
   https://huggingface.co/datasets/Cyan666/HandsOn-Datasets/blob/main/README.md  
   用于复核当前卡片字段、许可和数据目录说明。main是可变分支，本轮没有锁定commit SHA，故不宣称固定revision。

4. 作者项目主页：  
   https://llltttwww.github.io/HandsOn-website/  
   用于核对任务定义、论文及项目说明。

5. arXiv版本身份与日期：  
   https://arxiv.org/abs/2610.26765  
   v1首次公开日期2026-10-19；2026-12-12是数据卡记录的后续数据发布/更新，不是论文首次公开日期。

## 证据边界
本轮选题与事实依据来自作者论文及作者数据发布页。GitHub仅用于核重既有P211/D225、更新核心索引及交付。没有把GitHub仓库内容作为论文实验或数据许可事实来源。未实际下载数据，因此无本地文件SHA-256；未调用专用Exa接口，也未实际启动多个独立子智能体。
