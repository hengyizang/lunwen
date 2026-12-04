# 2026-12-04 13:39（上海）并行增量

本轮六个独立子任务分别检索机械、机器人、机电一体化、智能制造，并另做原始数据审计和交叉复核；主流程只用既有仓库做去重与交付，不以GitHub或本地文件发现候选或支持事实。

## 主清单新增

| ID | 方向 | 增量 | 关键审计结论 |
|---|---|---|---|
| D195/P188 | 机器人 | Humanoid motion executability | 7,920动作、两控制器；495组才是主要不确定性单位，19个prompt文本跨组，单seed且无实机 |
| D196/P189 | 智能制造 | ORNL WAAM + agentic AI | 90轨来自单一build；四配置540次调用不能替代9条独立测试轨 |
| D197/P190 | 机电一体化 | TEP V1 + LaplaceDiag | 2017旧数据与2026新论文分列；249评估=83 base runs×3模型seed |
| D198/P191 | 机器人 | SeeingTouch | 600示范、279,217帧、1,400实机trial；验证episode仍与训练共享collection block |
| D199 | 机械 | propeller-arm surrogate v1 | 38/10-case LOGO与六实体对照；`test`目录和case004 blind均非完全未见几何 |

核心现为192个数据集和191条研究记录。D199没有公开支撑论文，故只新增数据工件而不虚构论文条目。

## 版本、许可与原始数据处理

- Humanoid官方ancillary为arXiv v2；只保存MIT小型复现文件和64条代表子集，第三方资产不镜像。
- ORNL 103.92 GB原始数据使用定制非主张条款，不能套用描述论文的CC BY-NC-ND；只保留官方入口和审计。
- Harvard TEP V1使用自定义公共领域奉献条款而非简写CC0；1.40 GB原件留在Dataverse，官方MD5已记录。
- SeeingTouch固定HF commit并保存CC BY 4.0的小型官方index、全部12个split和代表JSON；20 GB轨迹和1.5 GB权重留在官方仓。
- 螺旋桨数据为CC BY 4.0；保存约0.75 MB紧凑官方结果。内部manifest与API取得的根README存在真实哈希冲突，已显式记录。

## 暂缓/排除

详见 `candidate_review.csv`。RoboChrono虽有公开数据和AI评测，但公开答案、无隐藏test及动作顺序先验使证据弱于本轮实机SeeingTouch，留待后续更深污染审计；多项12月3–4日新论文仍仅承诺未来发布数据/代码，不进入核心。
