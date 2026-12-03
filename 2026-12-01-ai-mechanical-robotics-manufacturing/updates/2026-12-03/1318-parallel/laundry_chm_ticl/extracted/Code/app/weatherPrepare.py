"""CF/GRIB-aware weather preparation and real observation validation.

Every weather row represents an interval beginning at time_utc. ERA5-Land daily
accumulations reset at 01 UTC, not midnight; previous-month state is carried
across archives. Radiation sources remain identifiable. No synthetic observation
or missing weather value is substituted as a real measurement.
"""
from __future__ import annotations
import collections
import contextlib
import json
import math
import os
import re
import shutil
import tempfile
import zipfile
from pathlib import Path

from .spatialPrepare import _json, _frame

CANONICAL = {
 't2m':(['t2m','2t','var_2t','temperature_2m','2m_temperature'],['2 metre temperature','2 meter temperature','2m temperature','air_temperature'],167),
 'd2m':(['d2m','2d','var_2d','dewpoint_2m','2m_dewpoint_temperature'],['2 metre dewpoint','2 meter dewpoint','dew_point_temperature'],168),
 'u10':(['u10','10u','var_10u','10m_u_component_of_wind'],['10 metre u wind','10 meter u wind','10m u component','eastward_wind'],165),
 'v10':(['v10','10v','var_10v','10m_v_component_of_wind'],['10 metre v wind','10 meter v wind','10m v component','northward_wind'],166),
 'sp':(['sp','var_sp','surface_pressure'],['surface pressure','surface_air_pressure'],134),
 'tp':(['tp','var_tp','total_precipitation'],['total precipitation','precipitation_amount','precipitation_flux'],228),
 'ssrd':(['ssrd','var_ssrd','surface_solar_radiation_downwards'],['surface solar radiation downwards','surface downward solar radiation','surface_downwelling_shortwave_flux_in_air'],169),
 'strd':(['strd','var_strd','surface_thermal_radiation_downwards'],['surface thermal radiation downwards','surface downward longwave radiation','surface_downwelling_longwave_flux_in_air'],175),
 'fdir':(['fdir','var_fdir','total_sky_direct_solar_radiation_at_surface'],['total sky direct solar radiation','total-sky direct solar radiation','direct solar radiation at surface','surface_direct_downwelling_shortwave_flux_in_air'],228021),
}
WEATHER_COLUMNS=['time_utc','year','patch_id','city','lat','lon','t_air_C','rh_pct','wind_m_s','wind_dir_deg',
 'pressure_Pa','rain_mm_h','ghi_W_m2','bhi_W_m2','dhi_W_m2','lw_W_m2']
WIND_DIRECTION_BASIS = ('wind_dir_deg is masked below 0.05 m/s for observation comparisons; '
                        'wind_forcing_dir_deg uses the sampled ERA5-Land u10/v10 for every nonzero vector.')


def _cfg(ctx,key,default):
    return ctx.config.get('weather',{}).get(key,default)


def identify_variable(name, attrs):
    """Identify from names and CF/GRIB metadata; archive filename is irrelevant."""
    clean=lambda s:re.sub(r'[^a-z0-9]+',' ',str(s).lower()).strip()
    n=clean(name); texts=' '.join(clean(attrs.get(k,'')) for k in ('long_name','standard_name','description','short_name','GRIB_name','GRIB_cfName','GRIB_shortName'))
    param=attrs.get('GRIB_paramId',attrs.get('paramId',attrs.get('parameter_number',None)))
    if param is None and 'ecmwf_parameter' in attrs:
        ep=int(attrs['ecmwf_parameter']);table=int(attrs.get('ecmwf_local_table',128))
        param=ep if table==128 else table*1000+ep
    for canonical,(aliases,phrases,pid) in CANONICAL.items():
        if n in [clean(a) for a in aliases]: return canonical
        if any(clean(p) in texts for p in phrases): return canonical
        try:
            if int(param)==pid: return canonical
        except (ValueError,TypeError): pass
        if n.startswith(canonical+' '): return canonical
    return None


def accumulation_to_hourly(values, times, *, mode='era5land_daily', previous=None):
    """Return increments and boundary state. Test covers 00→01 reset and month join."""
    import numpy as np
    import pandas as pd
    x=np.asarray(values,dtype='float64'); t=pd.DatetimeIndex(times)
    if x.ndim==1: x=x[:,None]; squeeze=True
    else: squeeze=False
    if mode=='hourly': out=x.copy()
    elif mode=='era5land_daily':
        out=np.full_like(x,np.nan)
        for i,stamp in enumerate(t):
            if stamp.hour==1:
                out[i]=x[i]
            else:
                prev=x[i-1] if i else (None if previous is None else previous[1])
                prevtime=t[i-1] if i else (None if previous is None else pd.Timestamp(previous[0]))
                if prev is not None and prevtime is not None and stamp-prevtime==pd.Timedelta(hours=1):
                    out[i]=x[i]-prev
        out[out < -1e-8]=np.nan
        out=np.where((out<0)&(out>=-1e-8),0.,out)
    else: raise ValueError('未知气象累计类型：'+mode)
    state=(t[-1],x[-1].copy()) if len(t) else previous
    return (out[:,0] if squeeze else out),state


def _accumulation_mode(attrs, source, canonical, override='auto'):
    if override!='auto': return override
    units=str(attrs.get('units','')).lower().replace(' ','')
    text=' '.join(str(attrs.get(k,'')) for k in ('cell_methods','long_name','comment','GRIB_stepType','stepType')).lower()
    if ('w' in units and ('m-2' in units or '/m' in units or 'm**-2' in units)) or 's-1' in units or '/s' in units:
        return 'hourly'
    if any(x in text for x in ('hourly accumulation','1 hour accumulation','one hour accumulation','hourly increment','time: mean','time: mean')):
        return 'hourly'
    start=attrs.get('GRIB_startStep',attrs.get('startStep'))
    end=attrs.get('GRIB_endStep',attrs.get('endStep'))
    try:
        if float(end)-float(start)==1: return 'hourly'
    except (ValueError,TypeError): pass
    # Standard ERA5 single-level accumulations are forecast-step hourly fields.
    return 'era5land_daily' if source=='D08' and canonical in ('tp','ssrd','strd') else 'hourly'


def convert_units(values, units, canonical):
    import numpy as np
    a=np.asarray(values,dtype='float64').copy()
    u=str(units).strip().lower().replace('**','').replace('^','').replace(' ','')
    if canonical in ('t2m','d2m'):
        if u in ('k','kelvin','degree_kelvin','degrees_k'): return a-273.15
        if u in ('c','degc','celsius','degree_celsius','degrees_celsius','°c'): return a
        raise ValueError(f'{canonical}温度单位无法识别：{units}')
    if canonical=='sp':
        if u in ('pa','pascal','pascals'): return a
        if u in ('hpa','mbar','millibar'): return a*100.
        if u=='kpa': return a*1000.
        raise ValueError(f'气压单位无法识别：{units}')
    if canonical in ('u10','v10'):
        if u in ('ms-1','m/s','ms−1','m.s-1'): return a
        if u in ('kmh-1','km/h'): return a/3.6
        raise ValueError(f'风速单位无法识别：{units}')
    if canonical in ('ssrd','strd','fdir'):
        if u in ('jm-2','j/m2','jm−2','wm-2s','wm−2s','w/m2s','wm-2sec'): return a/3600.
        if u in ('wm-2','w/m2','wm−2'): return a
        if u in ('whm-2','wh/m2'): return a
        if u in ('kjm-2','kj/m2'): return a/3.6
        raise ValueError(f'辐射单位无法识别：{units}')
    if canonical=='tp':
        if u in ('m','mofwater','mofwaterequivalent'): return a*1000.
        if u in ('mm','kgm-2','kg/m2','mmh-1','mm/h'): return a
        if u in ('kgm-2s-1','kg/m2/s','mms-1','mm/s'): return a*3600.
        if u in ('ms-1','m/s'): return a*3_600_000.
        raise ValueError(f'降水单位无法识别：{units}')
    return a


def rh_from_dewpoint(tair_c,dew_c):
    import numpy as np
    t=np.asarray(tair_c,dtype=float);d=np.asarray(dew_c,dtype=float)
    return np.clip(100.*np.exp(17.625*d/(243.04+d)-17.625*t/(243.04+t)),0.,100.)


def _coord(ds,kind):
    aliases={'lat':('latitude','lat','g0_lat_1','g0_lat_0'),
             'lon':('longitude','lon','g0_lon_2','g0_lon_1'),
             'time':('valid_time','time','forecast_initial_time','initial_time0_hours','time0','date')}[kind]
    for n in aliases:
        if n in ds: return n
    for n in ds.coords:
        a=ds[n].attrs; standard=str(a.get('standard_name','')).lower()
        if kind=='lat' and (standard=='latitude' or a.get('axis')=='Y' or 'degrees_north' in str(a.get('units',''))): return n
        if kind=='lon' and (standard=='longitude' or a.get('axis')=='X' or 'degrees_east' in str(a.get('units',''))): return n
        if kind=='time' and (standard=='time' or a.get('axis')=='T' or 'since' in str(a.get('units',''))): return n
    raise ValueError(f'NetCDF/GRIB未识别{kind}坐标。实际变量：'+','.join(list(ds.variables)[:30]))


def _extract_variable(ds,var,locations):
    import numpy as np
    import pandas as pd
    import xarray as xr
    from scipy.spatial import cKDTree
    latn=_coord(ds,'lat');lonn=_coord(ds,'lon');tn=_coord(ds,'time')
    lat=ds[latn];lon=ds[lonn]; arr=ds[var]
    desiredlon=locations.lon.to_numpy()
    if float(lon.min())>=0: desiredlon=desiredlon%360
    if lat.ndim==1 and lon.ndim==1 and lat.dims!=lon.dims:
        li=np.abs(lat.to_numpy()[:,None]-locations.lat.to_numpy()[None,:]).argmin(axis=0)
        lj=np.abs(lon.to_numpy()[:,None]-desiredlon[None,:]).argmin(axis=0)
        arr=arr.isel({lat.dims[0]:xr.DataArray(li,dims='site'),lon.dims[0]:xr.DataArray(lj,dims='site')})
        actual_lat=lat.to_numpy()[li];actual_lon=lon.to_numpy()[lj]
    else:
        la,lo=np.broadcast_arrays(lat.to_numpy(),lon.to_numpy())
        tree=cKDTree(np.column_stack([la.ravel(),lo.ravel()*np.cos(np.deg2rad(la.ravel()))]))
        q=np.column_stack([locations.lat.to_numpy(),desiredlon*np.cos(np.deg2rad(locations.lat.to_numpy()))])
        _,ix=tree.query(q); coords=np.unravel_index(ix,la.shape)
        dims=lat.dims if lat.ndim>=lon.ndim else lon.dims
        arr=arr.isel({d:xr.DataArray(v,dims='site') for d,v in zip(dims,coords)})
        actual_lat=la.ravel()[ix];actual_lon=lo.ravel()[ix]
    # ERA5 expver usually combines two complementary streams; choose final stream first.
    if 'expver' in arr.dims:
        slices=[arr.isel(expver=i,drop=True) for i in range(arr.sizes['expver'])]
        arr=slices[0]
        for other in slices[1:]: arr=arr.combine_first(other)
    timevar=ds[tn]
    forecast_dimension=next((d for d in arr.dims if d in ds and
        (d in ('forecast_hour','forecast_time0','forecast_period') or ds[d].attrs.get('standard_name')=='forecast_period')),None)
    if forecast_dimension and forecast_dimension not in timevar.dims:
        steps=ds[forecast_dimension]
        if np.issubdtype(steps.dtype,np.timedelta64):delta=steps.to_numpy()
        else:
            step_unit=str(steps.attrs.get('units','hours')).lower()
            unit='h' if 'hour' in step_unit else 'm' if 'minute' in step_unit else 's' if 'second' in step_unit else None
            if unit is None:raise ValueError('预报步长单位无法识别：'+step_unit)
            delta=pd.to_timedelta(steps.to_numpy(),unit=unit).to_numpy()
        base=np.asarray(timevar.to_numpy(),dtype='datetime64[ns]')
        valid=base[:,None]+delta[None,:]
        timevar=xr.DataArray(valid,dims=(timevar.dims[0],forecast_dimension))
        tn='_valid_time';arr=arr.assign_coords({tn:timevar})
    if tn not in arr.coords: arr=arr.assign_coords({tn:timevar})
    t_dims=list(timevar.dims)
    for d in list(arr.dims):
        if d not in t_dims+['site']:
            if arr.sizes[d]==1: arr=arr.isel({d:0},drop=True)
            else: raise ValueError(f'{var}存在未解析的多值维度{d}；请检查GDEX/ERA5产品层级。')
    if len(t_dims)==1:
        dim=t_dims[0]; a=arr.transpose(dim,'site').to_numpy();times=pd.to_datetime(timevar.to_numpy(),utc=True)
    else:
        a=arr.transpose(*t_dims,'site').to_numpy().reshape(-1,len(locations));times=pd.to_datetime(timevar.to_numpy().reshape(-1),utc=True)
    order=np.argsort(times.values)
    f=pd.DataFrame(a[order],index=times[order]);f=f.groupby(level=0).last()
    meta=dict(attrs=dict(ds[var].attrs),lat=np.asarray(actual_lat).tolist(),lon=np.asarray(actual_lon).tolist(),
        forecast_clock='initial_time + forecast_period' if forecast_dimension else 'valid_time')
    return f,meta


@contextlib.contextmanager
def _archive_files(path, cache):
    """Extract one archive at a time; refuse traversal paths, free scratch on completion."""
    path=Path(path)
    if not zipfile.is_zipfile(path):
        yield [path]; return
    cache=Path(cache); cache.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='weather_',dir=cache) as tmp:
        temp=Path(tmp).resolve(); files=[]
        with zipfile.ZipFile(path) as z:
            for info in z.infolist():
                if info.is_dir(): continue
                p=(temp/info.filename).resolve()
                if temp not in p.parents: raise ValueError('天气ZIP包含非法相对路径。')
                p.parent.mkdir(parents=True,exist_ok=True)
                with z.open(info) as src, p.open('wb') as out: shutil.copyfileobj(src,out,1024*1024)
                files.append(p)
        yield files


def _month_datasets(path, ctx):
    import xarray as xr
    with _archive_files(path,Path(ctx.out)/'cache/weather_month') as files:
        for p in files:
            ctx.checkpoint()
            if p.name.startswith('.') or '__MACOSX' in p.parts:continue
            if p.suffix.lower() in ('.json','.txt','.xml','.csv','.pdf','.md','.html','.htm','.yaml','.yml'): continue
            with p.open('rb') as stream:signature=stream.read(8)
            if signature[:4] not in (b'GRIB',b'CDF\x01',b'CDF\x02',b'CDF\x05') and signature!=b'\x89HDF\r\n\x1a\n':
                ctx.log(f'跳过天气归档中非NetCDF/GRIB成员：{p.name}');continue
            if signature[:4]==b'GRIB':
                try:
                    import cfgrib
                    datasets=cfgrib.open_datasets(str(p),backend_kwargs={'indexpath':''})
                except ImportError as e: raise RuntimeError('GDEX归档实际为GRIB，请安装程序包中的cfgrib/eccodes依赖后继续。') from e
            else:
                errors=[]; datasets=[]
                for engine in ('netcdf4','h5netcdf','scipy'):
                    try:
                        datasets=[xr.open_dataset(p,engine=engine,decode_times=True,mask_and_scale=True)];break
                    except Exception as e: errors.append(str(e)[:120])
                if not datasets: raise ValueError(f'不能读取天气归档内文件{p.name}: '+'; '.join(errors))
            for ds in datasets:
                try:
                    yield ds
                finally:
                    ds.close()


def extract_month(path, locations, source, ctx, previous=None, *, variables=None):
    import pandas as pd
    result={}; metadata={}; previous={} if previous is None else previous
    for ds in _month_datasets(path, ctx):
        for var in ds.data_vars:
            canonical=identify_variable(var,ds[var].attrs)
            if canonical is None or (variables is not None and canonical not in variables): continue
            f,meta=_extract_variable(ds,var,locations)
            attrs=meta['attrs'];units=attrs.get('units','')
            if canonical in ('tp','ssrd','strd','fdir'):
                mode=_accumulation_mode(attrs,source,canonical,_cfg(ctx,f'{source.lower()}_accumulation','auto'))
                increments,state=accumulation_to_hourly(f.to_numpy(),f.index,mode=mode,previous=previous.get(canonical))
                previous[canonical]=state
                f=pd.DataFrame(convert_units(increments,units,canonical),index=f.index-pd.Timedelta(hours=1))
                meta['accumulation_mode']=mode
                meta['timestamp_conversion']='accumulated/rate interval ends at ERA valid_time; output hour start = valid_time - 1h'
            else:
                f=pd.DataFrame(convert_units(f.to_numpy(),units,canonical),index=f.index)
                meta['timestamp_conversion']='instantaneous value at hour start; no 1h shift'
            # Multiple zip members may hold distinct consecutive time slices.
            result[canonical]=pd.concat([result[canonical],f]).sort_index().groupby(level=0).last() if canonical in result else f
            metadata[canonical]=meta
    if not result: raise ValueError(f'{path}中没有识别出研究所需气象变量。')
    return result,metadata,previous


def _weak_wind_directions(fields, locations):
    """Directions of nonzero ERA5-Land vectors below the directional QC threshold."""
    import numpy as np
    import pandas as pd
    u, v = fields['u10'].align(fields['v10'], join='inner')
    east, north = u.to_numpy(), v.to_numpy()
    speed = np.hypot(east, north)
    hours, sites = np.nonzero((speed > 0.) & (speed < .05))
    direction = (270. - np.rad2deg(np.arctan2(north[hours, sites], east[hours, sites]))) % 360.
    return pd.DataFrame(dict(patch_id=locations.patch_id.to_numpy()[sites],
                             time_utc=u.index.take(hours), wind_forcing_dir_deg=direction.astype('float32')))


def _add_forcing_direction(frame, weak):
    frame['wind_forcing_dir_deg'] = frame.wind_dir_deg.copy()
    if weak is not None:
        missing = frame.wind_dir_deg.isna()
        frame.loc[missing, 'wind_forcing_dir_deg'] = frame.loc[missing, 'time_utc'].map(weak).to_numpy()


def combine_weather(fields,locations,*,source_radiation=None):
    """Use ERA5 same-grid direct/total ratio on ERA5-Land GHI; preserve horizontal BHI."""
    import numpy as np
    import pandas as pd
    idx=None
    for f in fields.values(): idx=f.index if idx is None else idx.union(f.index)
    if idx is None: return []
    idx=idx.sort_values()
    aligned={name:frame.reindex(idx) for name,frame in fields.items()}
    radiation={}
    if source_radiation and 'ssrd' in source_radiation and 'fdir' in source_radiation:
        radiation={name:source_radiation[name].reindex(idx) for name in ('ssrd','fdir')}
    def get(name,i):
        return aligned[name].iloc[:,i].to_numpy() if name in aligned else np.full(len(idx),np.nan)
    outputs=[]
    for i,loc in enumerate(locations.itertuples()):
        t=get('t2m',i);d=get('d2m',i);u=get('u10',i);v=get('v10',i)
        ghi=get('ssrd',i);bhi=np.full(len(idx),np.nan)
        if radiation:
            total=radiation['ssrd'].iloc[:,i].to_numpy()
            direct=radiation['fdir'].iloc[:,i].to_numpy()
            ratio=np.divide(direct,total,out=np.zeros_like(total),where=total>1.)
            ratio=np.clip(ratio,0.,1.)
            ratio[~np.isfinite(total)|~np.isfinite(direct)]=np.nan
            bhi=np.maximum(0.,ghi)*ratio
        f=pd.DataFrame(dict(time_utc=idx,year=idx.year,patch_id=loc.patch_id,city=loc.city,lat=loc.lat,lon=loc.lon,
            t_air_C=t,rh_pct=rh_from_dewpoint(t,d),wind_m_s=np.hypot(u,v),
            wind_dir_deg=(270.-np.rad2deg(np.arctan2(v,u)))%360.,pressure_Pa=get('sp',i),
            rain_mm_h=get('tp',i),ghi_W_m2=ghi,bhi_W_m2=bhi,dhi_W_m2=ghi-bhi,lw_W_m2=get('strd',i)))
        f['wind_dir_deg']=f.wind_dir_deg.mask(f.wind_m_s<.05)
        for col,lo,hi in [('t_air_C',-60,60),('rh_pct',0,100),('wind_m_s',0,90),('pressure_Pa',50000,110000),
            ('rain_mm_h',0,300),('ghi_W_m2',0,1600),('bhi_W_m2',0,1600),('dhi_W_m2',0,1600),('lw_W_m2',0,800)]:
            # Minor negative radiative rounding is zero; substantial negatives are missing.
            if lo==0: f.loc[(f[col]>=-.01)&(f[col]<0),col]=0.
            f[col]=f[col].where((f[col]>=lo)&(f[col]<=hi))
        f['radiation_source']='ERA5Land_total_x_ERA5_same_grid_direct_fraction'
        f['time_basis']='hour_start_UTC; meteorology_at_start; accumulated_flux_over_hour'
        outputs.append(f)
    return outputs


def select_weather_windows(frame,patch_id,number=36,duration=72):
    import numpy as np
    import pandas as pd
    f=frame.copy();f['time_utc']=pd.to_datetime(f.time_utc,utc=True)
    f=f.sort_values('time_utc').drop_duplicates('time_utc').set_index('time_utc')
    complete=f[['t_air_C','rh_pct','wind_m_s','pressure_Pa','rain_mm_h','ghi_W_m2','bhi_W_m2','dhi_W_m2','lw_W_m2']].notna().all(axis=1)
    # Missing calendar hours are made explicit so a 72-row sequence cannot hide gaps.
    f=f.reindex(pd.date_range(f.index.min(),f.index.max(),freq='h'))
    complete=complete.reindex(f.index,fill_value=False)
    options=[]
    seasons={12:'winter',1:'winter',2:'winter',3:'spring',4:'spring',5:'spring',6:'summer',7:'summer',8:'summer',9:'autumn',10:'autumn',11:'autumn'}
    # UTC 00 is 08:00 local, corresponding to a typical laundry start.
    starts=np.flatnonzero(f.index.hour==0)
    starts=starts[starts+duration<=len(f)]
    if len(starts):
        windows=np.lib.stride_tricks.sliding_window_view
        years=f.index.year.to_numpy()
        starts=starts[(years[starts]==years[starts+duration-1]) & windows(complete.to_numpy(),duration)[starts].all(axis=1)]
        rainfall=windows(f.rain_mm_h.to_numpy(),duration)[starts]
        rain_counts=(rainfall>=.1).sum(axis=1)
        rain_totals=rainfall.sum(axis=1)
        energy_totals=windows(f.ghi_W_m2.to_numpy(),duration)[starts].sum(axis=1)/1000.
        mean_winds=windows(f.wind_m_s.to_numpy(),duration)[starts].mean(axis=1)
    for i,pos in enumerate(starts):
        t=f.index[pos]
        rain_hours=int(rain_counts[i]); rain=float(rain_totals[i])
        energy=float(energy_totals[i]); wind=float(mean_winds[i])
        if rain_hours>=24 or rain>=25.:kind='persistent_rain'
        elif rain_hours>0:kind='intermittent_rain'
        elif energy<6.:kind='low_sun_rainfree'
        elif wind>=2.5:kind='sunny_windy'
        else:kind='sunny_calm'
        options.append(dict(patch_id=patch_id,start_utc=t,year=int(t.year),season=seasons[t.month],weather_type=kind,
            split='train' if t.year<=2022 else 'validation' if t.year==2023 else 'test',
            rain_mm=rain,solar_kWh_m2=energy,mean_wind_m_s=wind,duration_h=duration))
    if not options: return pd.DataFrame(columns=['window_id','patch_id','start_utc','year','season','weather_type','split','duration_h'])
    # All splits and regimes are round-robin represented; no future-year weather used for training.
    buckets=collections.defaultdict(list)
    for x in options: buckets[(x['split'],x['season'],x['weather_type'])].append(x)
    frequency={key:len(values) for key,values in buckets.items()}
    for k,values in buckets.items():
        median=float(np.median([q['rain_mm'] for q in values]))
        values.sort(key=lambda x:(abs(x['rain_mm']-median),x['start_utc']))
    split_order=['train','validation','test'];season_order=['winter','spring','summer','autumn']
    regime_order=['sunny_windy','sunny_calm','low_sun_rainfree','intermittent_rain','persistent_rain']
    order=[]
    for regime_round in range(5):
        for season_index,season in enumerate(season_order):
            for split_index,split in enumerate(split_order):
                kind=regime_order[(regime_round+season_index+split_index)%5]
                order.append((split,season,kind))
    chosen=[]
    while any(buckets.values()) and len(chosen)<number:
        for key in order:
            while buckets[key]:
                item=buckets[key].pop(0)
                if not any(abs((item['start_utc']-q['start_utc']).total_seconds())<duration*3600 for q in chosen):
                    chosen.append(item);break
            if len(chosen)>=number:break
    chosen_counts=collections.Counter((q['split'],q['season'],q['weather_type']) for q in chosen)
    totals=collections.Counter()
    represented=collections.Counter()
    for key,n in frequency.items():
        totals[key[0]]+=n
        if chosen_counts[key]: represented[key[0]]+=n
    for i,q in enumerate(chosen):
        key=(q['split'],q['season'],q['weather_type'])
        q['window_id']=f'{patch_id}_W{i+1:03d}'
        q['historical_regime_frequency']=frequency[key]/totals[key[0]]
        q['represented_probability_mass']=represented[key[0]]/totals[key[0]]
        q['scenario_weight']=frequency[key]/represented[key[0]]/chosen_counts[key]
    return pd.DataFrame(chosen)


def _reference_locations(ctx,patches):
    """Add actual station/POWER coordinates to the ERA extraction, enabling location-
    matched external comparisons without re-reading 240 monthly archives later."""
    import pandas as pd
    from .inventory import find_manifest
    from .spatialPrepare import CITY_NAMES,CITY_EN
    _,manifest=find_manifest(ctx)
    stations={}
    for task in manifest:
        s=task.get('meta',{}).get('station',{})
        if s.get('id') and 'latitude' in s and 'longitude' in s: stations[s['id']]=s
    rows=[]
    for sid,s in sorted(stations.items()):
        distance=(patches.lat-float(s['latitude']))**2+((patches.lon-float(s['longitude']))*.85)**2
        near=patches.iloc[int(distance.to_numpy().argmin())]
        rows.append(dict(patch_id='STATION_'+sid,city=near.city,lat=float(s['latitude']),lon=float(s['longitude']),
            representative=False,point_kind='station',reference_id=sid))
    city_lookup={en.lower():cn for en,cn in zip(CITY_EN,CITY_NAMES)}
    for folder in sorted((Path(ctx.root)/'raw/D10_NASA_POWER').glob('*')):
        files=sorted(folder.glob('*_UTC.json')) if folder.is_dir() else []
        if not files:continue
        raw=json.loads(files[0].read_text(encoding='utf-8'))
        coordinates=raw.get('geometry',{}).get('coordinates',[])
        if len(coordinates)<2:continue
        city=city_lookup.get(folder.name.lower(),folder.name)
        rows.append(dict(patch_id='POWER_'+folder.name,city=city,lat=float(coordinates[1]),lon=float(coordinates[0]),
            representative=False,point_kind='power_reference',reference_id=folder.name))
    p=patches.copy();p['point_kind']='patch';p['reference_id']=''
    return pd.concat([p,pd.DataFrame(rows)],ignore_index=True)


def _land_sampling_locations(ctx, locations, archives):
    """Keep missing hours. Remap only patch cells with no source values in the study period."""
    import numpy as np
    import xarray as xr
    from pyproj import Geod

    patches = locations.loc[locations.point_kind.eq('patch')]
    sampled = locations.copy()
    if patches.empty:
        return sampled, []
    valid_land = None
    for path in archives:
        for ds in _month_datasets(path, ctx):
            variables = {identify_variable(name, arr.attrs): arr for name, arr in ds.data_vars.items()}
            variables.pop(None, None)
            if not variables:
                continue
            lat, lon = ds[_coord(ds, 'lat')], ds[_coord(ds, 'lon')]
            if lat.ndim != 1 or lon.ndim != 1 or lat.dims == lon.dims:
                return sampled, []
            y, x = lat.dims[0], lon.dims[0]
            ay, ax = lat.to_numpy(), lon.to_numpy()
            if valid_land is None:
                grid_y, grid_x = ay, ax
                valid_land = np.zeros((len(ay), len(ax)), dtype=bool)
                iy = np.abs(ay[:, None] - patches.lat.to_numpy()).argmin(axis=0)
                qlon = patches.lon.to_numpy() % 360 if ax.min() >= 0 else patches.lon.to_numpy()
                ix = np.abs(ax[:, None] - qlon).argmin(axis=0)
                has_data = np.zeros(len(patches), dtype=bool)
            elif not (grid_y.shape == ay.shape and grid_x.shape == ax.shape and
                      np.allclose(grid_y, ay, atol=1e-7, rtol=0) and np.allclose(grid_x, ax, atol=1e-7, rtol=0)):
                raise ValueError('ERA5-Land陆地掩膜检查期间经纬网格发生变化。')
            if 't2m' in variables:
                arr = variables['t2m']
                dims = [dim for dim in arr.dims if dim not in (y, x)]
                valid_land |= arr.notnull().any(dim=dims).transpose(y, x).to_numpy()
                has_data |= valid_land[iy, ix]
            for key, arr in variables.items():
                pending = np.flatnonzero(~has_data)
                if key == 't2m' or not len(pending):
                    continue
                points = arr.isel({y: xr.DataArray(iy[pending], dims='site'),
                                   x: xr.DataArray(ix[pending], dims='site')})
                has_data[pending] |= points.notnull().any(dim=[d for d in points.dims if d!='site']).to_numpy()
        if valid_land is not None and has_data.all():
            return sampled, []
    if valid_land is None or not valid_land.any():
        raise ValueError('ERA5-Land输入时段没有可定位的陆地气温格点。')
    yy, xx = np.nonzero(valid_land)
    glat, glon = grid_y[yy], grid_x[xx]
    geod = Geod(ellps='WGS84')
    records = []
    for i in np.flatnonzero(~has_data):
        patch = patches.iloc[i]
        _, _, distance = geod.inv(np.full_like(glon, patch.lon), np.full_like(glat, patch.lat), glon, glat)
        j = int(np.argmin(distance))
        sampled.loc[patch.name, ['lat', 'lon']] = [glat[j], glon[j]]
        records.append(dict(patch_id=patch.patch_id, requested_lat=patch.lat, requested_lon=patch.lon,
                            original_grid_lat=grid_y[iy[i]], original_grid_lon=grid_x[ix[i]],
                            sampled_grid_lat=glat[j], sampled_grid_lon=glon[j], distance_m=distance[j],
                            reason='original_ERA5_Land_cell_missing_all_fields_over_full_period',
                            method='nearest_observed_ERA5_Land_temperature_cell_WGS84'))
    return sampled, records


def prep_weather(ctx):
    import geopandas as gpd
    import pandas as pd
    import numpy as np
    target=Path(ctx.out)/'clean/weather';target.mkdir(parents=True,exist_ok=True)
    patches=gpd.read_parquet(Path(ctx.out)/'clean/spatial/patches.parquet')[['patch_id','city','lat','lon','representative']]
    locations=_reference_locations(ctx,patches)
    _frame(locations,target/'weather_locations.parquet')
    start=int(_cfg(ctx,'start_year',2016));end=int(_cfg(ctx,'end_year',2025))
    archives={source:{p.stem:p for p in sorted((Path(ctx.root)/f'raw/{folder}').glob('**/*.zip'))} for source,folder in [('D08','D08_ERA5_Land'),('D09','D09_ERA5_Radiation')]}
    months=[f'{y}-{m:02d}' for y in range(start,end+1) for m in range(1,13)]
    missing=[f'{s}/{m}.zip' for s in archives for m in months if m not in archives[s]]
    if missing: raise FileNotFoundError('气象归档缺失：'+', '.join(missing[:12]))
    land_locations, land_mapping = _land_sampling_locations(ctx, locations, (archives['D08'][m] for m in months))
    _json(target/'era5land_sampling.json', land_mapping)
    if land_mapping:
        ctx.artifact(target/'era5land_sampling.json')
    monthly=target/'monthly';monthly.mkdir(exist_ok=True)
    previous={'D08':{},'D09':{}}
    metadata_path=target/'source_metadata.json'
    metadata=json.loads(metadata_path.read_text(encoding='utf-8')) if metadata_path.exists() else {}
    boundary_carry={'D08':{},'D09':{}}
    weak_months=[]
    # Each month is at most sites×~744 hours; no ten-year provincial cube is loaded.
    for mi,month in enumerate(months):
        ctx.checkpoint(); combined={}; checkpoint=monthly/f'{month}.done.json'
        weak_path=monthly/'_weak_wind'/f'{month}.parquet'
        if checkpoint.exists():
            saved=json.loads(checkpoint.read_text(encoding='utf-8'))
            month_meta={source:saved.get('metadata',{}).get(source) or metadata.get(source,{}).get(month)
                        for source in archives}
            if saved.get('format_version')==2 and saved.get('land_mapping',[])==land_mapping and saved.get('patch_ids')==list(locations.patch_id) and all(month_meta.values()) and all((monthly/pid/f'{month}.parquet').exists() for pid in locations.patch_id):
                for source,meta in month_meta.items():
                    metadata.setdefault(source,{})[month]=meta
                for source, state in saved.get('previous',{}).items():
                    previous[source]={k:(pd.Timestamp(v[0]),np.array(v[1],dtype=float)) for k,v in state.items()}
                for source, paths in saved.get('tails',{}).items():
                    for var,p in paths.items():
                        f=pd.read_parquet(monthly/p);f.index=pd.to_datetime(f.index,utc=True)
                        boundary_carry[source][var]=f
                # Boundary radiation always placed in the month dictated by its actual hour-start time.
                if not weak_path.exists():
                    wind,_,_=extract_month(archives['D08'][month],land_locations,'D08',ctx,variables={'u10','v10'})
                    _frame(_weak_wind_directions(wind,locations), weak_path)
                weak_months.append(pd.read_parquet(weak_path))
                ctx.update((mi+1)/len(months)*75,f'气象月缓存 {month}');continue
        for source in ('D08','D09'):
            data,meta,state=extract_month(archives[source][month],land_locations if source=='D08' else locations,source,ctx,previous[source])
            previous[source]=state;metadata.setdefault(source,{})[month]=meta
            if source=='D08':
                weak=_weak_wind_directions(data,locations)
                _frame(weak,weak_path)
                weak_months.append(weak)
            combined[source]={}
            for var,f in data.items():
                if var in boundary_carry[source]:
                    f=pd.concat([boundary_carry[source][var],f]).sort_index().groupby(level=0).last()
                combined[source][var]=f
                boundary_carry[source][var]=f.tail(48)
        required=['t2m','d2m','u10','v10','sp','tp','ssrd','strd']
        absent=[x for x in required if x not in combined['D08']]
        if absent: raise ValueError(f'{month} ERA5-Land缺少变量：'+','.join(absent))
        if not {'ssrd','fdir'}.issubset(combined['D09']):
            raise ValueError(f'{month} GDEX/ERA5必须同时含总辐射ssrd和水平直射fdir，以计算同网格直射比例。')
        out=combine_weather(combined['D08'],locations,source_radiation=combined['D09'])
        for pid,f in zip(locations.patch_id,out): _frame(f,monthly/pid/f'{month}.parquet')
        savedprev={s:{k:[str(v[0]),v[1].tolist()] for k,v in previous[s].items()} for s in previous}
        tails={}
        for source,fields in boundary_carry.items():
            tails[source]={}
            for var,f in fields.items():
                relative=f'_boundary_state/{month}/{source}_{var}.parquet'
                p=monthly/relative;p.parent.mkdir(parents=True,exist_ok=True)
                tmp=p.with_suffix('.tmp.parquet');f.to_parquet(tmp,index=True);os.replace(tmp,p)
                tails[source][var]=relative
        _json(checkpoint,dict(format_version=2,month=month,patch_ids=list(locations.patch_id),land_mapping=land_mapping,previous=savedprev,tails=tails,
                              metadata={source:metadata[source][month] for source in archives}))
        ctx.update((mi+1)/len(months)*75,f'气象融合 {month}（{len(locations)} 个样区）')
    _json(metadata_path,metadata)
    weak_by_site={site:group.set_index('time_utc').wind_forcing_dir_deg
                  for site,group in pd.concat(weak_months,ignore_index=True).groupby('patch_id')}
    index=[];windows=[];qc=[]
    for pi,loc in enumerate(locations.itertuples()):
        ctx.checkpoint()
        parts=[pd.read_parquet(p) for p in sorted((monthly/loc.patch_id).glob('*.parquet'))]
        f=pd.concat(parts,ignore_index=True)
        f['time_utc']=pd.to_datetime(f.time_utc,utc=True)
        # Month boundaries have the prior radiation-hour and the new instantaneous sample
        # in separate partitions: combine by last non-null per variable, never drop one.
        f=f.sort_values('time_utc').groupby('time_utc',as_index=False).last()
        expected=pd.date_range(f'{start}-01-01',f'{end+1}-01-01',freq='h',inclusive='left',tz='UTC')
        f=f.set_index('time_utc').reindex(expected).rename_axis('time_utc').reset_index()
        f['year']=f.time_utc.dt.year;f['patch_id']=loc.patch_id;f['city']=loc.city;f['lat']=loc.lat;f['lon']=loc.lon
        f['radiation_source']='ERA5Land_total_x_ERA5_same_grid_direct_fraction'
        f['time_basis']='hour_start_UTC; meteorology_at_start; accumulated_flux_over_hour'
        for c in ('t_air_C','rh_pct','wind_m_s','wind_dir_deg','pressure_Pa','rain_mm_h','ghi_W_m2','bhi_W_m2','dhi_W_m2','lw_W_m2'):
            f[c]=f[c].astype('float32')
        _add_forcing_direction(f,weak_by_site.get(loc.patch_id))
        p=target/f'{loc.patch_id}.parquet';_frame(f,p)
        missing_counts={c:int(f[c].isna().sum()) for c in WEATHER_COLUMNS if c in f}
        qc.append(dict(patch_id=loc.patch_id,rows=len(f),missing=missing_counts))
        index.append(dict(patch_id=loc.patch_id,city=loc.city,path=str(p),rows=len(f),point_kind=loc.point_kind,
            start_utc=f.time_utc.iloc[0],end_utc=f.time_utc.iloc[-1]))
        if loc.point_kind=='patch':
            windows.append(select_weather_windows(f,loc.patch_id,int(_cfg(ctx,'windows_per_patch',
                _cfg(ctx,'windows_per_representative',36))),int(_cfg(ctx,'window_hours',72))))
        ctx.update(75+25*(pi+1)/len(locations),f'逐时样区气象文件 {pi+1}/{len(locations)}')
    _frame(pd.DataFrame(index),target/'weather_index.parquet')
    _frame(pd.concat(windows,ignore_index=True),target/'weather_windows.parquet')
    _json(Path(ctx.out)/'reports/weather_qc.json',dict(patches=qc,research_patches=len(patches),reference_locations=len(locations)-len(patches),years=[start,end],
        era5land_reset_utc_hour=1,time_basis='hour_start_UTC',
        instant_alignment='t2m,d2m,u10,v10,sp instantaneous at hour start',
        wind_direction_basis=WIND_DIRECTION_BASIS,
        radiation_alignment='ERA valid-time radiation accumulation for prior hour shifted -1h',
        radiation_partition='ERA5-Land GHI multiplied by co-located ERA5 horizontal-direct / ERA5 total ratio',
        first_boundary='2015-12-31 23:00 and final 2025-12-31 23:00 may lack adjacent archive; missing preserved',
        window_count=int(sum(len(x) for x in windows))))
    ctx.artifact(target/'weather_index.parquet');ctx.artifact(target/'weather_windows.parquet');ctx.update(100,'十年逐时气象与连续72小时天气窗口完成')


def read_power(path):
    import numpy as np
    import pandas as pd
    data=json.loads(Path(path).read_text(encoding='utf-8'))
    params=data.get('properties',{}).get('parameter',{})
    if not params: raise ValueError(f'NASA POWER JSON无parameter数据：{path}')
    fill=data.get('header',{}).get('fill_value',-999.)
    f=pd.DataFrame(params)
    f=f.apply(pd.to_numeric,errors='coerce').replace([fill,-999.,-9999.],np.nan)
    f.index=pd.to_datetime(f.index.astype(str),format='%Y%m%d%H',utc=True)
    f.index.name='time_utc'; f=f.reset_index()
    mapping={'T2M':'t_air_C','T2MDEW':'dewpoint_C','RH2M':'rh_pct','WS10M':'wind_m_s','PS':'pressure_Pa',
        'PRECTOTCORR':'rain_mm_h','ALLSKY_SFC_SW_DWN':'ghi_W_m2','ALLSKY_SFC_SW_DNI':'dni_W_m2','ALLSKY_SFC_SW_DIFF':'dhi_W_m2'}
    f=f.rename(columns=mapping)
    if 'pressure_Pa' in f:f['pressure_Pa']*=1000.
    geo=data.get('geometry',{}).get('coordinates',[None,None,None])
    f['lon']=geo[0];f['lat']=geo[1]
    f['source']='NASA_POWER';f['time_basis']='hour_start_UTC'
    if {'ghi_W_m2','dhi_W_m2'}.issubset(f): f['bhi_W_m2']=(f.ghi_W_m2-f.dhi_W_m2).clip(lower=0.)
    return f


def _column(frame,name):
    lookup={str(c).lower():c for c in frame.columns}
    return lookup.get(name.lower())


def clean_observations(raw):
    """GHCNh quality codes are source-dependent; flagged measurements stay in raw QC
    fields and cleaned values become NaN. Actual timestamps/frequencies are retained.
    """
    import pandas as pd
    import numpy as np
    date=_column(raw,'DATE')
    if date is not None: times=pd.to_datetime(raw[date],utc=True,errors='coerce')
    else:
        keys={k:_column(raw,k) for k in ('year','month','day','hour','minute')}
        if any(keys[k] is None for k in ('year','month','day','hour')): raise ValueError('GHCNh文件缺少日期字段。')
        times=pd.to_datetime(pd.DataFrame({k:pd.to_numeric(raw[v],errors='coerce') if v else 0 for k,v in keys.items()}),utc=True,errors='coerce')
    out=pd.DataFrame({'time_utc':times})
    for key,alias in [('Station_ID','station_id'),('Latitude','lat'),('Longitude','lon'),('Station_name','station_name')]:
        c=_column(raw,key)
        if key=='Station_ID' and c is None:c=_column(raw,'STATION')
        if c:out[alias]=raw[c]
    variables={'temperature':'t_air_C','dew_point_temperature':'dewpoint_C','wind_speed':'wind_m_s',
        'wind_direction':'wind_dir_deg','station_level_pressure':'pressure_Pa','relative_humidity':'rh_pct',
        'precipitation':'rain_mm_h','precipitation_3_hour':'rain_3h_mm'}
    qc={}
    legacy_313={'313','314','315','322','335','343','344','346'}
    legacy_220={'220','221','222','223','347','348'}
    for original,dest in variables.items():
        c=_column(raw,original)
        if c is None:continue
        val=pd.to_numeric(raw[c],errors='coerce').replace([-9999.,-999.,9999.,99999.],np.nan)
        qcol=_column(raw,original+'_Quality_Code'); scol=_column(raw,original+'_Source_Code');mcol=_column(raw,original+'_Measurement_Code')
        quality=raw[qcol].fillna('').astype(str).str.strip() if qcol else pd.Series('',index=raw.index)
        source=raw[scol].fillna('').astype(str).str.replace(r'\.0$','',regex=True) if scol else pd.Series('',index=raw.index)
        accepted=quality.eq('')|quality.eq('nan')
        accepted |= source.isin(legacy_313)&quality.isin(['0','1','4','5','9','A','U','P','I','M','R'])
        accepted |= source.isin(legacy_220)&quality.isin(['0','1','4'])
        accepted |= ~source.isin(legacy_313|legacy_220)&quality.isin(['0','1'])
        out[dest+'_raw']=val
        out[dest+'_quality']=quality;out[dest+'_source_code']=source
        if mcol:out[dest+'_measurement_code']=raw[mcol].fillna('').astype(str)
        out[dest]=val.where(accepted)
        qc[dest]=dict(total=int(val.notna().sum()),rejected=int((val.notna()&~accepted).sum()))
        if dest=='pressure_Pa':out[dest]*=100.
    if 'rh_pct' not in out and {'t_air_C','dewpoint_C'}.issubset(out):out['rh_pct']=rh_from_dewpoint(out.t_air_C,out.dewpoint_C)
    out=out[out.time_utc.notna()].sort_values('time_utc')
    # Duplicate records at identical station/time are combined only within the same observation.
    group=['time_utc']+(['station_id'] if 'station_id' in out else [])
    out=out.groupby(group,as_index=False,dropna=False).first()
    return out,qc


def paired_metrics(observed, model, columns, *, max_time_offset_minutes=0):
    import numpy as np
    import pandas as pd
    obs=observed.copy();mod=model.copy()
    obs['time_utc']=pd.to_datetime(obs.time_utc,utc=True);mod['time_utc']=pd.to_datetime(mod.time_utc,utc=True)
    cols=[c for c in columns if c in obs and c in mod]
    # Exact pairing preserves 3-hourly observations; no interpolation or infilling.
    pair=obs[['time_utc']+cols].merge(mod[['time_utc']+cols],on='time_utc',suffixes=('_obs','_model'))
    rows=[]
    for c in cols:
        good=pair[[c+'_obs',c+'_model']].dropna()
        if good.empty:continue
        diff=good[c+'_model'].to_numpy()-good[c+'_obs'].to_numpy()
        if c=='wind_dir_deg':diff=(diff+180.)%360.-180.
        rows.append(dict(variable=c,n=len(good),bias=float(diff.mean()),mae=float(np.abs(diff).mean()),
            rmse=float(np.sqrt(np.square(diff).mean())),pairing='exact_UTC_timestamp',observation_frequency_minutes=float(obs.time_utc.sort_values().diff().dt.total_seconds().median()/60.)))
    return rows


def prep_observations(ctx):
    import geopandas as gpd
    import pandas as pd
    import numpy as np
    from pyproj import Transformer
    from scipy.spatial import cKDTree
    target=Path(ctx.out)/'clean/weather';powerdir=target/'power';obsdir=target/'observations'
    powerdir.mkdir(exist_ok=True);obsdir.mkdir(exist_ok=True)
    patches=gpd.read_parquet(Path(ctx.out)/'clean/spatial/patches.parquet')
    transformer=Transformer.from_crs('EPSG:4326','EPSG:32650',always_xy=True)
    tree=cKDTree(patches[['x','y']].to_numpy());qc=[];metrics=[];poweridx=[];obsidx=[];source_comparison=[]
    from .spatialPrepare import CITY_NAMES,CITY_EN
    city_lookup={en.lower():cn for en,cn in zip(CITY_EN,CITY_NAMES)}
    reference_path=target/'weather_locations.parquet'
    references=pd.read_parquet(reference_path) if reference_path.exists() else pd.DataFrame()
    powerfiles=sorted((Path(ctx.root)/'raw/D10_NASA_POWER').glob('*/*_UTC.json'))
    obsfiles=sorted((Path(ctx.root)/'raw/D11_GHCNh').glob('**/*.parquet'))
    obsfiles+=sorted((Path(ctx.root)/'raw/D11_GHCNh').glob('**/*.psv'))
    if not powerfiles:raise FileNotFoundError('未找到NASA POWER真实逐时JSON文件。')
    if not obsfiles:raise FileNotFoundError('未找到GHCNh真实站年观测文件。')
    weathercache={}
    def closest(lon,lat,reference_id=None):
        if reference_id and not references.empty:
            matched=references[references.patch_id==reference_id]
            if len(matched) and (target/f'{reference_id}.parquet').exists():
                p=matched.iloc[0]
                if reference_id not in weathercache:
                    if len(weathercache)>=4:weathercache.pop(next(iter(weathercache)))
                    weathercache[reference_id]=pd.read_parquet(target/f'{reference_id}.parquet')
                return p,0.,weathercache[reference_id]
        x,y=transformer.transform(lon,lat);dist,idx=tree.query([x,y]);p=patches.iloc[int(idx)]
        if p.patch_id not in weathercache:
            if len(weathercache)>=4: weathercache.pop(next(iter(weathercache)))
            weathercache[p.patch_id]=pd.read_parquet(target/f'{p.patch_id}.parquet')
        return p,float(dist),weathercache[p.patch_id]
    total=len(powerfiles)+len(obsfiles)
    for j,path in enumerate(powerfiles):
        ctx.checkpoint();f=read_power(path)
        p=powerdir/f'{path.parent.name}_{path.stem}.parquet';_frame(f,p)
        fields=[c for c in WEATHER_COLUMNS if c in f and c not in ('time_utc','year','patch_id','city','lat','lon')]
        source=f[['time_utc']+fields].rename(columns={c:'power_'+c for c in fields})
        source['city']=city_lookup.get(path.parent.name.lower(),path.parent.name)
        source_comparison.append(source)
        good=f[['lon','lat']].dropna()
        if len(good):
            loc,dist,m=closest(float(good.lon.iloc[0]),float(good.lat.iloc[0]),'POWER_'+path.parent.name)
            for row in paired_metrics(f,m,['t_air_C','rh_pct','wind_m_s','pressure_Pa','rain_mm_h','ghi_W_m2','dhi_W_m2']):
                row.update(source='NASA_POWER',file=path.name,patch_id=loc.patch_id,distance_m=dist,
                    validation_type='independent_gridded_product_comparison');metrics.append(row)
        poweridx.append(dict(source_file=str(path),clean_file=str(p),rows=len(f)))
        ctx.update((j+1)/total*100,f'NASA POWER核对 {j+1}/{len(powerfiles)}')
    for j,path in enumerate(obsfiles):
        ctx.checkpoint()
        raw=pd.read_parquet(path) if path.suffix=='.parquet' else pd.read_csv(path,sep='|',low_memory=False)
        f,checks=clean_observations(raw)
        if 'station_id' not in f: f['station_id']=path.parent.name
        p=obsdir/f'{path.stem}.parquet';_frame(f,p)
        good=f[['lon','lat']].dropna() if {'lon','lat'}.issubset(f) else pd.DataFrame()
        if len(good):
            loc,dist,m=closest(float(good.lon.iloc[0]),float(good.lat.iloc[0]),'STATION_'+str(f.station_id.iloc[0]))
            columns=['t_air_C','dewpoint_C','rh_pct','wind_m_s','wind_dir_deg','pressure_Pa']
            for row in paired_metrics(f,m,columns):
                row.update(source='GHCNh',file=path.name,station_id=str(f.station_id.iloc[0]),patch_id=loc.patch_id,
                    distance_m=dist,validation_type='station_coordinate_matched_weather' if dist==0 else 'station_nearest_patch_weather');metrics.append(row)
            # Rain is accumulated over the period ending at observation time. Compare
            # 3-hour fields only with the sum of the three actual prior model hours.
            if 'rain_3h_mm' in f:
                mm=m[['time_utc','rain_mm_h']].copy().sort_values('time_utc')
                mm['rain_3h_mm']=mm.rain_mm_h.rolling(3,min_periods=3).sum();mm['time_utc']+=pd.Timedelta(hours=1)
                for row in paired_metrics(f,mm,['rain_3h_mm']):
                    row.update(source='GHCNh',file=path.name,station_id=str(f.station_id.iloc[0]),patch_id=loc.patch_id,
                        distance_m=dist,validation_type='station_3h_accumulation');metrics.append(row)
        qc.append(dict(file=path.name,rows=len(f),quality=checks,
            median_interval_minutes=float(f.time_utc.diff().dt.total_seconds().median()/60.) if len(f)>1 else None))
        obsidx.append(dict(source_file=str(path),clean_file=str(p),rows=len(f)))
        ctx.update((len(powerfiles)+j+1)/total*100,f'地面站观测质控 {j+1}/{len(obsfiles)}')
    _frame(pd.DataFrame(poweridx),target/'power_index.parquet');_frame(pd.DataFrame(obsidx),target/'observation_index.parquet')
    _frame(pd.concat(source_comparison,ignore_index=True).drop_duplicates(['city','time_utc']),target/'source_comparison.parquet')
    _frame(pd.DataFrame(metrics),Path(ctx.out)/'reports/weather_validation.parquet')
    _json(Path(ctx.out)/'reports/observation_qc.json',dict(files=qc,station_year_files=len(obsfiles),power_files=len(powerfiles),
        observation_fill='none',pairing='actual UTC timestamps; no artificial hourly observations',
        ghcnh_document='https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh_DOCUMENTATION.pdf',
        model_position='ERA5 queried at actual station coordinates; fallback nearest patch is recorded with distance_m'))
    ctx.artifact(Path(ctx.out)/'reports/weather_validation.parquet');ctx.update(100,'真实观测质控和逐项气象验证完成')
