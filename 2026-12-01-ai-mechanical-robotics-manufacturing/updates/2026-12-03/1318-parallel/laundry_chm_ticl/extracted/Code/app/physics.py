"""Geometry -> radiation/air exchange -> coupled textile water/enthalpy model.

The main model is a reduced control-volume model. Detailed validation calls
the separate, spatial finite-volume airflow solver in flow.py. No measured
outdoor drying observations are invented by either model.
"""
from __future__ import annotations
import copy
import hashlib
import json
import math
from pathlib import Path
from collections import OrderedDict, deque
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

_WEATHER_CACHE=OrderedDict()
_WINDOW_INDEX_CACHE={}
_TREE_RASTER_CACHE=OrderedDict()

from .materials import default_params,load_params,hh_moisture,run_materials,_save_json


def default_designs():
    base=dict(spacing_m=.8,orientation_deg=0.,canopy_cover=0.,solar_transmittance=1.,
              side_openness=1.,footprint_m2=36.,height_m=1.8,cloth_drop_m=1.,rod_coverage=.8)
    variants=[("baseline",{}),("dense",{"spacing_m":.4}),("spaced",{"spacing_m":1.2}),
              ("rotated",{"orientation_deg":90.}),
              ("canopy",{"canopy_cover":1.,"solar_transmittance":.75}),
              ("sheltered",{"canopy_cover":1.,"solar_transmittance":.75,"side_openness":.5})]
    return [dict(base,design_id=name,**changes) if not changes else {**base,**changes,"design_id":name} for name,changes in variants]


def _number(value,default=0.):
    try:
        x=float(value)
        return x if math.isfinite(x) else default
    except (ValueError,TypeError):return default


def rack_geometry(candidate,design):
    available=_number(candidate.get("available_area_m2",candidate.get("usable_area_m2")),36.)
    area=max(.1,min(available,_number(design.get("footprint_m2"),36.)))
    base_length=max(.5,_number(candidate.get("footprint_length_m"),6.))
    base_width=max(.5,_number(candidate.get("footprint_width_m"),4.))
    aspect=base_length/base_width
    length=math.sqrt(area*aspect);width=area/length
    if candidate.get("geometry") is not None and "x" in candidate and "y" in candidate:
        from shapely.geometry import box
        from shapely.affinity import rotate,translate
        feasible=_read_geometry(candidate["geometry"])
        angle=90-float(design.get("orientation_deg",0.))
        def fits(scale):
            rectangle=box(-length*scale/2,-width*scale/2,length*scale/2,width*scale/2)
            rectangle=translate(rotate(rectangle,angle,origin=(0,0)),xoff=float(candidate["x"]),yoff=float(candidate["y"]))
            return feasible.covers(rectangle)
        if not fits(1.):
            low=0.;high=1.
            for _ in range(24):
                middle=(low+high)/2
                if fits(middle):low=middle
                else:high=middle
            length*=low;width*=low
        if min(length,width)<.5:raise ValueError("给定杆向在真实候选足迹内没有可安装的矩形。")
    else:
        # A scalar area alone never grants a larger or differently shaped parcel.
        factor=min(1.,base_length/length,base_width/width)
        length*=factor;width*=factor
    area=length*width
    spacing=max(.15,_number(design.get("spacing_m"),.8))
    rows=max(1,int(math.floor(width/spacing))+1)
    rod_length=min(rows*length,_number(candidate.get("max_rack_length_m"),1e9))
    return {"area_m2":area,"length_m":length,"width_m":width,"rows":rows,
            "rod_length_m":rod_length,"spacing_m":spacing}


def nominal_capacity(candidate,design,fabric="cotton",params=None):
    params=params or default_params();f=params["fabrics"][fabric]
    if "nominal_load_kg" in design:return max(0.,float(design["nominal_load_kg"]))
    geo=rack_geometry(candidate,design)
    solid=geo["rod_length_m"]*float(design.get("cloth_drop_m",1.))*float(design.get("rod_coverage",.8))*f["areal_density_kg_m2"]
    ref=hh_moisture(params["reference"]["rh_fraction"],f["hh_des"])
    return solid*(1+ref)


def rack_footprint(candidate,design):
    """The exact rectangle used for capacity and collision checks, EPSG:32650."""
    from shapely.geometry import box
    from shapely.affinity import rotate,translate
    g=rack_geometry(candidate,design)
    rectangle=box(-g["length_m"]/2,-g["width_m"]/2,g["length_m"]/2,g["width_m"]/2)
    return translate(rotate(rectangle,90-float(design.get("orientation_deg",0.)),origin=(0,0)),
                     xoff=float(candidate["x"]),yoff=float(candidate["y"]))


def solar_position(times,lat,lon):
    """NOAA solar geometry; UTC hour/date explicitly used, east longitude positive."""
    import numpy as np
    import pandas as pd
    t=pd.DatetimeIndex(pd.to_datetime(times,utc=True))
    hour=t.hour.to_numpy()+t.minute.to_numpy()/60+t.second.to_numpy()/3600
    day=t.dayofyear.to_numpy()
    gamma=2*np.pi/365*(day-1+(hour-12)/24)
    eq=229.18*(.000075+.001868*np.cos(gamma)-.032077*np.sin(gamma)-.014615*np.cos(2*gamma)-.040849*np.sin(2*gamma))
    decl=.006918-.399912*np.cos(gamma)+.070257*np.sin(gamma)-.006758*np.cos(2*gamma)+.000907*np.sin(2*gamma)-.002697*np.cos(3*gamma)+.00148*np.sin(3*gamma)
    ha=np.deg2rad((hour*60+eq+4*lon)%1440/4-180)
    phi=np.deg2rad(lat)
    elev=np.arcsin(np.clip(np.sin(phi)*np.sin(decl)+np.cos(phi)*np.cos(decl)*np.cos(ha),-1,1))
    az=(np.arctan2(np.sin(ha),np.cos(ha)*np.sin(phi)-np.tan(decl)*np.cos(phi))+np.pi)%(2*np.pi)
    return np.rad2deg(elev),np.rad2deg(az)


def _horizon(candidate):
    import numpy as np
    value=candidate.get("horizon_deg",candidate.get("horizon72",None))
    if isinstance(value,str):value=json.loads(value)
    if value is None:return np.zeros(72)
    v=np.asarray(value,dtype=float)
    return v


def _tree_transmission(candidate,weather,elevation,azimuth,params=None):
    import numpy as np
    import pandas as pd
    settings=(params or default_params())["solver"]
    horizon=candidate.get("tree_horizon_deg")
    if horizon is None or (isinstance(horizon,float) and not math.isfinite(horizon)):return np.ones(len(weather)),np.zeros(len(weather),bool),np.ones(len(weather))
    if isinstance(horizon,str):horizon=json.loads(horizon)
    horizon=np.asarray(horizon,float)
    occulted=elevation<np.interp(azimuth,np.arange(len(horizon))*360/len(horizon),horizon,period=360)
    # Seasonal opacity is a parameterized canopy scenario, constrained by the
    # actual summer/winter NDVI contrast, rather than a measured leaf-area index.
    summer=_number(candidate.get("tree_ndvi_summer",candidate.get("ndvi_summer")),float("nan"));winter=_number(candidate.get("tree_ndvi_winter",candidate.get("ndvi_winter")),float("nan"))
    valid_ndvi=math.isfinite(summer) and math.isfinite(winter)
    deciduous=max(0.,min(1.,(summer-winter)/max(.1,summer))) if valid_ndvi else 0.
    days=pd.DatetimeIndex(pd.to_datetime(weather.time_utc,utc=True)).dayofyear.to_numpy()
    leaf_fraction=(1+np.cos(2*np.pi*(days-200)/365))/2
    tau_on=float(settings.get("leaf_on_transmittance",.15));tau_off=float(settings.get("leaf_off_transmittance",.65))
    tau=tau_on+(tau_off-tau_on)*deciduous*(1-leaf_fraction) if valid_ndvi else np.full(len(weather),float(settings.get("unobserved_canopy_transmittance",.4)))
    return np.where(occulted,tau,1.),occulted,tau


def _wind_direction(weather):
    direction = weather["wind_dir_deg"]
    if "wind_forcing_dir_deg" in weather:
        calm = (weather["wind_m_s"] > 0) & (weather["wind_m_s"] < .05)
        direction = direction.fillna(weather["wind_forcing_dir_deg"].where(calm))
    return direction.to_numpy(float)


def build_case_features(candidate,design,weather,fabric):
    import numpy as np
    features={}
    spatial=["lat","lon","dem_m","canopy_height_m","ndvi_summer","ndvi_winter","ndvi_recent",
             "height_mean_250m","height_mean_500m","height_mean_1000m","building_cover_250m",
             "building_cover_500m","building_cover_1000m","sky_open_proxy_250m","sky_open_proxy_500m",
             "sky_open_proxy_1000m","access_distance_m"]
    for k in spatial:features[k]=_number(candidate.get(k),float("nan"))
    for radius in [250,500,1000]:
        for name in ["height_cv","green_ratio","blue_ratio","population"]:
            key=f"{name}_{radius}m";features[key]=_number(candidate.get(key),float("nan"))
    h=_horizon(candidate)
    features["sky_view_factor"]=_number(candidate.get("sky_view_factor"),float(np.mean(np.cos(np.deg2rad(h))**2)))
    features["horizon_mean_deg"]=float(h.mean());features["horizon_p90_deg"]=float(np.quantile(h,.9))
    for k in ["spacing_m","orientation_deg","canopy_cover","solar_transmittance","side_openness","height_m","cloth_drop_m","rod_coverage"]:
        features[k]=_number(design.get(k),default_designs()[0].get(k,0.))
    geometry=rack_geometry(candidate,design)
    features.update(footprint_m2=geometry["area_m2"],rod_length_m=geometry["rod_length_m"],rack_rows=geometry["rows"],fabric_cotton=float(fabric=="cotton"))
    for hours in [8,24,72]:
        w=weather.iloc[:hours]
        for column in ["t_air_C","rh_pct","wind_m_s","ghi_W_m2","lw_W_m2"]:
            v=w[column].to_numpy(float)
            features[f"{column}_mean{hours}"]=float(v.mean())
            if hours==24:
                features[f"{column}_min24"]=float(v.min());features[f"{column}_max24"]=float(v.max())
        features[f"rain_mm_sum{hours}"]=float(w.rain_mm_h.sum())
        features[f"wet_hours{hours}"]=float((w.rain_mm_h>0.1).sum())
    import pandas as pd
    first=weather.iloc[:24]
    elevation,azimuth=solar_position(pd.to_datetime(first.time_utc,utc=True)+pd.Timedelta(minutes=30),features["lat"],features["lon"])
    solar_horizon=np.interp(azimuth,np.arange(len(h))*360/len(h),h,period=360)
    sunlit=(elevation>solar_horizon)&(elevation>0)
    features["sunlit_hours24"]=float(sunlit.sum())
    tree_trans,tree_shadow,leaf_tau=_tree_transmission(candidate,first,elevation,azimuth)
    features["tree_shade_hours24"]=float((tree_shadow&(elevation>0)).sum())
    features["tree_transmittance24"]=float(tree_trans.mean())
    features["solar_access_kWh_m2_24"]=float((first.bhi_W_m2.to_numpy(float)*sunlit*tree_trans+first.dhi_W_m2.to_numpy(float)*features["sky_view_factor"]).sum()/1000)
    features["mean_solar_elevation24"]=float(np.maximum(elevation,0).mean())
    wind=_wind_direction(first)*np.pi/180
    features["wind_direction_sin24"]=float(np.sin(wind).mean());features["wind_direction_cos24"]=float(np.cos(wind).mean())
    return features


def _forcing(candidate,design,weather,fabric,params):
    import numpy as np
    import pandas as pd
    f=params["fabrics"][fabric];s=params["solver"];g=rack_geometry(candidate,design)
    n=len(weather)
    values={c:weather[c].to_numpy(float) for c in ["t_air_C","rh_pct","wind_m_s","pressure_Pa","rain_mm_h","ghi_W_m2","bhi_W_m2","dhi_W_m2","lw_W_m2"]}
    values["wind_dir_deg"]=_wind_direction(weather)
    if not all(np.isfinite(v).all() for v in values.values()):raise ValueError("物理窗口存在缺测或无限值。")
    ref=hh_moisture(params["reference"]["rh_fraction"],f["hh_des"])
    capacity=nominal_capacity(candidate,design,fabric,params);solid=capacity/(1+ref)
    area_one=1/f["areal_density_kg_m2"]
    cover=float(design.get("canopy_cover",0));tau=float(design.get("solar_transmittance",1))
    openness=max(.05,float(design.get("side_openness",1)))
    height=float(design.get("height_m",1.8));drop=float(design.get("cloth_drop_m",1))
    axis=float(design.get("orientation_deg",0))*np.pi/180
    direction=values["wind_dir_deg"]*np.pi/180
    frontal=np.abs(np.sin(direction-axis))
    sky=_number(candidate.get("sky_view_factor"),float(np.mean(np.cos(np.deg2rad(_horizon(candidate)))**2)))
    indoor=bool(design.get("indoor",False))
    if indoor:
        speed=values["wind_m_s"]*float(s.get("wind_multiplier",1))
    else:
        z0=float(s.get("roughness_m",.1))
        profile=math.log((max(.15,height-drop/2)+z0)/z0)/math.log((10+z0)/z0)
        block=_number(candidate.get("building_cover_500m"),.25)
        hmean=_number(candidate.get("height_mean_500m"),12.)
        geometry_factor=math.sqrt(1/(1+1.2*block*hmean/max(height,1)))
        factor=candidate.get("wind_factor",geometry_factor*profile)
        if isinstance(factor,(list,tuple,np.ndarray)):
            factor=np.interp(values["wind_dir_deg"],np.arange(len(factor))*360/len(factor),np.asarray(factor),period=360)
        speed=values["wind_m_s"]*factor*float(s.get("wind_multiplier",1))
    # Momentum balance through an array of porous cloth planes. Increasing rods
    # increases both capacity and frontal drag, using the same derived geometry.
    frontal_density=(g["rows"]-1)*drop*float(design.get("rod_coverage",.8))*frontal/max(g["width_m"],.1)
    if not candidate.get("rack_drag_resolved",False):speed=speed*openness/np.sqrt(1+float(s.get("cloth_drag_coefficient",1.2))*frontal_density)
    mix=float(s.get("turbulent_exchange_m2_s",.015))
    exchange=(speed/g["length_m"]+mix/(g["spacing_m"]**2))*openness
    if "air_exchange_s_1" in candidate:
        exchanges=candidate["air_exchange_s_1"]
        exchange=np.interp(values["wind_dir_deg"],np.arange(len(exchanges))*360/len(exchanges),np.asarray(exchanges),period=360)*np.maximum(.05,values["wind_m_s"]/2)
    area=2*area_one
    if indoor:
        sw=np.zeros(n);lw=values["lw_W_m2"]
    else:
        elev,az=solar_position(pd.to_datetime(weather.time_utc,utc=True)+pd.Timedelta(minutes=30),_number(candidate.get("lat"),32),_number(candidate.get("lon"),119))
        altitude=np.deg2rad(elev);azimuth=np.deg2rad(az)
        horizon=np.interp(az,np.arange(len(_horizon(candidate)))*360/len(_horizon(candidate)),_horizon(candidate),period=360)*float(s.get("shade_multiplier",1))
        sunlit=(elev>horizon)&(elev>0)
        dni=np.where(elev>1,values["bhi_W_m2"]/np.maximum(.01745,np.sin(altitude)),0)
        # Both sides of a vertical sheet; normal perpendicular to rack rod axis.
        incidence=np.abs(np.sin(azimuth-axis))*np.maximum(0,np.cos(altitude))
        projected_height=drop*np.abs(np.sin(azimuth-axis))/np.maximum(.01,np.tan(np.maximum(.01,altitude)))
        row_sun_fraction=np.minimum(1.,g["spacing_m"]/np.maximum(g["spacing_m"],projected_height))
        row_sun_fraction=1/g["rows"]+(1-1/g["rows"])*row_sun_fraction
        tree_trans,tree_shadow,leaf_tau=_tree_transmission(candidate,weather,elev,az,params)
        vertical_direct=dni*incidence*sunlit*row_sun_fraction*tree_trans
        # Isotropic diffuse + Lambertian ground reflection on two exposed sides.
        effective_sky=sky-_number(candidate.get("tree_sky_loss"),0.)*(1-leaf_tau)
        diffuse=values["dhi_W_m2"]*effective_sky
        reflected=float(s.get("ground_albedo",.2))*values["ghi_W_m2"]
        sw=f["solar_absorptance"]*area_one*(vertical_direct+diffuse+reflected)*(1-cover+cover*tau)
        sky_fraction=.5*effective_sky*(1-cover)
        lw=sky_fraction*values["lw_W_m2"]+(1-sky_fraction)*5.670374419e-8*(values["t_air_C"]+273.15)**4
    # Wind-driven water flux on vertical sheets plus their finite top edge;
    # canopy removes the protected vertical projection, not ambient humidity.
    incidence_rain=np.minimum(1.,speed*frontal/float(s.get("rain_fall_speed_m_s",5.)))
    rain=values["rain_mm_h"]/3600*(1-cover)*area_one*(incidence_rain+.01)
    forcing=np.column_stack([values["t_air_C"],values["rh_pct"],speed,values["pressure_Pa"],rain,sw,lw,exchange,np.full(n,area)])
    initial=float(design.get("initial_water_ratio",params["initial_water_ratio"][fabric]))*(1+ref)+ref
    vector=np.array([f["specific_heat_J_kgK"],f["emissivity"],*f["hh_des"],
        float(f.get("surface_resistance_s_m",100.)),drop,float(f["saturation_u"]),
        float(s.get("drainage_time_s",120.)),initial,ref,solid,g["area_m2"]*height,
        float(s.get("transfer_multiplier",1.))],dtype=float)
    return forcing,vector,{"nominal_load_kg":capacity,"solid_dry_mass_kg":solid,"reference_u":ref,"geometry":g}


def simulate_case(candidate,design,weather,fabric,params,detailed=False,return_trajectory=False):
    import numpy as np
    import pandas as pd
    from .physicsKernel import integrate
    candidate=dict(candidate);design=dict(design);params=copy.deepcopy(params)
    flow_info=None
    if detailed:
        from .flow import detailed_candidate
        candidate,flow_info=detailed_candidate(candidate,design,weather,params)
        if not flow_info["converged"]:raise ArithmeticError("详细风场未收敛；已保存速度场与迭代日志。")
        params["solver"]["dt_s"]=min(30.,float(params["solver"].get("dt_s",120.)))
    forcing,p,meta=_forcing(candidate,design,weather,fabric,params)
    dt=float(params["solver"].get("dt_s",120.))
    trajectory,balances=integrate(forcing,p,dt)
    tol=float(params["solver"].get("dry_tolerance",.03));threshold=(1+meta["reference_u"])*(1+tol)-1
    def completion(tolerance):
        limit=(1+meta["reference_u"])*(1+tolerance)-1
        found=np.flatnonzero(trajectory[:,1]<=limit)
        if not len(found):return float(len(weather)),True
        k=int(found[0])
        if k==0:return 0.,False
        fraction=(trajectory[k-1,1]-limit)/max(1e-12,trajectory[k-1,1]-trajectory[k,1])
        return float(trajectory[k-1,0]+fraction*(trajectory[k,0]-trajectory[k-1,0])),False
    finish,censored=completion(tol)
    def moisture(hour):return float(np.interp(min(hour,len(weather)),trajectory[:,0],trajectory[:,1]))
    capacity=meta["nominal_load_kg"];mass=meta["solid_dry_mass_kg"]
    result={"Q24_kg":capacity if finish<=24 and not censored else 0.,"P24":int(finish<=24 and not censored),
        "Q8_kg":capacity if finish<=8 and not censored else 0.,"P8":int(finish<=8 and not censored),
        "completion_h":finish,"censored72":bool(censored),"u8":moisture(8),"u24":moisture(24),"u72":moisture(72),
        "residual_u24":max(0.,moisture(24)-meta["reference_u"]),"nominal_load_kg":capacity,
        "dry_at_24":int(moisture(24)<=threshold),"dry_at_72":int(moisture(72)<=threshold),
        "water_balance_error_kg":float(balances[0]*mass),"energy_balance_error_J":float(balances[1]*mass),
        "energy_relative_residual":float(abs(balances[1])/max(1.,balances[2])),
        "max_step_energy_residual_J_kg":float(balances[3]),
        "rain_intercepted_kg":float(balances[4]*mass),"vapor_uptake_kg":float(balances[5]*mass),
        "dew_kg":float(balances[8]*mass),"frost_deposition_kg":float(balances[9]*mass),"sorption_uptake_kg":float(balances[10]*mass),
        "evaporated_kg":float(balances[6]*mass),"drained_kg":float(balances[7]*mass),
        "frozen_hours":float(np.sum(trajectory[:,3]>1e-6)*dt/3600),
        "mean_local_wind_m_s":float(forcing[:,2].mean()),"solar_input_kWh":float(forcing[:,5].sum()*mass/1000),
        "model_kind":"spatial_airflow_coupled" if detailed else "reduced_water_enthalpy",
        "completion_policy":"first crossing, immediate collection; dry_at_24 separately represents uncollected cloth"}
    for tolerance in [.01,.03,.05]:
        t,c=completion(tolerance);suffix=int(tolerance*100)
        result[f"completion_h_tol{suffix}"]=t;result[f"P24_tol{suffix}"]=int(t<=24 and not c)
    if flow_info is not None:result["flow_validation"]=flow_info
    if return_trajectory:
        result["trajectory"]=pd.DataFrame(trajectory,columns=["elapsed_h","water_kg_per_kg_solid","cloth_temperature_C","ice_kg_per_kg_solid",
            "local_vapor_density_kg_m3","vapor_flux_kg_s_per_kg_solid","shortwave_W_per_kg_solid","longwave_W_per_kg_solid",
            "convection_W_per_kg_solid","cumulative_rain_kg_per_kg_solid","cumulative_vapor_uptake_kg_per_kg_solid",
            "cumulative_evaporation_kg_per_kg_solid","cumulative_drainage_kg_per_kg_solid"])
    if result["energy_relative_residual"]>1e-3 or abs(result["water_balance_error_kg"])>1e-6*max(1.,capacity):
        raise ArithmeticError(f"物理收支未收敛：水 {result['water_balance_error_kg']:.3g} kg，能量相对残差 {result['energy_relative_residual']:.3g}")
    return result


def _read_geometry(value):
    from shapely import from_wkb,from_wkt
    if hasattr(value,"geom_type"):return value
    if isinstance(value,(bytes,bytearray,memoryview)):return from_wkb(bytes(value))
    if isinstance(value,str):
        try:return from_wkt(value)
        except Exception:return from_wkb(bytes.fromhex(value))
    raise ValueError("建筑几何列没有可识别的 WKB/WKT。")


def _building_context(buildings):
    import numpy as np
    from shapely import STRtree

    geometry = np.asarray([_read_geometry(g) for g in buildings.geometry],dtype=object)
    heights = buildings.height_m.to_numpy(float)
    valid = np.isfinite(heights) & (heights > 0)
    if len(geometry) and not valid.any():
        raise ValueError("样区建筑没有可用于遮挡的有效高度。")
    labels = {'horizon_deg': heights}
    good = buildings.height_m.where(buildings.height_m > 0).dropna()
    missing = float((buildings.height_m.isna() | (buildings.height_m <= 0)).mean()) if len(buildings) else 0.
    if not valid.all():
        labels['horizon_deg'] = np.where(valid, heights, float(np.median(heights[valid])))
    if missing:
        for q, name in ((.25, 'lower'),(.75, 'upper')):
            values = buildings.height_m.where(buildings.height_m > 0).fillna(float(good.quantile(q))).to_numpy(float)
            finite = np.isfinite(values) & (values > 0)
            if not finite.all():
                values = np.where(finite, values, float(np.median(values[finite])))
            labels[f'horizon_{name}_deg'] = values
    return geometry, STRtree(geometry), labels, missing


def _sector_horizons(x, y, height, geometry, tree, labels, sector_deg=5.):
    import numpy as np
    import shapely

    sectors = int(round(360 / sector_deg))
    coords = [[(x,y),(x+1100*math.sin(math.radians(k*sector_deg)),y+1100*math.cos(math.radians(k*sector_deg)))] for k in range(sectors)]
    rays = shapely.linestrings(coords)
    sector, index = tree.query(rays,predicate='intersects')
    intersections = shapely.intersection(geometry[index],rays[sector])
    distances = np.maximum(.1,shapely.distance(shapely.Point(x,y),intersections))
    result = {}
    for label, tops in labels.items():
        delta = tops[index] - height
        valid = delta > 0
        angles = np.fromiter((math.degrees(math.atan2(d, r)) for d,r in zip(delta[valid],distances[valid])),dtype=float)
        h = np.zeros(sectors)
        np.maximum.at(h,sector[valid],angles)
        result[label] = h
    return result


def horizon_from_buildings(x,y,height,buildings,sector_deg=5.):
    """Exact horizontal ray/polygon intersections, building roofs as opaque tops."""
    geometry, tree, labels, _ = _building_context(buildings)
    return _sector_horizons(x, y, height, geometry, tree, {"horizon_deg": labels["horizon_deg"]},
                            sector_deg)["horizon_deg"]


def tree_horizon_from_raster(x,y,height,path):
    import numpy as np
    import rasterio
    from rasterio.warp import reproject,Resampling
    path=Path(path);key=(str(path),path.stat().st_mtime_ns)
    if key not in _TREE_RASTER_CACHE:
        with rasterio.open(path) as dataset:
            if dataset.crs.to_epsg()!=32650:raise ValueError("树冠高度栅格应由数据整理阶段统一为 EPSG:32650。")
            canopy=dataset.read(1,masked=True)
            worldcover=np.zeros(canopy.shape,dtype=np.uint8)
            wcpath=path.with_name("worldcover.tif")
            if not wcpath.exists():raise FileNotFoundError(f"树冠筛选缺少 {wcpath}")
            with rasterio.open(wcpath) as wc:
                reproject(source=rasterio.band(wc,1),destination=worldcover,src_transform=wc.transform,src_crs=wc.crs,
                          dst_transform=dataset.transform,dst_crs=dataset.crs,resampling=Resampling.nearest)
            rr,cc=np.nonzero((~np.ma.getmaskarray(canopy))&(canopy.filled(-9999)>2)&(worldcover==10))
            xx,yy=rasterio.transform.xy(dataset.transform,rr,cc)
            item={"x":np.asarray(xx),"y":np.asarray(yy),"height":np.asarray(canopy[rr,cc])}
            for season in ["summer","winter"]:
                ndpath=path.with_name(f"ndvi_{season}.tif")
                if ndpath.exists():
                    with rasterio.open(ndpath) as nd:
                        values=np.full(canopy.shape,np.nan,dtype="float32")
                        reproject(source=rasterio.band(nd,1),destination=values,src_transform=nd.transform,src_crs=nd.crs,
                                  dst_transform=dataset.transform,dst_crs=dataset.crs,dst_nodata=np.nan,resampling=Resampling.bilinear)
                        item[f"ndvi_{season}"]=values[rr,cc]
            _TREE_RASTER_CACHE[key]=item
            while len(_TREE_RASTER_CACHE)>4:_TREE_RASTER_CACHE.popitem(last=False)
    item=_TREE_RASTER_CACHE[key]
    dx=item["x"]-x;dy=item["y"]-y;distance=np.hypot(dx,dy)
    keep=(distance>=2)&(distance<=250)&(item["height"]>height)
    azimuth=(np.rad2deg(np.arctan2(dx[keep],dy[keep]))+360)%360
    angle=np.rad2deg(np.arctan2(item["height"][keep]-height,distance[keep]))
    horizon=np.zeros(72);np.maximum.at(horizon,(np.round(azimuth/5).astype(int)%72),angle)
    result={"tree_horizon_deg":json.dumps(horizon.tolist()),"tree_height_cells":int(keep.sum()),"tree_horizon_radius_m":250.}
    for season in ["summer","winter"]:
        key=f"ndvi_{season}"
        if key in item:
            valid=item[key][keep];valid=valid[np.isfinite(valid)&(valid>=-1)&(valid<=1)]
            if len(valid):result[f"tree_ndvi_{season}"]=float(np.median(valid))
    return result


def _patch_geometry(root, patch, group, checkpoint=None):
    import numpy as np
    import pandas as pd

    bpath = root/'clean/spatial/buildings'/f'{patch}.parquet'
    treepath = root/'clean/spatial/patch_rasters'/patch/'canopy.tif'
    geometries, tree, labels, missing = _building_context(pd.read_parquet(bpath, columns=['geometry','height_m']))
    rows = []
    for row in group:
        if checkpoint:
            checkpoint()
        x, y = float(row['x']), float(row['y'])
        horizons = _sector_horizons(x,y,1.3,geometries,tree,labels)
        h = horizons['horizon_deg']
        entry = {'candidate_id':row['candidate_id'],'patch_id':patch,'horizon_deg':json.dumps(h.tolist()),
                 'sky_view_factor':float(np.mean(np.cos(np.deg2rad(h))**2)),'buildings_path':str(bpath),
                 'height_missing_fraction':missing}
        for key in ('horizon_lower_deg','horizon_upper_deg'):
            if key in horizons:entry[key]=json.dumps(horizons[key].tolist())
        if treepath.exists():
            vegetation = tree_horizon_from_raster(x,y,1.3,treepath)
            entry.update(vegetation);th=np.asarray(json.loads(vegetation['tree_horizon_deg']))
            entry['tree_sky_loss']=float(np.mean(np.cos(np.deg2rad(h))**2-np.cos(np.deg2rad(np.maximum(h,th)))**2))
        else:entry['tree_height_data_available']=False
        rows.append(entry)
    return rows


def run_geometry(ctx):
    from concurrent.futures import FIRST_COMPLETED, wait
    import pandas as pd
    from .computePolicy import memory_limited_workers

    root = Path(ctx.out)
    out = root / "physics"
    out.mkdir(exist_ok=True, parents=True)
    candidates = pd.read_parquet(root / "clean/spatial/candidates.parquet",
                                 columns=["patch_id", "candidate_id", "x", "y"])
    groups = [(patch, group.to_dict("records")) for patch, group in candidates.groupby("patch_id", sort=True)]
    workers = memory_limited_workers(len(groups), 768 * 1024**2)
    workers = min(workers, max(1, int(ctx.config.get("workers", workers))))
    patches = {}
    done = 0

    def record(patch, rows):
        nonlocal done
        patches[patch] = rows
        done += len(rows)
        ctx.update(100 * done / len(candidates),
                   f"计算建筑遮挡与天空视域 {done}/{len(candidates)} · {workers} 个片区并行工位")

    if workers == 1:
        for patch, group in groups:
            record(patch, _patch_geometry(root, patch, group, ctx.checkpoint))
    else:
        work = iter(groups)
        with ProcessPoolExecutor(workers, initializer=_initialize_case_worker) as pool:
            pending = {}
            def submit_next():
                job = next(work, None)
                if job is not None:
                    patch, group = job
                    pending[pool.submit(_patch_geometry, root, patch, group)] = patch
            for _ in range(workers):
                submit_next()
            while pending:
                ctx.checkpoint()
                completed, _ = wait(pending, timeout=.4, return_when=FIRST_COMPLETED)
                for future in completed:
                    record(pending.pop(future), future.result())
                    submit_next()
    frame = pd.DataFrame([row for patch, _ in groups for row in patches[patch]])
    target = out / "candidate_geometry.parquet"
    temporary = target.with_suffix(".tmp.parquet")
    frame.to_parquet(temporary, index=False)
    temporary.replace(target)
    ctx.artifact(out/"candidate_geometry.parquet")
    _save_json(out/"model_equations.json",{
        "water":"du/dt=rain+condensation-evaporation-drainage",
        "energy":"dH/dt=absorbed_shortwave+net_longwave+convection-evaporated_vapor_enthalpy+rain_enthalpy-drain_enthalpy",
        "phase":"H=(cp_solid+cp_liquid*u_liquid+cp_ice*u_ice)*T-L_f*u_ice",
        "sorption":"u=phi/(A+B*phi-C*phi^2); positive quadratic inverse gives surface water activity",
        "evaporation":"j=(rho_v_surface-rho_v_air)/(1/k_m+r_material)",
        "forced_convection":"Nu=0.664*Re^0.5*Pr^(1/3), or turbulent flat-plate average above Re=5e5",
        "natural_convection":"Churchill-Chu vertical plate; mixed Nu=(Nu_forced^3+Nu_natural^3)^(1/3)",
        "capacity":"rod_length*cloth_drop*rod_coverage*areal_density*(1+reference_sorption)",
        "completion":"first m <= (1+tolerance)*conditioned_reference, with immediate collection",
        "outputs":"dry_at_24/dry_at_72 retain the alternative no-collection state; all rain and dew traced through 72 h",
        "physical_constants":{"sigma_W_m2K4":5.670374419e-8,"latent_fusion_J_kg":333700.,"vapor_gas_R_J_kgK":461.5},
        "reference_sources":params_sources()})
    ctx.update(100,"候选点 72 方位建筑地平线与物理方程已建立")


def params_sources():return default_params()["sources"]


def _candidates(ctx):
    import pandas as pd
    f=pd.read_parquet(Path(ctx.out)/"clean/spatial/candidates.parquet")
    gpath=Path(ctx.out)/"physics/candidate_geometry.parquet"
    if gpath.exists():
        g=pd.read_parquet(gpath).drop(columns=["patch_id"],errors="ignore")
        f=f.merge(g,on="candidate_id",how="left",validate="one_to_one")
    return f


def load_weather_window(ctx,patch_id,window_id):
    import pandas as pd
    folder=Path(ctx.out)/"clean/weather"
    ipath=folder/"weather_windows.parquet"
    key=(str(ipath),ipath.stat().st_mtime_ns)
    if key not in _WINDOW_INDEX_CACHE:
        _WINDOW_INDEX_CACHE.clear();_WINDOW_INDEX_CACHE[key]=pd.read_parquet(ipath)
    windows=_WINDOW_INDEX_CACHE[key]
    selected=windows[(windows.patch_id.astype(str)==str(patch_id))&(windows.window_id.astype(str)==str(window_id))]
    if len(selected)!=1:raise KeyError(f"找不到唯一气象窗口 {patch_id}/{window_id}")
    start=pd.to_datetime(selected.iloc[0].start_utc,utc=True)
    wpath=folder/f"{patch_id}.parquet";wkey=(str(wpath),wpath.stat().st_mtime_ns)
    if wkey not in _WEATHER_CACHE:
        _WEATHER_CACHE[wkey]=pd.read_parquet(wpath)
        while len(_WEATHER_CACHE)>6:_WEATHER_CACHE.popitem(last=False)
    else:_WEATHER_CACHE.move_to_end(wkey)
    weather=_WEATHER_CACHE[wkey]
    times=pd.to_datetime(weather.time_utc,utc=True)
    out=weather.loc[(times>=start)&(times<start+pd.Timedelta(hours=72))].copy().sort_values("time_utc")
    if len(out)!=72 or not (pd.to_datetime(out.time_utc,utc=True).diff().dropna()==pd.Timedelta(hours=1)).all():
        raise ValueError(f"窗口 {window_id} 不是实际连续的 72 小时")
    years=pd.to_datetime(out.time_utc,utc=True).dt.year
    blocks=years.map(lambda year:"train" if year<=2022 else ("validation" if year==2023 else "test"))
    if blocks.nunique()!=1:raise ValueError(f"气象窗口 {window_id} 跨越训练/验证/测试日期边界。")
    return out.reset_index(drop=True)


def _case_id(spec,params):
    value={"candidate":str(spec["candidate_id"]),"design":spec["design"],"window":str(spec["window_id"]),
           "fabric":spec["fabric"],"parameter_hash":hashlib.sha256(json.dumps(params,sort_keys=True).encode()).hexdigest()[:16]}
    return hashlib.sha256(json.dumps(value,sort_keys=True,default=str).encode()).hexdigest()[:24]


def _solve_cases(jobs, params):
    results=[]
    for idx,row,c,spec,w in jobs:
        row.update(build_case_features(c,spec["design"],w,spec["fabric"]))
        row.update(simulate_case(c,spec["design"],w,spec["fabric"],params))
        results.append((idx,row))
    return results


def _initialize_case_worker():
    # Parallelism is across independent cases. Each child owns one CPU budget slot.
    from threadpoolctl import threadpool_limits
    import numpy
    threadpool_limits(limits=1)


def simulate_batch(ctx,case_specs,append=True):
    import pandas as pd
    from .computePolicy import cpu_threads, memory_limited_workers
    root=Path(ctx.out);out=root/"physics";out.mkdir(parents=True,exist_ok=True)
    batchdir=out/"case_batches";batchdir.mkdir(exist_ok=True)
    params=load_params(root)
    parameter_hash=hashlib.sha256(json.dumps(params,sort_keys=True).encode()).hexdigest()[:20]
    source_files=[root/"clean/spatial/candidates.parquet",root/"physics/candidate_geometry.parquet",root/"clean/weather/weather_windows.parquet"]
    source_files+=list((root/"clean/weather").glob("*.parquet"))
    revision=[(str(p.relative_to(root)),p.stat().st_mtime_ns,p.stat().st_size) for p in sorted(set(source_files)) if p.exists()]
    code_hash=hashlib.sha256(Path(__file__).read_bytes()+Path(__file__).with_name("physicsKernel.py").read_bytes()).hexdigest()
    input_signature=hashlib.sha256(json.dumps([revision,code_hash],sort_keys=True).encode()).hexdigest()[:20]
    candidates=_candidates(ctx).set_index("candidate_id",drop=False)
    windows=pd.read_parquet(root/"clean/weather/weather_windows.parquet").set_index("window_id",drop=False)
    existing=pd.read_parquet(out/"cases.parquet") if append and (out/"cases.parquet").exists() else pd.DataFrame()
    # Recover completed transactional chunks if the process was stopped before consolidation.
    recovery=[pd.read_parquet(p) for p in sorted(batchdir.glob("*.parquet"))] if append else []
    if recovery:existing=pd.concat([existing,*recovery],ignore_index=True).drop_duplicates("case_id")
    if len(existing):
        if "physics_parameter_hash" in existing and "physics_input_signature" in existing:
            existing=existing[(existing.physics_parameter_hash==parameter_hash)&(existing.physics_input_signature==input_signature)]
        else:existing=existing.iloc[:0]
    done=set(existing.case_id) if len(existing) else set()
    rows=[];newframes=[];weathercache={}
    def flush():
        if not rows:return
        f=pd.DataFrame(rows);name=hashlib.sha256("".join(f.case_id).encode()).hexdigest()[:20]
        path=batchdir/f"{name}.parquet";tmp=path.with_suffix(".parquet.tmp")
        f.to_parquet(tmp,index=False);tmp.replace(path);newframes.append(f);rows.clear()
    def prepare(idx,spec):
        ctx.checkpoint()
        cid=hashlib.sha256((_case_id(spec,params)+input_signature).encode()).hexdigest()[:24]
        if cid in done:return None
        c=candidates.loc[spec["candidate_id"]].to_dict();wmeta=windows.loc[spec["window_id"]].to_dict()
        cachekey=(str(c["patch_id"]),str(spec["window_id"]))
        if cachekey not in weathercache:
            if len(weathercache)>144:weathercache.clear()
            weathercache[cachekey]=load_weather_window(ctx,c["patch_id"],spec["window_id"])
        w=weathercache[cachekey]
        row={"case_id":cid,"physics_parameter_hash":parameter_hash,"physics_input_signature":input_signature,"candidate_id":c["candidate_id"],"patch_id":c["patch_id"],"city":c.get("city",""),
             "design_id":spec["design"].get("design_id","custom"),"design_json":json.dumps(spec["design"],sort_keys=True),
             "fabric":spec["fabric"],"window_id":spec["window_id"],"start_utc":wmeta["start_utc"],
             "year":int(wmeta["year"]),"split":wmeta["split"],"season":wmeta.get("season",""),"weather_type":wmeta.get("weather_type","")}
        done.add(cid)
        return idx,row,c,spec,w

    pending=deque()
    total=len(case_specs)
    workers=min(cpu_threads(),max(1,total))
    # Large campaigns amortize Windows worker startup and parallelize the Python
    # feature calculations. Small adaptive batches share the native solver in threads.
    use_processes = total >= workers * 128 and workers > 1
    if use_processes:
        workers = memory_limited_workers(total, 640 * 1024**2)
    group_size = 8 if use_processes else 1
    def collect():
        for idx,row in pending.popleft().result():
            rows.append(row)
            if len(rows)>=64:flush()
            if idx%8==0 or idx==total:
                ctx.update(idx/total*100,f"物理模拟 {idx}/{total} · CPU 并行工位 {workers}")

    if use_processes:
        executor = ProcessPoolExecutor(max_workers=workers, initializer=_initialize_case_worker)
    else:
        executor = ThreadPoolExecutor(max_workers=workers,thread_name_prefix="physics")
    with executor as pool:
        group=[]
        for idx,spec in enumerate(case_specs,1):
            job=prepare(idx,spec)
            if job is not None:
                group.append(job)
            if len(group)==group_size:
                pending.append(pool.submit(_solve_cases, group, params))
                group=[]
                if len(pending)>=workers:
                    collect()
        if group:
            pending.append(pool.submit(_solve_cases, group, params))
        while pending:
            ctx.checkpoint()
            collect()
    flush()
    new=pd.concat(newframes,ignore_index=True) if newframes else pd.DataFrame()
    allrows=pd.concat([existing,new],ignore_index=True).drop_duplicates("case_id") if len(existing) or len(new) else pd.DataFrame()
    if len(allrows):
        tmp=out/"cases.parquet.tmp";allrows.to_parquet(tmp,index=False);tmp.replace(out/"cases.parquet")
        ctx.artifact(out/"cases.parquet")
    return new


def run_initial(ctx):
    import numpy as np
    import pandas as pd
    c=_candidates(ctx);w=pd.read_parquet(Path(ctx.out)/"clean/weather/weather_windows.parquet")
    patches=pd.read_parquet(Path(ctx.out)/"clean/spatial/patches.parquet")
    target=int(ctx.config.get("physics",{}).get("representative_candidates",64))
    if "representative" not in patches:raise ValueError("样区表缺少已分层选择的 representative 标记。")
    reps_patches=patches[patches.representative.astype(bool)]
    if len(reps_patches)!=target:raise ValueError(f"代表样区 {len(reps_patches)} 个，与设定 {target} 不一致。")
    features=[x for x in ["height_mean_500m","building_cover_500m","sky_view_factor","available_area_m2"] if x in c]
    chosen=[]
    for patch in reps_patches.patch_id:
        group=c[c.patch_id==patch]
        if group.empty:raise ValueError(f"代表样区 {patch} 没有实际可行候选点。")
        x=group[features].fillna(group[features].median()).to_numpy(float)
        scale=np.nanstd(x,axis=0);scale[scale<1e-8]=1.
        distance=np.sum(((x-np.nanmedian(x,axis=0))/scale)**2,axis=1)
        chosen.append(group.iloc[int(np.argmin(distance))])
    reps=pd.DataFrame(chosen)
    specs=[]
    for row in reps.to_dict("records"):
        windows=w[w.patch_id==row["patch_id"]].sort_values(["year","window_id"])
        if len(windows)<36:raise ValueError(f"样区 {row['patch_id']} 只有 {len(windows)} 个真实气象窗口，未达到36。")
        # Prep has stratified by actual season/weather/split. Take its sequence as designed.
        windows=windows.iloc[:36]
        for design in default_designs():
            for window in windows.window_id:
                for fabric in ["cotton","cotton_blend"]:
                    specs.append({"candidate_id":row["candidate_id"],"design":design,"window_id":window,"fabric":fabric})
    (Path(ctx.out)/"physics").mkdir(exist_ok=True)
    reps.drop(columns=["geometry"],errors="ignore").to_parquet(Path(ctx.out)/"physics/representative_candidates.parquet",index=False)
    _save_json(Path(ctx.out)/"physics/initial_design.json",{"representatives":len(reps),"designs":default_designs(),
               "windows_per_candidate":36,"fabrics":["cotton","cotton_blend"],"requested_cases":len(specs)})
    simulate_batch(ctx,specs,append=True)
    ctx.update(100,f"初始实验设计的 {len(specs)} 项物理算例完成")


def run_detailed_validation(ctx):
    from .flow import run_detailed_validation as implementation
    return implementation(ctx)


def register_steps():
    return [
        dict(id="materials",title="材料称量数据与物理参数校准",phase=1,handler=run_materials,depends=["prep_inventory"],outputs=["physics/material_parameters.json","physics/cloth_measured_points.parquet","physics/jstage_independent_validation.csv"]),
        dict(id="physics_geometry",title="建筑遮挡、天空视域与挂架几何",phase=2,handler=run_geometry,depends=["prep_samples"],outputs=["physics/candidate_geometry.parquet","physics/model_equations.json"]),
        dict(id="physics_initial",title="27,648 项初始热湿耦合物理模拟",phase=2,handler=run_initial,depends=["prep_weather","prep_observations","materials","physics_geometry"],outputs=["physics/cases.parquet","physics/initial_design.json"]),
        dict(id="physics_detailed",title="空间风场、网格与时间步收敛验证",phase=2,handler=run_detailed_validation,depends=["physics_initial"],outputs=["physics/detailed_validation.parquet","physics/detailed_summary.json"]),
    ]
