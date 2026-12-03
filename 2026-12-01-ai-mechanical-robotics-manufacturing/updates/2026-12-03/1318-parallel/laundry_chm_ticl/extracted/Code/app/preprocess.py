"""Stage-one entry points. Scientific dependencies are imported only by workers."""
from __future__ import annotations


def register_steps():
    from .spatialPrepare import prep_spatial, prep_samples
    from .weatherPrepare import prep_weather, prep_observations
    return [
        dict(id='prep_spatial', title='空间数据清理与栅格索引', phase=1,
             handler=prep_spatial, depends=['prep_inventory'],
             outputs=['clean/spatial/spatial_catalog.json', 'clean/spatial/building_tiles.parquet',
                      'clean/spatial/osm_residential.parquet', 'clean/spatial/roads.parquet']),
        dict(id='prep_samples', title='住宅样区、候选微空间与需求索引', phase=1,
             handler=prep_samples, depends=['prep_spatial'],
             outputs=['clean/spatial/patches.parquet', 'clean/spatial/candidates.parquet',
                      'clean/spatial/demand_nodes.parquet', 'clean/spatial/walk_access.parquet',
                      'clean/spatial/walk_edges.parquet', 'reports/spatial_qc.json']),
        dict(id='prep_weather', title='十年逐时气象融合与连续天气窗口', phase=1,
             handler=prep_weather, depends=['prep_samples'],
             outputs=['clean/weather/weather_index.parquet', 'clean/weather/weather_windows.parquet',
                      'reports/weather_qc.json']),
        dict(id='prep_observations', title='地面观测质控与独立气象验证', phase=1,
             handler=prep_observations, depends=['prep_weather'],
             outputs=['clean/weather/power_index.parquet', 'clean/weather/observation_index.parquet',
                      'clean/weather/source_comparison.parquet', 'reports/weather_validation.parquet', 'reports/observation_qc.json']),
    ]
