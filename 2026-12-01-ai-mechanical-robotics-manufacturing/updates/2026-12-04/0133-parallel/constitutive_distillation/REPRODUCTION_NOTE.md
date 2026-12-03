# 合成本构模型生成复现说明

- `UQInModelDiscovery_GSM-v1.0.0.zip` 来自 Zenodo `10.5281/zenodo.24712444`，版本1.0.0，GPL-3.0，405,077 bytes，SHA-256 `93dd5119b08cc7d11884d8a21884c7c93389559452cfe4f7c5a70e43732438e3`。
- `generated_seed42015/` 是本轮用公开生成器和论文代表 observation seed 42015派生的最小原始合成数据；含9条试验曲线、2,477个积分点、1,394个测量点、976个GP训练点和418个留出点。
- `generated_seed42015/manifest.json` SHA-256 为 `464863461724c8efb44692bdee0a21491969ecb34c517f1de2aec88499fb4f38`。
- 本轮验证到数据生成链；没有执行20,000次NF更新、512 posterior samples与4096 Sobol base samples的A100/Slurm级全量训练。

