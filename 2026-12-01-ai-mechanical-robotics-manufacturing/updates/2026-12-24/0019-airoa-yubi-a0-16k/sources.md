# P266 / D477 — 一手来源与核验记录

审计日期：2026-12-24（Asia/Shanghai）

1. AIRoA-0 arXiv论文（首发记录）
   - https://arxiv.org/abs/2611.03815
   - v1首次提交：2026-11-02。
   - 用途：论文标题、作者、方法、任务和模型实验来源。

2. AIRoA-0作者项目页与技术报告入口
   - https://a-0.airoa.io/
   - 用途：16,151h、10.65M subtask segments、1.74B timesteps、30Hz、双腕相机；四平台展示；10项Franka实机结果、每项15 trials、各模型任务分数及数据缩放图表。

3. AIRoA数据发布公告（英文）
   - https://airoa.org/updates/20261214/925/
   - 发布日期：2026-12-14。
   - 用途：数据正式公开日期、五分片LeRobot格式、采集装置及资源入口。

4. AIRoA日文官方公告
   - https://airoa.org/ja/updates/20261214/921/
   - 用途：交叉核对数据发布日期及16,151小时声明。

5. Hugging Face官方collection
   - https://huggingface.co/collections/airoa-org/yubi-a0-16k
   - 用途：五个分片、各分片页面、集合版本与更新时间。

6. 官方数据卡（part 1）
   - https://huggingface.co/datasets/airoa-org/yubi-a0-16k-01-6k6
   - 页面可见：3,089,390 episodes、711,515,437 frames、6,588.1h、5,377 tasks、78 features、LeRobot v3.0。
   - 访问条款：逐片登录并同意D-01及菲律宾个别条件；part 1页面显示25.2 TB。

7. 官方数据卡（part 2）
   - https://huggingface.co/datasets/airoa-org/yubi-a0-16k-02-2k1
   - 页面可见：1,672,464 episodes、224,146,300 frames、2,075.4h、921 tasks、78 features。

8. 官方数据卡（part 3）
   - https://huggingface.co/datasets/airoa-org/yubi-a0-16k-03-2k0
   - 页面可见：961,059 episodes、217,424,428 frames、2,013.2h、805 tasks、74 features。

9. AIRoA D-01条款与数据共享附加条件（嵌入part 1数据卡）
   - https://huggingface.co/datasets/airoa-org/yubi-a0-16k-01-6k6
   - D-01 v1生效2026-10-07；Data Sharing Provisions (Philippines) v1生效2026-12-11。
   - 重点条款：第5条允许商业/非商业使用；第6条禁止未经事先书面批准再分发原始及派生数据；第7条允许用户成果商业化；附加条件规定个人数据处理、安全和事件通知。

10. AIRoA-0发布公告（模型与代码）
    - https://airoa.org/updates/20261106/832/
    - 用途：预训练数据、模型/后训练代码/推理代码发布时间与发布范围；当时公告称数据集计划稍后发布。

11. YUBI硬件与采集装置
    - https://yubi.airoa.io/
    - 用途：手持夹爪与机器人末端执行器共享接口的设备设计背景。

## 本轮未执行事项

- 未登录或接受数据条款，不下载任何数据分片。
- 未生成或上传任何原始数据、派生样本、缩略视频、embedding或其他可重建数据内容。
- 未计算数据文件SHA-256；只记录官方可见统计和页面状态。
- 未声称完成独立子智能体并行检索或专用Exa API检索。
