"""Result summary and one-to-one Figure source index, generated from actual outputs."""
from __future__ import annotations
import html
import json
from pathlib import Path
from .common import atomic_json, read_frame, utc_now, write_csv

FIGURES = [
 (1,'参考图1a+1b（合并为一张紧凑绘制）','总体研究框架与算法展开','紧凑技术路线+局部算法展开',['reports/effective_config.json','reports/data_groups.csv','physics/model_equations.json']),
 (2,'参考图2','江苏研究区、住区与微空间样本','多级区位与土地覆盖地图',['clean/spatial/patches.parquet','clean/spatial/candidates.parquet','clean/spatial/spatial_catalog.json']),
 (3,'参考图3','样区环境与形态分布','小提琴图+箱线图+散点',['clean/spatial/candidates.parquet']),
 (4,'参考图8','多源环境变量与性能数据关联结构','相关热图+配对散点+对角密度',['physics/cases.parquet']),
 (5,'参考图4','不同环境下的局地干燥物理性能','分组局地性能地图矩阵',['physics/candidate_geometry.parquet','physics/cases.parquet','physics/detailed_validation.parquet']),
 (6,'参考图11','输入形态、物理结果与AI输出对应','输入—物理—AI配对地图',['models/temporal_predictions.parquet','spatial/standardized_site_predictions.parquet','physics/candidate_geometry.parquet']),
 (7,'参考图5','省域与季节可靠晾干能力','省域指标×季节地图',['spatial/standardized_site_predictions.parquet','spatial/mgwr_patch_inputs_predictions.parquet']),
 (8,'参考图7','控制晾干能力的主导因素','SHAP条形+蜂群+依赖图',['mechanisms/tree_shap_values.parquet','mechanisms/tree_shap_importance.parquet','mechanisms/tabicl_permutation_importance.parquet']),
 (9,'参考图6','设计变量与环境因素的响应阈值','SHAP散点+交互着色+平滑与阈值',['mechanisms/tree_shap_values.parquet','mechanisms/gam_effect_curves.parquet','mechanisms/gam_turning_points.parquet']),
 (10,'参考图9','不同天气下设计改变的实际物理收益','天气分组的配对物理ΔQ散点矩阵',['mechanisms/paired_physical_interventions.parquet','mechanisms/physical_interactions.parquet']),
 (11,'参考图10','250/500/1000m空间尺度响应','多尺度SHAP散点+平滑+区间',['robustness/spatial_scale_metrics.parquet','robustness/spatial_scale_shap.parquet','robustness/physical_parameter_sensitivity.parquet']),
 (12,'参考图12','服务优先区及空间异质性','中心优先区地图+相关椭圆+双变量地图',['spatial/mgwr_coefficients.parquet','spatial/microspace_types.parquet','optimization/strategy_comparison.parquet']),
 (13,'参考图13','成本、服务与可靠性的设计前沿','三维点云+平面投影+第四色维度',['optimization/cost_service_reliability_frontier.parquet','optimization/strategy_comparison.parquet']),
 (14,'参考图14','方案改变、物理收益与网络服务改善','设计变化/ΔSHAP配对地图+容量和服务净收益',['verification/network_service_benefits.parquet','verification/scenario_performance.parquet','verification/surrogate_vs_detailed.parquet','verification/design_delta_shap.parquet'])
]


def _table(frame,limit=20):
    if frame is None or not len(frame):return '<p>无此项记录。</p>'
    frame=frame.head(limit).copy()
    return frame.to_html(index=False,border=0,float_format=lambda x:f'{x:.4g}',escape=True)


def run_report(ctx):
    import pandas as pd
    import pyarrow.parquet as pq
    root=ctx.out
    inventory=json.loads((root/'reports/inventory.json').read_text(encoding='utf-8'))
    spatial=json.loads((root/'reports/spatial_qc.json').read_text(encoding='utf-8'))
    active=json.loads((root/'models/active_learning_summary.json').read_text(encoding='utf-8'))
    registry=json.loads((root/'models/model_registry.json').read_text(encoding='utf-8'))
    verification=json.loads((root/'verification/experiment_summary.json').read_text(encoding='utf-8'))
    metrics=read_frame(root/'models/temporal_metrics.parquet')
    benefits=read_frame(root/'verification/network_service_benefits.parquet')
    counts={name:pq.ParquetFile(root/path).metadata.num_rows for name,path in {
        '住宅片区':'clean/spatial/patches.parquet','候选微空间':'clean/spatial/candidates.parquet',
        '物理工况':'physics/cases.parquet','天气窗口':'clean/weather/weather_windows.parquet',
        '优化运行':'optimization/run_index.parquet'}.items()}
    figure_rows=[]
    for number,reference,title,kind,paths in FIGURES:
        ctx.checkpoint()
        existing=[p for p in paths if (root/p).exists()]
        optional_missing=[p for p in paths if not (root/p).exists()]
        row=dict(figure=number,reference=reference,theme=title,core_chart_type=kind,source_files='; '.join(existing),
                 planned_supplemental_files='; '.join(optional_missing),subplot_count='实验完成后按正式结果确定')
        figure_rows.append(row)
        atomic_json(root/f'figures/Figure_{number:02d}/source_index.json',row)
        ctx.update(number/14*70,f'整理 Figure {number} 的真实结果来源')
    write_csv(figure_rows,root/'figures/figure_index.csv')
    # Small, portable tables for the subsequent manuscript/figure session.
    exports=[('models/temporal_metrics.parquet','paper_tables/model_temporal_metrics.csv'),
             ('models/transfer_metrics.parquet','paper_tables/model_transfer_metrics.csv'),
             ('physics/detailed_validation.parquet','paper_tables/detailed_validation.csv'),
             ('verification/network_service_benefits.parquet','paper_tables/verified_design_benefits.csv'),
             ('optimization/strategy_comparison.parquet','paper_tables/optimization_comparison.csv')]
    for source,dest in exports:
        write_csv(read_frame(root/source),root/dest)
    summary=dict(created_utc=utc_now(),counts=counts,inventory_tasks=inventory['tasks'],raw_bytes=inventory['bytes'],
                 spatial_qc=spatial,active_sampling=active,model_registry=registry,verification=verification,
                 figure_count=14,output_dir=str(root))
    atomic_json(root/'reports/research_summary.json',summary)
    if len(benefits):
        numeric=[c for c in ['expected_served_kg','CVaR_unmet_kg','net_service_gain_kg','tail_unmet_reduction_kg','cost_CNY'] if c in benefits]
        bystrategy=benefits.groupby('strategy')[numeric].mean().reset_index()
    else:bystrategy=benefits
    cards=''.join('<div><b>'+html.escape(k)+'</b><strong>'+f'{v:,}'+'</strong></div>' for k,v in counts.items())
    figure_html=_table(pd.DataFrame(figure_rows)[['figure','reference','theme','core_chart_type']],20)
    page='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>MFW 研究结果汇总</title><style>
    body{font-family:Segoe UI,Microsoft YaHei,sans-serif;background:#f3f5ef;color:#183e38;margin:0;padding:45px}main{max-width:1250px;margin:auto}h1{font-size:30px}h2{margin-top:38px;font-size:20px}.cards{display:flex;gap:15px;flex-wrap:wrap}.cards div{background:white;border:1px solid #d8e0d5;border-radius:8px;padding:20px;min-width:140px}.cards b{font-size:12px;color:#687c70}.cards strong{display:block;font-size:29px;margin-top:15px}p{font-size:13px;line-height:1.9}table{border-collapse:collapse;background:white;font-size:11px;width:100%;margin:16px 0}th,td{padding:11px;text-align:left;border-bottom:1px solid #e2e7dd}th{background:#e4ecdf}.scroll{overflow:auto}.tag{font-size:11px;letter-spacing:2px;color:#6a8371}a{color:#176c5e}code{font-size:12px}</style><main><p class="tag">MFW BAE NEW1 · COMPUTED RESULTS</p><h1>公共晾晒微空间研究结果</h1>'''
    page+='<p>本页由完成的实验文件自动生成。生成时间（UTC）：'+html.escape(summary['created_utc'])+'。</p><div class="cards">'+cards+'</div>'
    page+='<h2>AI时间划分验证</h2><p>训练：2016—2022；配置选择：2023；最终时间检验：2024—2025。共同上下文与全量树模型分别标记。</p><div class="scroll">'+_table(metrics,30)+'</div>'
    page+='<h2>方案物理复算后的服务结果</h2><p>下表为示范住区各策略的结果均值。逐住区、预算和天气场景保存在 verification 文件夹。服务量由复算容量与步行可达约束重新分配得到。</p><div class="scroll">'+_table(bystrategy)+'</div>'
    page+='<h2>Figure一对一来源索引</h2><p>图1沿用参考图1a与1b的紧凑合并，其余参考图各自对应一幅Figure。此处整理真实实验数据，子图数目在正式绘制时确定。</p><div class="scroll">'+figure_html+'</div>'
    page+='<h2>下一阶段写作文件</h2><p><code>paper_tables</code> 保存便于阅读的CSV；<code>figures</code> 保存14幅图的来源索引；<code>reports</code> 保存完整数据与方法参数记录。研究原始结果继续保留为Parquet。</p></main></html>'
    (root/'reports/research_summary.html').write_text(page,encoding='utf-8')
    ctx.artifact(root/'reports/research_summary.html');ctx.artifact(root/'reports/research_summary.json');ctx.artifact(root/'figures/figure_index.csv')
    ctx.update(100,'研究结果、写作表格与14幅Figure数据索引已汇总')


def register_steps():
    return [dict(id='research_report',title='汇总研究结果与14幅Figure数据索引',phase=2,handler=run_report,
                 depends=['verify_optimized','model_explain','model_mechanisms','model_spatial','model_robustness'],
                 outputs=['reports/research_summary.html','reports/research_summary.json','figures/figure_index.csv'])]
