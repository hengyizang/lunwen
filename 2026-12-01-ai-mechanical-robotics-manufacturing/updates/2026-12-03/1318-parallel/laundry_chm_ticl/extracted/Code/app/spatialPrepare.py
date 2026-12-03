"""Local, bounded-memory geospatial preparation for the Jiangsu laundry study.

Source data are never edited. CRS is UTM 50N (EPSG:32650). Numeric CBMF function
codes are interpreted only through an explicit FileGDB domain; OSM residential
landuse provides an independent, named residential selection when no domain is
published. All reported samples are actual distinct geometries.
"""
from __future__ import annotations
import collections
import hashlib
import json
import math
import os
import shutil
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait

from .computePolicy import memory_limited_workers

CRS = 'EPSG:32650'
CITY_NAMES = ('南京市','无锡市','徐州市','常州市','苏州市','南通市','连云港市',
              '淮安市','盐城市','扬州市','镇江市','泰州市','宿迁市')
CITY_EN = ('Nanjing','Wuxi','Xuzhou','Changzhou','Suzhou','Nantong','Lianyungang',
           'Huaian','Yancheng','Yangzhou','Zhenjiang','Taizhou','Suqian')


def _cfg(ctx, key, default):
    return ctx.config.get('spatial', {}).get(key, default)


def _json(path, obj):
    from .common import atomic_json
    atomic_json(path,obj)


def _frame(frame, path):
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    p = path.with_suffix('.tmp.parquet')
    frame.to_parquet(p, index=False); os.replace(p, path)


def _empty_geo(columns):
    import geopandas as gpd
    return gpd.GeoDataFrame({x: [] for x in columns}, geometry='geometry', crs=CRS)


def _union(geoms):
    import shapely
    return shapely.union_all(list(geoms))


def clean_buildings(frame, height_field='height', class_field='class_pred',
                    max_height=600., neighbor_radius=2000., neighbor_count=8):
    """Repair polygons, deduplicate, compute metric area; impute only from same-class
    measured local neighbours. Returns cleaned data plus explicit QC counters.
    No default building height is manufactured when donors are unavailable.
    """
    import geopandas as gpd
    import numpy as np
    import pandas as pd
    import shapely
    from scipy.spatial import cKDTree
    n0 = len(frame)
    if frame.crs is None:
        raise ValueError('CBMF建筑缺少CRS，无法进行米制空间分析。')
    a = frame.to_crs(CRS).copy()
    invalid = ~a.geometry.is_valid
    if invalid.any():
        a.loc[invalid, 'geometry'] = shapely.make_valid(a.loc[invalid].geometry.values)
    def polygonal(g):
        if g is None or g.is_empty:
            return None
        if g.geom_type in ('Polygon', 'MultiPolygon'):
            return g
        parts = [q for q in getattr(g, 'geoms', []) if q.geom_type in ('Polygon','MultiPolygon')]
        return shapely.union_all(parts) if parts else None
    a['geometry'] = a.geometry.map(polygonal)
    a = a[a.geometry.notna() & ~a.geometry.is_empty].copy()
    a = a[a.geometry.area >= 4.].copy()
    fields = {name.casefold(): name for name in a.columns}
    source_id = fields.get('id')
    height_field = fields.get(height_field.casefold())
    class_field = fields.get(class_field.casefold())
    a['building_id'] = a[source_id].astype(str) if source_id else a.geometry.map(
        lambda g: hashlib.sha1(g.wkb).hexdigest()[:20])
    # Geometry duplicate removal also catches repeated source IDs created by clip boundaries.
    a['_geometry_key'] = a.geometry.map(lambda g: hashlib.sha1(g.wkb).hexdigest())
    a = a.drop_duplicates('_geometry_key').drop_duplicates('building_id').drop(columns='_geometry_key')
    a['class_pred'] = a[class_field].astype(str) if class_field in a else 'unlabelled'
    a['footprint_area_m2'] = a.geometry.area.astype('float64')
    h = pd.to_numeric(a[height_field], errors='coerce') if height_field in a else pd.Series(float('nan'), index=a.index)
    h = h.where((h > 0) & (h <= max_height))
    a['height_original_m'] = h
    a['height_m'] = h
    a['height_imputed'] = False
    a['height_donor_distance_m'] = float('nan')
    cent = a.geometry.centroid
    a['x'] = cent.x; a['y'] = cent.y
    for _, sub in a.groupby('class_pred', sort=False):
        valid = sub['height_original_m'].notna()
        donor = sub.loc[valid]; missing = sub.loc[~valid]
        if donor.empty or missing.empty:
            continue
        tree = cKDTree(donor[['x','y']].to_numpy())
        d, ix = tree.query(missing[['x','y']].to_numpy(), k=min(neighbor_count, len(donor)),
                           distance_upper_bound=neighbor_radius)
        if d.ndim == 1:
            d = d[:,None]; ix = ix[:,None]
        vals = donor['height_original_m'].to_numpy()
        for j, idx in enumerate(missing.index):
            good = np.isfinite(d[j]) & (ix[j] < len(vals))
            if good.any():
                a.at[idx, 'height_m'] = float(np.median(vals[ix[j,good]]))
                a.at[idx, 'height_imputed'] = True
                a.at[idx, 'height_donor_distance_m'] = float(d[j,good].max())
    return a.reset_index(drop=True), dict(input=n0, invalid_geometry=int(invalid.sum()),
        retained=len(a), removed=n0-len(a), height_imputed=int(a.height_imputed.sum()),
        height_missing=int(a.height_m.isna().sum()))


def _class_domain(gdb):
    """Read author-supplied FileGDB coded-value domain if present; never guess codes."""
    import pyogrio
    result = {}
    try:
        items = pyogrio.read_dataframe(gdb, layer='GDB_Items', read_geometry=False,
                                      on_invalid='ignore', LIST_ALL_TABLES='YES')
        for column in ('Definition', 'definition'):
            if column not in items:
                continue
            for raw in items[column].dropna():
                try:
                    root = ET.fromstring(str(raw))
                    for pair in root.iter():
                        if pair.tag.rsplit('}',1)[-1] != 'CodedValue':
                            continue
                        values = {e.tag.rsplit('}',1)[-1]:e.text for e in pair}
                        if 'Code' in values and 'Name' in values:
                            result[str(values['Code'])] = str(values['Name'])
                except ET.ParseError:
                    continue
    except Exception:
        pass
    return result


def _extract_gdb(ctx):
    root = Path(ctx.root)
    configured = _cfg(ctx, 'building_source', '')
    if configured:
        p = Path(configured)
        if not p.is_absolute(): p = root / p
        if p.exists(): return p
        raise FileNotFoundError(f'建筑文件不存在：{p}')
    choices = sorted((root / 'raw/D01_CBMF').glob('*.gdb'))
    if choices: return choices[0]
    target = Path(ctx.out) / 'cache/cbmf'
    choices = sorted(target.glob('**/*.gdb')) if target.exists() else []
    if choices: return choices[0]
    archives = sorted((root / 'raw/D01_CBMF').glob('*.rar'))
    if not archives: raise FileNotFoundError('未找到 raw/D01_CBMF/Jiangsu.gdb.rar。')
    target.mkdir(parents=True, exist_ok=True)
    package = Path(getattr(ctx, 'package', Path(__file__).resolve().parents[1]))
    candidates = [package/'vendor/7zip/7z.exe', package/'vendor/7zip/7zz',
                  Path(shutil.which('7zz') or shutil.which('7z') or '/__missing_7z__')]
    exe = next((p for p in candidates if p.exists()), None)
    if exe is None: raise RuntimeError('程序包缺少7-Zip解压器，请重新解压完整程序包。')
    ctx.update(None, '解压CBMF FileGDB（保留原RAR文件）')
    args = [str(exe),'x','-y',str(archives[0]),'-o'+str(target)]
    if hasattr(ctx, 'run_process'):
        ctx.run_process(args)
    else:
        from .common import run_process
        run_process(ctx, args)
    choices = sorted(target.glob('**/*.gdb'))
    if not choices: raise ValueError('RAR解压完成，但未找到FileGDB目录。')
    return choices[0]


def _osm_extract(ctx, target):
    import geopandas as gpd
    import osmium
    from shapely import wkb
    pbf = sorted((Path(ctx.root)/'raw/D02_OSM').glob('*.pbf'))
    if not pbf: raise FileNotFoundError('未找到江苏OSM PBF文件。')
    road_rows, land_rows, barrier_rows = [], [], []
    wkbf = osmium.geom.WKBFactory()
    ctx.update(None, '读取OSM住宅用地、步行道路和空间障碍')
    class Handler(osmium.SimpleHandler):
        seen = 0
        def way(self, w):
            self.seen += 1
            if self.seen % 100000 == 0:
                ctx.checkpoint(); ctx.log(f'OSM已检查 {self.seen:,} 条way')
            tags = dict(w.tags)
            highway = tags.get('highway', '')
            barrier = tags.get('barrier', '')
            pedestrian = highway and highway not in ('motorway','motorway_link','trunk','trunk_link','construction','proposed')
            pedestrian = pedestrian and tags.get('foot','') not in ('no','private') and tags.get('access','') not in ('no','private')
            if not pedestrian and not barrier: return
            try: geom = wkb.loads(wkbf.create_linestring(w), hex=True)
            except Exception: return
            if pedestrian:
                road_rows.append(dict(osm_id=int(w.id), highway=highway, access=tags.get('access',''),
                    foot=tags.get('foot',''), layer=tags.get('layer','0'), bridge=tags.get('bridge',''),
                    tunnel=tags.get('tunnel',''), node_ids=json.dumps([int(n.ref) for n in w.nodes]), geometry=geom))
            if barrier and barrier not in ('entrance','gate','lift_gate','bollard','cycle_barrier'):
                barrier_rows.append(dict(osm_id=int(w.id), barrier=barrier, geometry=geom))
        def area(self, a):
            tags = dict(a.tags)
            if tags.get('landuse') != 'residential': return
            try: geom = wkb.loads(wkbf.create_multipolygon(a), hex=True)
            except Exception: return
            land_rows.append(dict(osm_id=int(a.orig_id()), name=tags.get('name',''),
                                  landuse='residential', geometry=geom))
    Handler().apply_file(str(pbf[0]), locations=True, idx='flex_mem')
    for name, rows, cols in [('roads',road_rows,['osm_id','highway','access','foot','layer','bridge','tunnel','node_ids','geometry']),
        ('osm_residential',land_rows,['osm_id','name','landuse','geometry']),
        ('barriers',barrier_rows,['osm_id','barrier','geometry'])]:
        if rows:
            f = gpd.GeoDataFrame(rows, crs='EPSG:4326').to_crs(CRS)
            f = f[f.geometry.is_valid & ~f.geometry.is_empty]
        else: f = _empty_geo(cols)
        _frame(f, target/f'{name}.parquet')
    if not land_rows:
        raise ValueError('OSM未提供住宅用地多边形，无法按原方案确定住宅样区。')
    if not road_rows:
        raise ValueError('OSM未提供可步行道路，无法建立真实路网可达性。')
    return dict(road_ways=len(road_rows), residential_polygons=len(land_rows), barriers=len(barrier_rows))


class RasterCatalog:
    """STRtree lookup + bounded LRU dataset cache; no repeated province-wide scan.
    Pixel counts (WorldPop) are fractionally intersected, never bilinear-resampled.
    """
    def __init__(self, entries, max_open=24):
        from shapely.geometry import box
        from shapely.strtree import STRtree
        self.entries = entries
        self.tree = STRtree([box(*e['bounds_utm']) for e in entries]) if entries else None
        self.handles = collections.OrderedDict(); self.max_open = max_open
        self.transforms = {}
    @classmethod
    def discover(cls, root, ctx=None):
        import rasterio
        from rasterio.warp import transform_bounds
        patterns = [
            ('worldcover','raw/D03_WorldCover/**/*.tif'), ('worldpop','raw/D04_WorldPop/**/*.tif'),
            ('canopy','raw/D05_ETH_Canopy2020/**/*height_m.tif'),
            ('ndvi_winter','raw/D06_Sentinel2/2020_winter/**/*B02_B03_B04_B08.tif'),
            ('ndvi_summer','raw/D06_Sentinel2/2020_summer/**/*B02_B03_B04_B08.tif'),
            ('ndvi_recent','raw/D06_Sentinel2/2025_recent/**/*B02_B03_B04_B08.tif'),
            ('dem','raw/D07_CopernicusDEM/**/*.tif')]
        entries=[]
        for kind, pattern in patterns:
            files=sorted(Path(root).glob(pattern))
            for p in files:
                if ctx: ctx.checkpoint()
                with rasterio.open(p) as s:
                    if s.crs is None: raise ValueError(f'栅格无CRS：{p}')
                    entries.append(dict(kind=kind,path=str(p),crs=s.crs.to_string(),
                        bounds_utm=list(transform_bounds(s.crs, CRS,*s.bounds,densify_pts=21)),
                        count=s.count,width=s.width,height=s.height,nodata=s.nodata,
                        pixel_size=[abs(s.res[0]),abs(s.res[1])]))
        return cls(entries)
    def close(self):
        for s in self.handles.values(): s.close()
        self.handles.clear()
    def _open(self, e):
        import rasterio
        p=e['path']
        if p in self.handles:
            self.handles.move_to_end(p); return self.handles[p]
        s=rasterio.open(p); self.handles[p]=s
        if len(self.handles)>self.max_open: self.handles.popitem(last=False)[1].close()
        return s
    def _matching(self, geom, kind):
        if self.tree is None: return []
        return [self.entries[int(i)] for i in self.tree.query(geom) if self.entries[int(i)]['kind']==kind]
    def _transform(self, source, target):
        from pyproj import Transformer
        key = (source, target)
        if key not in self.transforms:
            self.transforms[key] = Transformer.from_crs(source, target, always_xy=True).transform
        return self.transforms[key]
    def values(self, geom, kind, fractional=False):
        import numpy as np
        import shapely
        from shapely.ops import transform
        from shapely.geometry import mapping
        from rasterio.errors import WindowError
        from rasterio.features import geometry_mask
        from rasterio.windows import from_bounds, Window
        values=[]; weights=[]
        for e in self._matching(geom, kind):
            s=self._open(e)
            g=transform(self._transform(CRS,s.crs),geom)
            raw=from_bounds(*g.bounds,transform=s.transform)
            win=Window(math.floor(raw.col_off),math.floor(raw.row_off),math.ceil(raw.width)+2,math.ceil(raw.height)+2)
            try:
                win=win.intersection(Window(0,0,s.width,s.height))
            except WindowError:
                # The projected search envelope may extend beyond the native raster.
                continue
            if win.width<1 or win.height<1: continue
            band=[3,4] if kind.startswith('ndvi_') else [1]
            ar=s.read(band,window=win,masked=True).astype('float64')
            if kind.startswith('ndvi_'):
                red=ar[0]*0.0001-0.1; nir=ar[1]*0.0001-0.1
                den=red+nir
                dat=np.ma.masked_where((den<=0.001)|(ar[0]<=0)|(ar[1]<=0), (nir-red)/np.ma.maximum(den,0.001))
                dat=np.ma.masked_where((dat<-1)|(dat>1),dat)
            else: dat=ar[0]
            tr=s.window_transform(win)
            mask=geometry_mask([mapping(g)], out_shape=dat.shape,transform=tr,invert=True,all_touched=fractional)
            good=mask & ~np.ma.getmaskarray(dat) & np.isfinite(dat.filled(np.nan))
            if not good.any(): continue
            vals=np.asarray(dat)[good]; w=np.ones(len(vals))
            if fractional:
                rr,cc=np.where(good)
                x0,y0=tr*(cc,rr); x1,y1=tr*(cc+1,rr+1)
                pixels=shapely.box(np.minimum(x0,x1),np.minimum(y0,y1),np.maximum(x0,x1),np.maximum(y0,y1))
                w=shapely.area(shapely.intersection(g,pixels))/shapely.area(pixels)
            values.append(vals); weights.append(w)
        return (np.concatenate(values),np.concatenate(weights)) if values else (np.array([]),np.array([]))
    def stat(self, geom, kind, statistic='mean'):
        import numpy as np
        v,w=self.values(geom,kind,fractional=(kind=='worldpop'))
        if not len(v): return float('nan')
        if statistic=='sum': return float(np.sum(np.maximum(v,0)*w))
        if statistic=='median': return float(np.median(v))
        if statistic=='mode':
            u,n=np.unique(v,return_counts=True); return float(u[np.argmax(n)])
        return float(np.average(v,weights=w))
    def land_mask(self,geom,allowed=(10,20,30,50,60,100)):
        """Keep the complete native WorldCover pixel footprint of permissible land,
        including boundary cells; unknown/nodata pixels are excluded."""
        import numpy as np
        from shapely.ops import transform
        from shapely.geometry import shape
        from rasterio.errors import WindowError
        from rasterio.features import shapes
        from rasterio.windows import from_bounds,Window
        polygons=[]
        for e in self._matching(geom,'worldcover'):
            s=self._open(e)
            g=transform(self._transform(CRS,s.crs),geom)
            w=from_bounds(*g.bounds,transform=s.transform)
            w=Window(math.floor(w.col_off),math.floor(w.row_off),math.ceil(w.width)+2,math.ceil(w.height)+2)
            try:
                w=w.intersection(Window(0,0,s.width,s.height))
            except WindowError:
                continue
            a=s.read(1,window=w,masked=True)
            mask=np.isin(a.filled(0),allowed)&~np.ma.getmaskarray(a)
            to_metric=self._transform(s.crs,CRS)
            for polygon,value in shapes(mask.astype('uint8'),mask=mask,transform=s.window_transform(w)):
                if value:polygons.append(transform(to_metric,shape(polygon)))
        return geom.intersection(_union(polygons)) if polygons else geom.difference(geom)
    def clip(self, geom, kind, path):
        """Persist native-resolution source windows for independent physical ray tracing."""
        import rasterio
        from rasterio.merge import merge
        from rasterio.warp import transform_bounds
        es=self._matching(geom,kind)
        if not es: return None
        src=[self._open(e) for e in es]
        if len({s.crs.to_string() for s in src})!=1: return None
        bounds=transform_bounds(CRS,src[0].crs,*geom.bounds,densify_pts=21)
        ndvi=kind.startswith('ndvi_')
        dat,tr=merge(src,bounds=bounds,nodata=-9999,dtype='float32',indexes=[3,4] if ndvi else [1])
        if ndvi:
            import numpy as np
            red=dat[0]*.0001-.1;nir=dat[1]*.0001-.1;den=red+nir
            valid=(dat[0]>0)&(dat[1]>0)&(den>.001)
            values=np.divide(nir-red,den,out=np.full_like(red,-9999),where=valid)
            values[(values<-1)|(values>1)]=-9999
            dat=values[None,:,:]
        path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
        kw=src[0].profile.copy(); kw.update(driver='GTiff',height=dat.shape[1],width=dat.shape[2],
            count=1,transform=tr,dtype='float32',nodata=-9999,compress='deflate')
        kw.pop('blockxsize',None); kw.pop('blockysize',None); kw.pop('tiled',None)
        with rasterio.open(path,'w',**kw) as out: out.write(dat)
        return path


def _init_building_tiles(gdb, layer, columns, crs, province, grid, margin, domain, tile_dir):
    import pyarrow as pa
    from pyproj import Transformer

    global _building_tile_inputs
    pa.set_cpu_count(1)
    pa.set_io_thread_count(1)
    _building_tile_inputs = (gdb, layer, columns, Transformer.from_crs(CRS, crs, always_xy=True),
                             province, grid, margin, domain, tile_dir)


def _clean_building_tile(key):
    import pyogrio
    from shapely.geometry import box
    from shapely.ops import transform

    ix, iy = key
    gdb, layer, columns, transformer, province, grid, margin, domain, tile_dir = _building_tile_inputs
    path = tile_dir / f'{ix}_{iy}.parquet'
    cell = box(ix*grid, iy*grid, (ix+1)*grid, (iy+1)*grid)
    query = transform(transformer.transform, cell.buffer(margin))
    a = pyogrio.read_dataframe(gdb, layer=layer, bbox=query.bounds, columns=columns,
                               use_arrow=True, on_invalid='fix')
    if len(a):
        a, q = clean_buildings(a, neighbor_radius=margin)
        cent = a.geometry.centroid
        keep = ((cent.x >= ix*grid) & (cent.x < (ix+1)*grid) &
                (cent.y >= iy*grid) & (cent.y < (iy+1)*grid) & cent.intersects(province))
        a = a[keep].copy()
        a['class_name'] = a['class_pred'].map(domain).fillna(a['class_pred']).astype('string')
        a['residential_evidence'] = a['class_name'].str.lower().map(
            lambda s: 'CBMF_named_residential' if any(z in s for z in ('residen', '住宅', '居住')) else 'not_classified')
        q['retained'] = len(a)
        q['height_imputed'] = int(a.height_imputed.sum())
        q['height_missing'] = int(a.height_m.isna().sum())
    else:
        a = _empty_geo(['building_id','class_pred','class_name','height_original_m','height_m','height_imputed',
                        'height_donor_distance_m','footprint_area_m2','x','y','residential_evidence','geometry'])
        q = dict(input=0, retained=0, removed=0, invalid_geometry=0, height_imputed=0, height_missing=0)
    _frame(a, path)
    _json(path.with_suffix('.json'), dict(q, source_columns=list(columns)))
    return q


def prep_spatial(ctx):
    import geopandas as gpd
    import numpy as np
    import pandas as pd
    import pyogrio
    from shapely.geometry import box
    target=Path(ctx.out)/'clean/spatial'; target.mkdir(parents=True,exist_ok=True)
    boundary=Path(ctx.root)/'raw/D02_OSM/jiangsu_city_boundaries.geojson'
    cities=gpd.read_file(boundary,engine='pyogrio').to_crs(CRS)
    if 'name' not in cities: raise ValueError('城市边界缺少name字段。')
    cities=cities[cities['name'].isin(CITY_NAMES)].drop_duplicates('name')
    missing=set(CITY_NAMES)-set(cities['name'])
    if missing and not _cfg(ctx,'allow_subset_cities',False): raise ValueError('城市边界缺失：'+','.join(sorted(missing)))
    _frame(cities,target/'cities.parquet')
    if not all((target/f'{x}.parquet').exists() for x in ('roads','osm_residential','barriers')):
        osm_qc=_osm_extract(ctx,target)
    else: osm_qc={'cache_reused':True}
    gdb=_extract_gdb(ctx)
    layer_config=_cfg(ctx,'building_layer','')
    layers=pyogrio.list_layers(gdb)
    layer=layer_config or next((str(x[0]) for x in layers if x[1] and 'Polygon' in str(x[1])),str(layers[0,0]))
    info=pyogrio.read_info(gdb,layer=layer)
    if not info.get('crs'): raise ValueError('CBMF数据集没有坐标参考系。')
    domain=_class_domain(gdb) if str(gdb).endswith('.gdb') else {}
    _json(target/'cbmf_class_domain.json',dict(mapping=domain,
        numeric_codes_guessed=False,residential_selection='OSM landuse=residential plus named FileGDB domain, if present',
        source='https://zenodo.org/records/18595960'))
    fields = {name.casefold(): str(name) for name in info['fields']}
    if 'height' not in fields:
        raise ValueError(f'CBMF图层 {layer} 缺少建筑高度字段；已有字段：{", ".join(info["fields"])}')
    cols = [fields[name] for name in ('id','height','class_pred','area_geo') if name in fields]
    grid=float(_cfg(ctx,'building_tile_m',10000)); margin=float(_cfg(ctx,'height_neighbor_radius_m',2000))
    prov=_union(cities.geometry)
    x0,y0,x1,y1=prov.bounds
    tasks=[]
    for ix in range(math.floor(x0/grid),math.ceil(x1/grid)):
        for iy in range(math.floor(y0/grid),math.ceil(y1/grid)):
            cell=box(ix*grid,iy*grid,(ix+1)*grid,(iy+1)*grid)
            if cell.intersects(prov): tasks.append((ix,iy,cell))
    tile_dir=target/'building_tiles'; tile_dir.mkdir(exist_ok=True)
    receipts = {}
    missing_tiles = []
    for ix, iy, cell in tasks:
        path = tile_dir / f'{ix}_{iy}.parquet'
        receipt = path.with_suffix('.json')
        if path.exists() and receipt.exists():
            qc = json.loads(receipt.read_text(encoding='utf-8'))
            if qc.pop('source_columns', None) == cols:
                receipts[ix, iy] = qc
                continue
        missing_tiles.append((ix, iy))
    if missing_tiles:
        # Each process opens its own GDAL handle and retains only the current tile plus its halo.
        workers = min(61, memory_limited_workers(len(missing_tiles), 1536 * 1024**2))
        inputs = (gdb, layer, cols, info['crs'], prov, grid, margin, domain, tile_dir)
        todo = iter(missing_tiles)
        with ProcessPoolExecutor(workers, initializer=_init_building_tiles, initargs=inputs) as pool:
            pending = {}
            while pending or len(receipts) < len(tasks):
                ctx.checkpoint()
                while len(pending) < workers:
                    key = next(todo, None)
                    if key is None:
                        break
                    pending[pool.submit(_clean_building_tile, key)] = key
                finished, _ = wait(pending, timeout=1, return_when=FIRST_COMPLETED)
                for future in finished:
                    receipts[pending.pop(future)] = future.result()
                if finished:
                    ctx.update(85 * len(receipts)/len(tasks),
                               f'建筑清理 {len(receipts)}/{len(tasks)} 个空间分块（{workers} 个进程）')
    rows=[]; totals=collections.Counter()
    for ix, iy, cell in tasks:
        path = tile_dir / f'{ix}_{iy}.parquet'
        q = receipts[ix, iy]
        totals.update(q)
        if q['retained']:
            rows.append(dict(tile_id=f'{ix}_{iy}',path=str(path),count=q['retained'],geometry=cell))
    tiles=gpd.GeoDataFrame(rows,crs=CRS) if rows else _empty_geo(['tile_id','path','count','geometry'])
    if tiles.empty: raise ValueError('建筑空间查询结果为空，请检查CBMF图层和坐标系。')
    if totals['height_missing'] == totals['retained']:
        raise ValueError(f'CBMF图层 {layer} 的 {fields["height"]} 字段没有有效建筑高度。')
    _frame(tiles,target/'building_tiles.parquet')
    cat=RasterCatalog.discover(ctx.root,ctx)
    kinds=collections.Counter(e['kind'] for e in cat.entries)
    for required in ('worldcover','worldpop','canopy','ndvi_summer','ndvi_winter','ndvi_recent','dem'):
        if not kinds[required]: raise FileNotFoundError('空间栅格缺失：'+required)
    _json(target/'spatial_catalog.json',dict(crs=CRS,building_source=str(gdb),building_layer=layer,building_source_fields=cols,
        rasters=cat.entries,counts=dict(kinds),building_qc=dict(totals),osm_qc=osm_qc))
    cat.close(); ctx.artifact(target/'spatial_catalog.json'); ctx.update(100,'空间数据清理与索引完成')


_BUILDING_CACHE = collections.OrderedDict()


def _read_buildings(tiles, geom):
    import geopandas as gpd
    import pandas as pd
    ix=tiles.sindex.query(geom,predicate='intersects')
    frames=[]
    for p in tiles.iloc[ix]['path']:
        if p in _BUILDING_CACHE:
            _BUILDING_CACHE.move_to_end(p); a=_BUILDING_CACHE[p]
        else:
            a=gpd.read_parquet(p); _BUILDING_CACHE[p]=a
            while len(_BUILDING_CACHE)>4: _BUILDING_CACHE.popitem(last=False)
        rows=a.sindex.query(geom,predicate='intersects')
        rows.sort()
        frames.append(a.iloc[rows])
    if not frames: return _empty_geo(['building_id','height_m','geometry'])
    return gpd.GeoDataFrame(pd.concat(frames,ignore_index=True),crs=CRS).drop_duplicates('building_id')


def make_candidates(patch, buildings, residential, roads, barriers, catalog, *, count=24,
                    min_area=24., spacing=20., setback=2., max_access=100.):
    """Candidate footprint lies wholly in mapped residential open ground. Water,
    wetland, cropland, roads and physical barriers are removed. No count padding.
    """
    import numpy as np
    from shapely.geometry import Point, box
    from shapely.affinity import rotate
    from shapely.ops import nearest_points
    mask=patch.intersection(residential)
    if mask.is_empty or roads.empty: return []
    blocks=_union(buildings.geometry).buffer(setback) if len(buildings) else Point().buffer(0)
    road_union=_union(roads.geometry)
    widths={'footway':1.,'path':1.,'pedestrian':2.,'steps':1.,'living_street':2.5,
            'service':2.5,'residential':3.5,'tertiary':5.,'secondary':6.,'primary':8.}
    road_mask=_union([g.buffer(widths.get(k,3.)) for g,k in zip(roads.geometry,roads.highway)])
    barrier_mask=_union(barriers.geometry).buffer(.6) if len(barriers) else Point().buffer(0)
    free=mask.difference(blocks.union(road_mask).union(barrier_mask))
    if hasattr(catalog,'land_mask'):free=catalog.land_mask(free)
    if free.is_empty: return []
    x0,y0,x1,y1=free.bounds
    opts=[]
    for x in np.arange(math.ceil(x0/spacing)*spacing,x1,spacing):
        for y in np.arange(math.ceil(y0/spacing)*spacing,y1,spacing):
            point=Point(x,y)
            if not free.contains(point): continue
            if hasattr(catalog,'values'):
                cover,weights=catalog.values(point.buffer(5),'worldcover',fractional=True)
                if not len(cover):continue
                classes=np.unique(cover)
                lc=float(classes[np.argmax([weights[cover==v].sum() for v in classes])])
            else:lc=catalog.stat(point.buffer(5),'worldcover','mode')
            if not np.isfinite(lc) or int(lc) in (0,40,70,80,90,95): continue
            near=nearest_points(point,road_union)[1]
            distance=point.distance(near)
            if distance>max_access: continue
            from shapely.geometry import LineString
            connection=LineString([point,near])
            if connection.intersects(blocks) or connection.intersects(barrier_mask): continue
            footprint=None
            for angle in (0,45,90,135):
                rect=rotate(box(x-3.,y-2.,x+3.,y+2.),angle,origin=point)
                if free.covers(rect):
                    if hasattr(catalog,'values'):
                        cover,_=catalog.values(rect,'worldcover',fractional=True)
                        if len(cover)==0 or np.isin(cover,[0,40,70,80,90,95]).any():continue
                    footprint=rect; break
            if footprint is None: continue
            # Expand only inside available free land; kept as the actual site capacity envelope.
            envelope=free.intersection(point.buffer(spacing*.45,resolution=8))
            if envelope.geom_type=='MultiPolygon':
                envelope=next((g for g in envelope.geoms if g.covers(point)),footprint)
            area=float(envelope.area)
            if area<min_area: continue
            opts.append(dict(x=float(x),y=float(y),usable_area_m2=area,available_area_m2=area,
                max_rack_length_m=area/.15+2.*math.sqrt(area),capacity_kg=area*.20,
                access_distance_m=float(distance),landcover=int(lc),geometry=envelope,
                footprint_wkt=footprint.wkt,footprint_length_m=6.,footprint_width_m=4.,
                footprint_orientation_deg=float(angle),orientation_bearing_deg=float((90-angle)%180),
                footprint_orientation_convention='counterclockwise_from_east',capacity_basis='scenario_0.20kg_dry_fabric_per_m2'))
    # Greedy spatial dispersion; first is most accessible, later maximize minimum spacing.
    selected=[]
    while opts and len(selected)<count:
        if not selected: k=min(range(len(opts)),key=lambda i:(opts[i]['access_distance_m'],-opts[i]['usable_area_m2']))
        else:
            def score(i):
                d=min(math.hypot(opts[i]['x']-q['x'],opts[i]['y']-q['y']) for q in selected)
                return d - .05*opts[i]['access_distance_m']
            k=max(range(len(opts)),key=score)
        pick=opts.pop(k)
        if any(pick['geometry'].intersects(q['geometry']) for q in selected): continue
        selected.append(pick)
    return selected


def neighborhood_features(point, buildings, catalog, scales=(250,500,1000)):
    import numpy as np
    values={}
    for radius in scales:
        g=point.buffer(radius,resolution=24); s=f'{int(radius)}m'
        near=buildings[buildings.geometry.intersects(g)]
        areas=near.geometry.intersection(g).area.to_numpy()
        heights=near.height_m.to_numpy(dtype=float) if len(near) else np.array([])
        valid=np.isfinite(heights)
        cover=float(areas.sum()/g.area)
        mean=float(np.average(heights[valid],weights=areas[valid])) if valid.any() and areas[valid].sum()>0 else float('nan')
        sd=float(np.sqrt(np.average((heights[valid]-mean)**2,weights=areas[valid]))) if valid.any() and areas[valid].sum()>0 else float('nan')
        # Explicit geometric openness proxy, not labelled hemispherical SVF.
        distances=np.maximum(near.geometry.distance(point).to_numpy(),1.)
        blocked=float(np.mean(np.arctan2(heights[valid],distances[valid]))/(math.pi/2)) if valid.any() else 0.
        lc,w=catalog.values(g,'worldcover')
        values.update({f'building_cover_{s}':cover,f'height_mean_{s}':mean,
            f'height_cv_{s}':sd/mean if np.isfinite(mean) and mean>0 else float('nan'),
            f'sky_open_proxy_{s}':max(0.,1.-blocked),
            f'green_ratio_{s}':float(np.mean(np.isin(lc,[10,20,30]))) if len(lc) else float('nan'),
            f'blue_ratio_{s}':float(np.mean(np.isin(lc,[80,90,95]))) if len(lc) else float('nan'),
            f'population_{s}':catalog.stat(g,'worldpop','sum')})
    for kind in ('canopy','ndvi_summer','ndvi_winter','ndvi_recent','dem'):
        values['canopy_height_m' if kind=='canopy' else 'dem_m' if kind=='dem' else kind]=catalog.stat(point.buffer(10),kind)
    return values


def build_walk_graph(roads, candidates, demands, buildings, barriers, patch_id, max_access=100.):
    """Build true OSM-node network; split edges at projected access points.
    Route lengths include obstacle-tested access connectors, never straight-line substitutes.
    """
    import networkx as nx
    import pandas as pd
    import numpy as np
    import shapely
    from shapely.geometry import Point, LineString
    from shapely.strtree import STRtree
    segments=[]; edge_nodes=[]
    for row in roads.itertuples():
        coords=list(row.geometry.coords)
        try: nodes=json.loads(row.node_ids)
        except (TypeError,ValueError): nodes=[f'{row.osm_id}_{i}' for i in range(len(coords))]
        for j in range(len(coords)-1):
            seg=LineString([coords[j],coords[j+1]])
            if seg.length>.01:
                segments.append(seg); edge_nodes.append((str(nodes[j]),str(nodes[j+1])))
    if not segments: return pd.DataFrame(columns=['candidate_id','node_id','patch_id','distance_m']),pd.DataFrame(columns=['u','v','length_m','patch_id'])
    tree=STRtree(segments); split=collections.defaultdict(list); endpoints={}
    blockers=_union(buildings.geometry).buffer(.25) if len(buildings) else Point().buffer(0)
    parts=shapely.get_parts(blockers)
    obstacle_tree=STRtree(parts)
    wall=_union(barriers.geometry).buffer(.25) if len(barriers) else Point().buffer(0)
    shapely.prepare(wall)
    objects=[('c',r['candidate_id'],Point(r['x'],r['y']),None) for r in candidates]
    objects += [('d',r['node_id'],Point(r['x'],r['y']),r.get('building_id')) for r in demands]
    bybuilding={str(r.building_id):r.geometry for r in buildings.itertuples()}
    for typ,uid,p,owner in objects:
        possible=tree.query(p.buffer(max_access))
        choices=sorted(possible,key=lambda k:segments[int(k)].distance(p))[:16]
        owner_geom=bybuilding.get(str(owner)) if owner else None
        owner_mask=owner_geom.buffer(.5) if owner_geom is not None else None
        restricted={}
        for idx in choices:
            idx=int(idx); seg=segments[idx]; offset=seg.project(p); q=seg.interpolate(offset)
            conn=LineString([p,q])
            if conn.length>max_access or wall.intersects(conn): continue
            hits=obstacle_tree.query(conn,predicate='intersects')
            if len(hits):
                if owner_mask is None: continue
                # Only intersected components of the buffered building union can block this connector.
                for hit in hits:
                    if hit not in restricted:
                        restricted[hit]=parts[hit].difference(owner_mask)
                if any(restricted[hit].intersects(conn) for hit in hits): continue
            name=f'{typ}:{uid}'
            split[idx].append((offset,name,q)); endpoints[name]=(uid,conn.length,typ)
            break
    graph=nx.Graph(); edges=[]
    for idx,(seg,(u,v)) in enumerate(zip(segments,edge_nodes)):
        chain=[(0.,u,Point(seg.coords[0]))]+sorted(split[idx],key=lambda x:x[0])+[(seg.length,v,Point(seg.coords[-1]))]
        for a,b in zip(chain[:-1],chain[1:]):
            length=max(0.,b[0]-a[0])
            graph.add_edge(a[1],b[1],weight=length)
            edges.append(dict(u=a[1],v=b[1],length_m=length,patch_id=patch_id,
                from_x=a[2].x,from_y=a[2].y,to_x=b[2].x,to_y=b[2].y))
    routes=[]
    for name,(cid,access,typ) in endpoints.items():
        if typ!='c': continue
        distances=nx.single_source_dijkstra_path_length(graph,name,weight='weight',cutoff=2000.)
        for dest,(did,daccess,dtyp) in endpoints.items():
            if dtyp=='d' and dest in distances:
                routes.append(dict(candidate_id=cid,node_id=did,patch_id=patch_id,
                    distance_m=float(access+distances[dest]+daccess)))
    return pd.DataFrame(routes,columns=['candidate_id','node_id','patch_id','distance_m']),pd.DataFrame(edges)


def prep_samples(ctx):
    from .sampleCities import prep_samples as prepare
    return prepare(ctx)
