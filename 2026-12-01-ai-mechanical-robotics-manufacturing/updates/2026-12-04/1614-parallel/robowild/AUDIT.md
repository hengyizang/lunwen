# RoboWild 固定快照审计

- 官方 Hugging Face 数据固定 revision：`40a24c8f22fe567da47de49a8cddba7c51ae5560`；createdAt `2026-11-20T15:20:32Z`，lastModified `2026-11-22T16:53:03Z`。
- API：14,012 files，`usedStorage=12,946,969,041` bytes；网页显示逻辑总量18.5 GB。非 gated。
- 数据卡及仓库主许可 Apache-2.0；`objects/`、`robots/`、`materials/` 的第三方资产保留各自上游许可。只再分发 README/LICENSE/NOTICE/API库存，不镜像第三方USD资产。
- 官方报告 `RoboWild.pdf` 在固定快照的本地核验 SHA-256：`1d9c1886f3f9240cb0cf9090142871abc669e0be8f83b9a39fb4b2fcc5cb66b8`；报告页眉日期2026-11-21，无 DOI/arXiv。

## AI 实验与评估单位

341 task instances来自239 unique setups：205只在Dexmate，34个setup在四种embodiment复用，故341不是341个独立任务定义。每个模型×reasoning setting×task只跑一次，无seed/CI；计分先对34个跨形态setup各自四次二值结果求均值，再与205个Dexmate setup按239个setup等权。

RGB ReAct最高：Fable 5.2 13.28%、GPT-6 Astra 11.61%、Gemini 4 Carbon 10.56%、Opus 5.5 6.49%、GPT-6.1 Sol 4.60%。Opus harness消融（239 Dexmate setup）：ReAct RGB 6.28%，+depth 6.69%，Claude Code RGB 12.13%，+depth 14.64%。所有G1共享任务均0成功。

限制：公开task/evaluator、无隐藏test；同场景/对象相关且每设置单次运行；仅Isaac Lab仿真，无真机。公开后继续调参会污染基准。
