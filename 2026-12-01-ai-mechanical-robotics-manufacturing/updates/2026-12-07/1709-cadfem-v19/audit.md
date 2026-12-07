# CADFEM-Bench v1.9 — 审计记录

- 审计日期：2026-12-07（Asia/Shanghai）
- 新编号：D227
- 官方数据页：https://huggingface.co/datasets/Conditiondark/cadfem-bench
- 当前版本：cadfem-bench-v1.9；本轮核验快照日为2026-12-07。官方页面未给出可确认的首次发布日或独立数据 DOI，因此不推断版本发布日期。
- 页面仓库体积：2.88 GB；Hugging Face Dataset Viewer 可见 primary 子集 64 rows，但 v1.9 发布说明列出 217 active tasks，另有 calibration 7、reserved-public 63、related-public 1、buckle traps admitted 82（另18 held）。两者是不同子集/视图口径，不应把 Viewer 的64行写成全量。
- 任务覆盖：CAD/工程图输入到完整 FEM 工作流，包括几何构建或读取、网格、求解、物理量输出、网格/场文件及收敛记录。物理类型包括静力、屈曲、模态、断裂、塑性、稳态/瞬态热传导和接触。
- 实际 AI 实验：发布页报告 GPT-6 Astra 单次代码生成调用、无工具，在已评分的79个 CAD+FEM任务中失败51个；其中屈曲43项（30项报告 CalculiX 2.23 返回的较高模态、未核验首阶模态；13项脚本无答案），其余8项为断裂/静力/热/塑性无答案。该结果是一个模型、每任务一个样本的诊断性运行，不是 leaderboard 或稳健模型排名。
- 评估方式：离线沙箱重放 Python 脚本；参考值、几何检查和工作流产物分别评分。可复现入口见数据卡的 RELEASE_README、DATASET_CARD、evaluator/sandbox_runner.py、evaluator/score.py 与 SHA256SUMS.txt。
- 许可：mixed-per-source。仅基准自制的 buckle-trap 任务/参考、prompts、records、scripts 声明 CC BY 4.0；上游 CAD/FEM 资产逐任务沿用原许可，包含 GPL-3.0、CC BY 4.0、非商业、无许可/All rights reserved 等。不得整体镜像或再分发整个包。本轮未提取、清洗或上传原始数据。
- 数据泄漏/污染：candidate、evaluator、references 与报告均公开，作者明确指出2026年10月后训练的模型可能见过答案；因此公共副本不是干净隐藏测试集。对外部复现应仅向模型提供 candidate，隔离 evaluator/reference，另建从未公开的私有任务集。
- 质量限制：64个 primary references 中仅17个独立复现；多数容差仍属 provisional；截至页面说明，已运行36个 primary tasks中6个发现基准自身缺陷，需按 excluded.jsonl 与 dataset-defects-found.json排除/追踪。Buckle-trap参考值由 evaluator 计算，并非已发表参考结果。
- DOI：未发现独立 DOI；不可把 Hugging Face URL 当 DOI。
- 收录判断：纳入 D227，因公开数据、明确版本、可复现评估器和真实模型失败实验均可核查；但标注为早期/单模型诊断基准，不能视为成熟 leaderboard。
