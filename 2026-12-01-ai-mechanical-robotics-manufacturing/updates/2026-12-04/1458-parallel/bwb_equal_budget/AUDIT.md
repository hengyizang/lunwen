# BWB v3 代表数据与审计

来源：[Zenodo v3](https://doi.org/10.5281/zenodo.24769863)，作者 Mudit Atrey，数据/稿件/图 CC BY 4.0，代码 MIT（以官方README声明为准）。记录DOI不是期刊DOI。

- `data_and_code.zip`：97,120,585 bytes，平台和本地MD5均为 `e28909faa89ba660d67088ed1da147df`；完整解压1,990文件。
- `original_campaign_subset_200.csv`：从10,087行官方数据库按 Phase-1/Phase-2 × valid/invalid 四层各取50行；用稳定字段SHA-256排序，避免手选。`range_paper_basis_km`按官方README的203.3/160换算。
- `representative_runs/`：八个headline策略各保留seed0的完整有序run；这些只代表单seed，不用于冒充全体均值。
- `v4_summary.json`：111个headline run的官方全量汇总；AL和AL-R各一条提前耗尽run仍纳入。
- `euler_calibration_3p5mm.json`与`euler_oos_validation.json`：20设计拟合、12设计留出；留出RMSE 0.00326、最大绝对误差0.00695。
- `RANS_SUMMARY.md`：五个策略冠军的RANS排序保持一致。因为是事后选出的冠军且没有实物/飞行试验，只称一致性检查。

v3相对旧版的关键纠错：重复3.5mm Euler校准后静稳定裕度偏移约0.020而非0.035；受控实验不支持“range增益仅由surrogate loop造成”、clamp有可检测效果或交叉求解器构成验证。旧结果未删除，结论按v3降格。
