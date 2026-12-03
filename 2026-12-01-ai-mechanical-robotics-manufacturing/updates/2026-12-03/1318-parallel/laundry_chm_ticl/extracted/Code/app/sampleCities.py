"""Independent city selection and deterministic province-wide assembly."""
import collections
import hashlib
import json
import math
import multiprocessing
import os
import pickle
import queue
import threading
import time
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from pathlib import Path

from .common import StopRequested
from .computePolicy import memory_limited_workers
from .spatialPrepare import (CITY_EN, CITY_NAMES, CRS, RasterCatalog, _cfg, _frame,
                              _json, _read_buildings, _union, build_walk_graph,
                              make_candidates, neighborhood_features)


class _CityContext:
    def __init__(self, out, config, updates, running, stopping):
        self.out = out
        self.config = config
        self.updates = updates
        self.running = running
        self.stopping = stopping

    def checkpoint(self):
        while not self.running.wait(.2):
            if self.stopping.is_set():
                raise StopRequested('已停止城市筛选。')
        if self.stopping.is_set():
            raise StopRequested('已停止城市筛选。')

    def update(self, fraction, message):
        self.updates.put((self.city_index, fraction, message))


def _initialize(out, config, updates, running, stopping):
    global _context, _tables, _catalog
    import geopandas as gpd
    import pyarrow
    import rasterio
    from multiprocessing.util import Finalize
    from threadpoolctl import threadpool_limits

    updates.cancel_join_thread()
    pyarrow.set_cpu_count(1)
    pyarrow.set_io_thread_count(1)
    threadpool_limits(limits=1)
    env = rasterio.Env(GDAL_CACHEMAX=96 * 1024**2)
    env.__enter__()
    Finalize(None, env.__exit__, args=(None, None, None), exitpriority=5)
    _context = _CityContext(Path(out), config, updates, running, stopping)
    target = _context.out / 'clean/spatial'
    _tables = tuple(gpd.read_parquet(target / (name + '.parquet')) for name in
                    ('cities', 'building_tiles', 'osm_residential', 'roads', 'barriers'))
    metadata = json.loads((target / 'spatial_catalog.json').read_text(encoding='utf-8'))
    _catalog = RasterCatalog(metadata['rasters'])
    Finalize(None, _catalog.close, exitpriority=10)


def _city_file(out, ci):
    return Path(out) / 'cache/sample_cities' / f'JS{ci+1:02d}.pkl'


def _relay_controls(engine, running, stopping, finished):
    while not finished.is_set():
        if engine.stop_event.is_set():
            stopping.set()
            running.set()
            return
        if engine.pause_event.is_set():
            running.clear()
        else:
            running.set()
        finished.wait(.1)


def _select_city(ci):
    import numpy as np
    import pandas as pd
    from pyproj import Transformer
    from shapely.geometry import Point, box

    ctx = _context
    ctx.city_index = ci
    ctx.checkpoint()
    cities, tiles, residential, roads, barriers = _tables
    catalog = _catalog
    name = CITY_NAMES[ci]
    match = cities[cities['name'] == name]
    target = ctx.out / 'clean/spatial'
    shard = _city_file(ctx.out, ci)
    ctx.update(0., f'{name}开始住宅片区筛选')
    width=float(_cfg(ctx,'patch_width_m',500)); target_n=int(_cfg(ctx,'patches_per_city',12))
    candidates_n=int(_cfg(ctx,'candidates_per_patch',24)); max_access=float(_cfg(ctx,'max_access_m',100))
    max_pool=int(_cfg(ctx,'max_patch_pool_per_city',1200))
    tolon=Transformer.from_crs(CRS,'EPSG:4326',always_xy=True).transform
    patches=[]; all_candidates=[]; all_demands=[]; all_routes=[]; all_edges=[]; qc=[]
    ctx.checkpoint(); citygeom=_union(match.geometry)
    land=residential.iloc[residential.sindex.query(citygeom,predicate='intersects')].copy()
    land['geometry']=land.geometry.intersection(citygeom)
    land=land[~land.geometry.is_empty & (land.geometry.area>=2000.)]
    if land.empty: raise ValueError(f'{name}没有可用OSM住宅用地多边形。')
    unionland=_union(land.geometry)
    centers=set()
    for geom in land.geometry:
        x0,y0,x1,y1=geom.bounds
        for ix in range(math.floor(x0/width),math.ceil(x1/width)+1):
            for iy in range(math.floor(y0/width),math.ceil(y1/width)+1):
                x=(ix+.5)*width;y=(iy+.5)*width
                cell=box(x-width/2,y-width/2,x+width/2,y+width/2)
                if cell.intersection(geom).area>width*width*.10:
                    centers.add((ix,iy))
    pool=[]
    # deterministic broad spatial subsample, not first-neighbourhood bias
    centers=sorted(centers,key=lambda z:hashlib.sha1(f'{name}:{z}'.encode()).hexdigest())[:max_pool]
    tile_width = float(_cfg(ctx, 'building_tile_m', 10000))
    scan = sorted(enumerate(centers), key=lambda entry: (
        math.floor((entry[1][0]+.5)*width/tile_width),
        math.floor((entry[1][1]+.5)*width/tile_width)))
    for j,(original_rank,(ix,iy)) in enumerate(scan):
        ctx.checkpoint()
        if j%20==0: ctx.update(.3*j/max(1,len(centers)), f'{name}住宅片区形态筛选 {j}/{len(centers)}')
        x=(ix+.5)*width;y=(iy+.5)*width; cell=box(x-width/2,y-width/2,x+width/2,y+width/2)
        b=_read_buildings(tiles,cell)
        if b.empty: continue
        clipped=b.geometry.intersection(cell).area
        cover=float(clipped.sum()/cell.area)
        valid=b.height_m.notna()
        mean=float(np.average(b.loc[valid,'height_m'],weights=clipped[valid])) if valid.any() and clipped[valid].sum()>0 else float('nan')
        if cover<float(_cfg(ctx,'min_building_cover',.08)) or not np.isfinite(mean): continue
        pool.append((original_rank,dict(x=x,y=y,coverage=cover,height=mean,geometry=cell)))
    pool = [row for _, row in sorted(pool, key=lambda entry: entry[0])]
    if len(pool)<target_n: raise ValueError(f'{name}有效住宅片区仅{len(pool)}，不足目标{target_n}；请扩大max_patch_pool_per_city。')
    p=pd.DataFrame([{k:v for k,v in r.items() if k!='geometry'} for r in pool])
    # empirical rank bins guarantee deterministic, comparable density-height strata.
    p['density_bin']=np.minimum(2,(p.coverage.rank(method='first',pct=True)*3).astype(int))
    p['height_bin']=np.minimum(3,(p.height.rank(method='first',pct=True)*4).astype(int))
    order=[]; buckets=collections.defaultdict(list)
    for i,row in p.iterrows(): buckets[(int(row.density_bin),int(row.height_bin))].append(i)
    for key in buckets: buckets[key].sort(key=lambda i:abs(pool[i]['coverage']-.3))
    while any(buckets.values()):
        for key in sorted(buckets):
            if buckets[key]: order.append(buckets[key].pop(0))
    chosen=[]; city_rejected=0
    for oi,pi in enumerate(order):
        ctx.checkpoint(); item=pool[pi]; cell=item['geometry']; center=Point(item['x'],item['y'])
        if any(cell.intersection(q['geometry']).area>1. for q in chosen): continue
        neighborhood=cell.buffer(1000.)
        b=_read_buildings(tiles,neighborhood)
        r=roads.iloc[roads.sindex.query(neighborhood,predicate='intersects')].copy()
        wall=barriers.iloc[barriers.sindex.query(neighborhood,predicate='intersects')].copy() if len(barriers) else barriers
        cand=make_candidates(cell,b,unionland,r,wall,catalog,count=candidates_n,
            spacing=float(_cfg(ctx,'candidate_spacing_m',20)),setback=float(_cfg(ctx,'building_setback_m',2)),max_access=max_access)
        if len(cand)<candidates_n:
            city_rejected+=1; continue
        number=len(chosen)+1; patch_id=f'JS{ci+1:02d}_{number:02d}'
        lon,lat=tolon(item['x'],item['y'])
        patch=dict(patch_id=patch_id,city=name,city_en=CITY_EN[ci],city_id=ci+1,x=item['x'],y=item['y'],lon=lon,lat=lat,
            width_m=width,density_bin=int(p.at[pi,'density_bin']),height_bin=int(p.at[pi,'height_bin']),
            building_cover=item['coverage'],height_mean_m=item['height'],geometry=cell,
            demo=number<=2,representative=number<=5)
        residential_b=b[b.geometry.centroid.within(cell)&b.geometry.centroid.within(unionland)].copy()
        residential_b['residential_evidence']='OSM_landuse_residential'
        pop=catalog.stat(cell,'worldpop','sum')
        if not np.isfinite(pop) or pop<=0 or residential_b.empty:
            city_rejected+=1; continue
        # Floor-area proportional dasymetric allocation conserves the observed patch population exactly.
        weight=residential_b.footprint_area_m2.to_numpy()*np.maximum(residential_b.height_m.fillna(3.).to_numpy()/3.,1.)
        allocations=pop*weight/weight.sum()
        demand=[]
        for di,(rec,people) in enumerate(zip(residential_b.itertuples(),allocations)):
            q=rec.geometry.centroid
            demand.append(dict(node_id=f'{patch_id}_D{di+1:05d}',patch_id=patch_id,city=name,
                building_id=str(rec.building_id),x=q.x,y=q.y,population=float(people),geometry=q,
                demand_weight_basis='footprint_area * max(height / 3m,1); normalized to WorldPop count'))
        for k,c in enumerate(cand):
            c.update(candidate_id=f'{patch_id}_C{k+1:02d}',patch_id=patch_id,city=name,
                lon=tolon(c['x'],c['y'])[0],lat=tolon(c['x'],c['y'])[1])
        routes,edges=build_walk_graph(r,cand,demand,b,wall,patch_id,max_access=max_access)
        connected=set(routes.candidate_id) if len(routes) else set()
        if len(connected)<candidates_n:
            city_rejected+=1; continue
        for c in cand:
            c.update(neighborhood_features(Point(c['x'],c['y']),b,catalog))
        patch['population']=float(pop);patch['demand_nodes']=len(demand)
        served_ids=set(routes.node_id)
        patch['network_served_population']=float(sum(d['population'] for d in demand if d['node_id'] in served_ids))
        _frame(b,target/'buildings'/f'{patch_id}.parquet')
        catalog.clip(neighborhood,'canopy',target/'patch_rasters'/patch_id/'canopy.tif')
        catalog.clip(neighborhood,'worldcover',target/'patch_rasters'/patch_id/'worldcover.tif')
        for season in ('ndvi_summer','ndvi_winter','ndvi_recent'):
            catalog.clip(neighborhood,season,target/'patch_rasters'/patch_id/f'{season}.tif')
        chosen.append(patch); patches.append(patch); all_candidates.extend(cand);all_demands.extend(demand)
        all_routes.append(routes);all_edges.append(edges)
        ctx.update(.3+.7*len(chosen)/target_n,f'{name}已确定 {len(chosen)}/{target_n} 个真实可用住宅片区')
        if len(chosen)>=target_n: break
    qc.append(dict(city=name,pool=len(pool),selected=len(chosen),rejected_insufficient_open_space_or_access=city_rejected))
    if len(chosen)<target_n:
        _json(shard.with_suffix('.selection.json'),qc[0])
        raise ValueError(f'{name}已找到{len(chosen)}个符合空间与路网条件的样区，目标{target_n}。请提高spatial.max_patch_pool_per_city后继续；已选几何不会复制补齐。')
    # Demonstrators span the observed morphology; representatives are space-
    # filling within the actual selected samples, not simply the first five.
    z=np.array([[p['building_cover'],p['height_mean_m'],math.log1p(p['population'])] for p in chosen])
    z=(z-z.mean(axis=0))/np.maximum(z.std(axis=0),1e-6)
    distance=np.linalg.norm(z[:,None,:]-z[None,:,:],axis=2)
    selected=[int(np.argmin(np.linalg.norm(z,axis=1)))]
    while len(selected)<min(5,len(chosen)):
        remaining=[i for i in range(len(chosen)) if i not in selected]
        selected.append(max(remaining,key=lambda i:float(distance[i,selected].min())))
    a,b=np.unravel_index(int(distance.argmax()),distance.shape)
    if a==b and len(chosen)>1:b=(a+1)%len(chosen)
    for i,p in enumerate(chosen):p['representative']=i in selected;p['demo']=i in (a,b)

    with shard.with_suffix('.tmp').open('wb') as stream:
        pickle.dump((patches, all_candidates, all_demands, all_routes, all_edges, qc),
                    stream, protocol=pickle.HIGHEST_PROTOCOL)
    os.replace(shard.with_suffix('.tmp'), shard)


def prepare_city_shards(ctx, indices):
    """Complete the requested cities, reusing committed batches in this run's output."""
    indices = list(indices)
    completed = {ci for ci in indices if _city_file(ctx.out, ci).is_file()}
    todo = [ci for ci in indices if ci not in completed]
    if not todo:
        return
    _city_file(ctx.out, todo[0]).parent.mkdir(parents=True, exist_ok=True)
    workers = min(memory_limited_workers(len(todo), 2 * 1024**3),
                  max(1, int(ctx.config.get('workers', os.cpu_count() or 1))))
    spawn = multiprocessing.get_context('spawn')
    updates, running, stopping = spawn.Queue(), spawn.Event(), spawn.Event()
    running.set()
    pool = ProcessPoolExecutor(max_workers=workers, mp_context=spawn, initializer=_initialize,
                               initargs=(ctx.out, ctx.config, updates, running, stopping))
    fractions = dict.fromkeys(indices, 0.)
    for ci in completed:
        fractions[ci] = 1.
    engine = getattr(ctx, 'engine', None)
    finished = threading.Event()
    relay = None
    try:
        if engine is not None:
            relay = threading.Thread(target=_relay_controls, args=(engine, running, stopping, finished),
                                     name='sample-city-controls', daemon=True)
            relay.start()
        ctx.update(100*sum(fractions.values())/len(indices),
                   f'启动 {workers} 个城市筛选进程，已完成 {len(completed)}/{len(indices)} 市')
        pending = {pool.submit(_select_city, ci): ci for ci in todo}
        last_update = 0.
        message = ''
        while pending:
            ctx.checkpoint()
            done, _ = wait(pending, timeout=.4, return_when=FIRST_COMPLETED)
            while True:
                try:
                    ci, fraction, detail = updates.get_nowait()
                except queue.Empty:
                    break
                if ci not in completed:
                    fractions[ci] = min(.995, fraction)
                    message = detail
            for future in done:
                ci = pending.pop(future)
                future.result()
                completed.add(ci)
                fractions[ci] = 1.
                message = f'{CITY_NAMES[ci]}已保存'
            if message and (not pending or time.monotonic() - last_update >= .5):
                ctx.update(min(99., 100*sum(fractions.values())/len(indices)),
                           f'{message}，已完成 {len(completed)}/{len(indices)} 市')
                last_update = time.monotonic()
                message = ''
    finally:
        finished.set()
        if relay is not None:
            relay.join()
        stopping.set()
        running.set()
        pool.shutdown(wait=True, cancel_futures=True)
        updates.close()
        updates.join_thread()
        failures = {ci: _city_file(ctx.out, ci).with_suffix('.selection.json') for ci in todo}
        if any(p.is_file() and not _city_file(ctx.out, ci).is_file() for ci, p in failures.items()):
            progress = []
            for ci in indices:
                shard = _city_file(ctx.out, ci)
                if shard.is_file():
                    with shard.open('rb') as stream:
                        progress.extend(pickle.load(stream)[-1])
                elif ci in failures and failures[ci].is_file():
                    progress.append(json.loads(failures[ci].read_text(encoding='utf-8')))
            _json(Path(ctx.out)/'reports/spatial_selection_progress.json', progress)


def prep_samples(ctx):
    import geopandas as gpd
    import pandas as pd

    target = Path(ctx.out) / 'clean/spatial'
    available = set(pd.read_parquet(target / 'cities.parquet', columns=['name']).name)
    indices = [ci for ci, name in enumerate(CITY_NAMES) if name in available]
    prepare_city_shards(ctx, indices)
    patches, all_candidates, all_demands, all_routes, all_edges, qc = [], [], [], [], [], []
    for ci in indices:
        ctx.checkpoint()
        with _city_file(ctx.out, ci).open('rb') as stream:
            city = pickle.load(stream)
        for result, rows in zip((patches, all_candidates, all_demands, all_routes, all_edges, qc), city):
            result.extend(rows)
    # Exactly 64 representative patches when 156 are available: 12 cities*5 + one*4.
    desired=int(_cfg(ctx,'representative_patches',64))
    rep=[p for p in patches if p['representative']]
    for p in rep[desired:]: p['representative']=False
    for p in patches:
        if sum(q['representative'] for q in patches)>=desired: break
        p['representative']=True
    _frame(gpd.GeoDataFrame(patches,crs=CRS),target/'patches.parquet')
    _frame(gpd.GeoDataFrame(all_candidates,crs=CRS),target/'candidates.parquet')
    _frame(gpd.GeoDataFrame(all_demands,crs=CRS),target/'demand_nodes.parquet')
    _frame(pd.concat(all_routes,ignore_index=True),target/'walk_access.parquet')
    _frame(pd.concat(all_edges,ignore_index=True),target/'walk_edges.parquet')
    schema=dict(crs=CRS,patch_definition='500m x 500m square by default',
        neighborhood_scales='buffer radius in metres: 250,500,1000',
        formulas=dict(building_cover='intersection footprint area / buffer area',
            height_mean='footprint-area weighted measured or same-class neighbour-imputed height',
            height_cv='area-weighted standard deviation / area-weighted mean',
            sky_open_proxy='1 - mean(arctan(height / footprint_distance)) / (pi/2); not hemispherical SVF',
            population='sum(WorldPop people/pixel * intersection_fraction)',
            demand_population='patch_population * residential_floor_area / sum(residential_floor_area)',
            canopy_height_m='mean measured ETH canopy height in 10m radius',
            ndvi='(NIR-RED)/(NIR+RED); reflectance=DN*0.0001-0.1'),
        candidate_legal_basis='mapped residential open-space feasibility; excludes buildings/road carriageway/water/cropland/wetland/barriers; property permission is not encoded in OSM',
        worldpop_conservation_error=float(sum(p['population'] for p in patches)-sum(d['population'] for d in all_demands)))
    _json(target/'schema.json',schema)
    _json(Path(ctx.out)/'reports/spatial_qc.json',dict(cities=qc,patches=len(patches),candidates=len(all_candidates),
        demand_nodes=len(all_demands),demonstration_patches=sum(p['demo'] for p in patches),
        representative_patches=sum(p['representative'] for p in patches),population_conservation_error=schema['worldpop_conservation_error']))
    ctx.artifact(target/'patches.parquet');ctx.artifact(target/'candidates.parquet');ctx.update(100,'样区、候选微空间、需求与真实步行网络索引完成')
