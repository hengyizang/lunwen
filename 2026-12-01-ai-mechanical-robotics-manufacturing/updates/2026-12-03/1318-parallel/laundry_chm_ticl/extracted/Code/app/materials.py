"""Traceable textile properties and parsing of the downloaded public experiments.

All masses in the solver are per kg oven-dry solid.  The reporting reference is
20 deg C / 65% RH conditioned cloth; these are deliberately different quantities.
Imports of scientific packages are deferred until a worker starts.
"""
from __future__ import annotations
import copy
import io
import json
import math
import re
import zipfile
from pathlib import Path


SOURCES = {
    "sorption": {"url": "https://lucris.lub.lu.se/ws/files/4748178/546684.pdf",
                 "title": "Svennberg (2006), Moisture buffering in the indoor environment, Paper IV",
                 "locator": "PDF p.123 Eq.(1); p.138 Table II; p.139 Table III"},
    "cloths": {"url": "https://data.mendeley.com/datasets/5nbpnt3wdd/1",
               "doi": "10.17632/5nbpnt3wdd.1", "paper_doi": "10.1016/j.foodcont.2022.109195",
               "locator": "MoretroClothsrawdata.xlsx: Figure 1 raw data / Raw data figure 2"},
    "room": {"url": "https://www.jstage.jst.go.jp/article/shasetaikai/2024.06/0/2024.06_113/_pdf/-char/ja",
             "title": "Sato et al. (2024), Study on Air-Sharing System Effect in Home, Part 2",
             "locator": "PDF p.1 reference mass; p.2 Tables 2–5; p.3–4 mass-balance equations"},
    "dryness_definition": {"url":"https://www.cbl.or.jp/wp-content/uploads/certification/H01_BLT_HSB-b-7.pdf",
        "locator":"BLT HS/B-b-702, PDF p.10: dewatering W3/W1; drying progress R=(W1-W2)/(W1-W3)",
        "conversion":"R=97% means excess water=0.03*(initial-reference), distinct from study m<=1.03*m_ref"},
    "washer": {"url": "https://zenodo.org/records/19666168",
               "doi": "10.1038/s41597-026-07361-6",
               "locator": "general.zip: aggregated_data.csv, actual_weight and post_cycle_weight"},
    "convection": {"url": "https://handbook.ashrae.org/Handbooks/F21/SI/F21_Ch04/F21_Ch04_si.aspx",
                   "locator": "Heat transfer, flat-plate forced convection Table 8; vertical-plate natural convection"},
    "psychrometrics": {"url": "https://bigladdersoftware.com/epx/docs/24-2/engineering-reference/psychrometric-services.html",
                       "locator": "ASHRAE saturation-vapor-pressure equations, SI"},
}


def default_params():
    # Cotton = measured sample 5; blend = measured sample 7.  Source has a
    # 58/42 vs 59/41 composition discrepancy between Tables II and III; retain it.
    return {
        "schema_version": 2,
        "reference": {"temperature_C": 20.0, "rh_fraction": 0.65,
                      "mass_definition": "conditioned mass = oven-dry solid * (1+HH_desorption(0.65))"},
        "fabrics": {
            "cotton": {"areal_density_kg_m2": 0.00025 * 672,
                       "thickness_m": 0.00025, "density_kg_m3": 672,
                       "hh_abs": [2.53,22.5,19.7], "hh_des": [3.04,13.4,10.9],
                       "specific_heat_J_kgK": 1300.0, "solar_absorptance": 0.55,
                       "emissivity": 0.95, "saturation_u": 2.0,
                       "surface_resistance_s_m": 100.0, "source_sample": 5},
            "cotton_blend": {"areal_density_kg_m2": 0.00025 * 565,
                             "thickness_m": 0.00025, "density_kg_m3": 565,
                             "hh_abs": [4.69,44.1,41.6], "hh_des": [4.73,27.6,24.3],
                             "specific_heat_J_kgK": 1250.0, "solar_absorptance": 0.55,
                             "emissivity": 0.95, "saturation_u": 1.8,
                             "surface_resistance_s_m": 100.0, "source_sample": 7,
                             "composition_note": "Table II 58% cotton/42% polyester; Table III 59%/41%"},
        },
        "initial_water_ratio": {"cotton": 0.65, "cotton_blend": 0.65},
        "initial_ratio_definition": "water relative to conditioned dry mass; replaced by D12 washer median",
        "solver": {"dt_s":120.0, "dry_tolerance":0.03, "wind_multiplier":1.0,
                   "transfer_multiplier":1.0, "shade_multiplier":1.0,
                   "leaf_on_transmittance":.15,"leaf_off_transmittance":.65,"unobserved_canopy_transmittance":.4,"ground_albedo":0.2, "roughness_m":0.1, "cloth_drag_coefficient":1.2,
                   "rain_fall_speed_m_s":5.0, "drainage_time_s":120.0,
                   "turbulent_exchange_m2_s":0.015, "thermal_mix_rate_s":0.01},
        "assumption_parameters": ["specific_heat_J_kgK", "solar_absorptance", "emissivity",
                                  "surface_resistance_s_m", "roughness_m", "cloth_drag_coefficient",
                                  "rain_fall_speed_m_s", "turbulent_exchange_m2_s", "leaf_on_transmittance", "leaf_off_transmittance"],
        "sources": copy.deepcopy(SOURCES),
    }


def hh_moisture(phi, coefficients):
    """Hailwood-Horrobin u=phi/(A+B*phi-C*phi**2), kg/kg dry solid."""
    p=max(0.0,min(0.995,float(phi)))
    a,b,c=coefficients
    return p / max(1e-12,a+b*p-c*p*p)


def load_params(out):
    path=Path(out)/"physics"/"material_parameters.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default_params()


def _save_json(path, value):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix(path.suffix+".tmp")
    tmp.write_text(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False),encoding="utf-8")
    tmp.replace(path)


def _measurement(value):
    if isinstance(value,(int,float)):return float(value)
    if isinstance(value,str):
        text=value.strip().replace("\u00a0","").replace(" ","")
        if re.fullmatch(r"[-+]?\d+(?:[,.]\d+)?",text):return float(text.replace(",","."))
    return None


def parse_mendeley(path):
    """Read measured cells, never interpolate an alleged measured time series."""
    import pandas as pd
    import openpyxl
    w=openpyxl.load_workbook(path,read_only=True,data_only=True)
    records=[]
    s=w["Figure 1 raw data"]
    for rowno,row in enumerate(s.iter_rows(min_row=3,values_only=True),3):
        if not isinstance(row[0],(int,float)) or not isinstance(row[1],str): continue
        for rep,cols in [(1,(3,4,5,6)),(2,(7,8,9,10))]:
            values=[_measurement(row[i]) for i in cols]
            if not all(isinstance(x,(int,float)) for x in values) or values[-1]<=0: continue
            wet,a,b,dry=values
            for t,mass in [(0,wet),(4.5,a),(24,b)]:
                records.append(dict(dataset="Mendeley",experiment="figure1",sample_id=int(row[0]),
                    material=row[1],replicate=rep,arrangement="unfolded",time_h=t,mass_g=mass,
                    reference_mass_g=dry,initial_mass_g=wet,water_above_reference_g=mass-dry,
                    moisture_ratio=(mass-dry)/(wet-dry) if wet>dry else None,
                    role="calibration" if rep==1 else "independent_repeat",
                    source_sheet=s.title,source_row=rowno,
                    mass_source_cell=f"{openpyxl.utils.get_column_letter(cols[[0,4.5,24].index(t)]+1)}{rowno}",
                    reference_source_cell=f"{openpyxl.utils.get_column_letter(cols[-1]+1)}{rowno}"))
    s=w["Raw data figure 2"];rep=1
    for rowno,row in enumerate(s.iter_rows(values_only=True),1):
        if isinstance(row[0],str):
            match=re.search(r"Experiment\s*(\d+)",row[0],re.I)
            if match:rep=int(match.group(1))
        if not isinstance(row[0],(int,float)) or not isinstance(row[1],str):continue
        for arrangement,cols in [("crumpled",(3,4,5,6)),("double",(7,8,9,10)),("unfolded",(11,12,13,14))]:
            values=[_measurement(row[i]) for i in cols]
            if not all(isinstance(x,(int,float)) for x in values) or values[-1]<=0:continue
            wet,a,b,dry=values
            for t,mass in [(0,wet),(4.5,a),(24,b)]:
                records.append(dict(dataset="Mendeley",experiment="figure2",sample_id=int(row[0]),
                    material=row[1],replicate=rep,arrangement=arrangement,time_h=t,mass_g=mass,
                    reference_mass_g=dry,initial_mass_g=wet,water_above_reference_g=mass-dry,
                    moisture_ratio=(mass-dry)/(wet-dry) if wet>dry else None,
                    role="geometry_calibration" if rep==1 else "geometry_independent_repeat",
                    source_sheet=s.title,source_row=rowno,
                    mass_source_cell=f"{openpyxl.utils.get_column_letter(cols[[0,4.5,24].index(t)]+1)}{rowno}",
                    reference_source_cell=f"{openpyxl.utils.get_column_letter(cols[-1]+1)}{rowno}"))
    w.close()
    if not records:raise ValueError("D13 Excel 没有读到原始称量值。")
    return pd.DataFrame(records)


def parse_larco(path):
    """Use aggregate metadata only, avoiding 188 MB of 1-Hz sensor expansion."""
    import pandas as pd
    with zipfile.ZipFile(path) as z:
        names=[n for n in z.namelist() if Path(n).name.lower() in ("general_data.csv","aggregated_data.csv")]
        if not names: names=[n for n in z.namelist() if n.lower().endswith(".csv") and any(k in n.lower() for k in ("general_data","aggregated_data"))]
        frames=[]
        for name in names:
            b=z.read(name)
            try: f=pd.read_csv(io.BytesIO(b),sep=None,engine="python")
            except (UnicodeError,pd.errors.ParserError): f=pd.read_csv(io.BytesIO(b),sep=";",encoding="latin1")
            normalized={c:str(c).strip().lower().replace(" ","_") for c in f.columns};f=f.rename(columns=normalized)
            if not {"actual_weight","post_cycle_weight"}.issubset(f):continue
            f["source_archive_member"]=name;frames.append(f)
    if not frames:raise ValueError("D12 general.zip 中没有找到含 actual_weight 和 post_cycle_weight 的汇总表。")
    f=pd.concat(frames,ignore_index=True)
    before=pd.to_numeric(f["actual_weight"],errors="coerce")
    after=pd.to_numeric(f["post_cycle_weight"],errors="coerce")
    textcols=[c for c in f.columns if any(k in c for k in ["type","appliance","machine","program","file","path"])]
    labels=f[textcols].fillna("").astype(str).agg(" ".join,axis=1).str.lower() if textcols else pd.Series("",index=f.index)
    # Positive retained water is necessary but not alone a washer classifier.
    washer=labels.str.contains(r"wash|washing|lavar|lavadora|wm[_ /-]",regex=True)
    if "type" in f:washer=washer|f["type"].astype(str).str.strip().str.lower().eq("wm")
    dryer=labels.str.contains(r"tumble|dryer|drying|secadora",regex=True)
    if "type" in f:dryer=dryer|f["type"].astype(str).str.strip().str.lower().isin(["dm","dr"])
    if not washer.any():
        raise ValueError("D12 型号/路径未识别到 washing/washer/WM，已停止而不把烘干机样本当作脱水样本。")
    f["water_to_reference_ratio"]=(after-before)/before
    f["usable_for_initial_water"]=washer & ~dryer & (before>0) & (after>=before) & f["water_to_reference_ratio"].between(0.01,3)
    f["selection_reason"]="selected: washer with valid retained-water ratio"
    f.loc[~washer,"selection_reason"]="not identified as washing-machine cycle"
    f.loc[dryer,"selection_reason"]="dryer cycle"
    f.loc[washer & ~dryer & (before.isna() | after.isna()),"selection_reason"]="missing mass measurement"
    f.loc[washer & ~dryer & (before<=0),"selection_reason"]="nonpositive reference mass"
    f.loc[washer & ~dryer & (after<before),"selection_reason"]="post-cycle mass below reference"
    f.loc[washer & ~dryer & (before>0) & (after>=before) & ~f.water_to_reference_ratio.between(.01,3),"selection_reason"]="retained-water ratio outside analysis range"
    return f


def jstage_observations():
    import pandas as pd
    raw=[(1,1,403,20.7,42.2,6.5),(1,0,612,18.7,48.1,6.6),
         (2,1,297,17.8,34.0,4.4),(2,0,511,15.8,35.2,4.1),
         (3,1,660,19.5,55.8,7.9),(3,0,948,18.5,57.7,7.7),
         (4,1,331,18.4,46.2,6.1),(4,0,580,17.7,50.6,6.5),
         (5,1,527,21.6,54.7,8.8),(5,0,678,21.1,56.6,8.9)]
    f=pd.DataFrame(raw,columns=["condition","air_sharing","dry_minutes","t_air_C","rh_pct","humidity_g_kg"])
    f["role"]=f.condition.map(lambda i:"calibration" if i<=3 else "independent_condition")
    f["source"]="J-STAGE 2024 PDF p.2 Table 4"
    f["reference_dry_kg"]=2.01;f["dryness_percent"]=97
    f["initial_water_ratio_nominal"]=1/.65-1
    return f


def digitize_jstage_figure3(path,output_dir):
    """Digitize the embedded original plot; retain pixel coordinates and precision.

    The paper's image has x=53..423 for 0..12 h, y=259..51 for 0..4 kg.
    This is an explicitly labelled plot digitization, not the authors' 1-min data.
    """
    import numpy as np
    import pandas as pd
    import pypdf
    images=pypdf.PdfReader(path).pages[2].images
    choices=[]
    for item in images:
        image=item.image.convert("RGB");a=np.asarray(image)
        score=int(((a[:,:,0]>220)&(a[:,:,1]>160)&(a[:,:,2]<80)).sum())
        if score>100:choices.append((score,image))
    if not choices:raise ValueError("J-STAGE PDF第3页没有识别到Figure3原始称量图。")
    _,plot=max(choices,key=lambda x:x[0])
    if abs(plot.width-493)>2 or abs(plot.height-318)>3:raise ValueError("Figure3像素坐标与已核原文版本不符。")
    output_dir=Path(output_dir);output_dir.mkdir(parents=True,exist_ok=True)
    plot.save(output_dir/"jstage_figure3_original.png")
    rgb=np.asarray(plot);rows=[]
    for x in range(55,423,5):
        dark=np.all(rgb[55:180,x,:]<70,axis=1)
        yy=np.flatnonzero(dark)+55
        if not len(yy):continue
        groups=np.split(yy,np.flatnonzero(np.diff(yy)>1)+1)
        groups=[g for g in groups if len(g)>=1]
        lower=groups[-1]
        def add(group,mode):
            y=float(np.mean(group))
            rows.append({"condition":1,"air_sharing":mode,"elapsed_h":(x-53)*12/370,
                "mass_kg":(259-y)*4/208,"source_pixel_x":x,"source_pixel_y":y,
                "source_page":3,"source_figure":3,"data_kind":"digitized original raster plot",
                "mass_resolution_kg_per_pixel":4/208,"time_resolution_h_per_pixel":12/370,
                "role":"curve check within endpoint-calibration condition; not independent validation"})
        add(lower,1)
        if len(groups)>1 and float(np.mean(lower)-np.mean(groups[0]))>=3:add(groups[0],0)
    result=pd.DataFrame(rows)
    if len(result)<50:raise ValueError("Figure3有效数字化曲线点不足。")
    result.to_csv(output_dir/"jstage_figure3_digitized.csv",index=False,encoding="utf-8-sig")
    return result


def run_materials(ctx):
    import numpy as np
    import pandas as pd
    from scipy.optimize import least_squares
    out=Path(ctx.out)/"physics";out.mkdir(parents=True,exist_ok=True)
    params=default_params()
    settings=ctx.config.get("physics",{})
    if "dt_seconds" in settings:
        value=float(settings["dt_seconds"])
        if not 1<=value<=600 or abs(3600/value-round(3600/value))>1e-8:raise ValueError("physics.dt_seconds 须为可整除3600的1–600秒。")
        params["solver"]["dt_s"]=value
    if "dry_tolerance" in settings:
        value=float(settings["dry_tolerance"])
        if not .001<=value<=.1:raise ValueError("physics.dry_tolerance 须在0.001–0.1之间。")
        params["solver"]["dry_tolerance"]=value
    params["detailed"]={"max_flow_steps":int(settings.get("max_flow_steps",1500)),"dx_m":float(settings.get("detailed_dx_m",2.))}
    ctx.update(2,"读取 D12 脱水后质量与 D13 原始称量表")
    larco=parse_larco(Path(ctx.root)/"raw/D12_LARCO/general.zip")
    larco.to_parquet(out/"washer_initial_water.parquet",index=False)
    ratios=larco.loc[larco.usable_for_initial_water,"water_to_reference_ratio"].to_numpy(float)
    if len(ratios)<5:raise ValueError(f"D12 有效洗衣脱水质量样本只有 {len(ratios)} 条，不能估计初始化分布。")
    quantiles={str(q):float(np.quantile(ratios,q)) for q in [0.05,0.25,0.5,0.75,0.95]}
    params["initial_water_ratio"]={"cotton":quantiles["0.5"],"cotton_blend":quantiles["0.5"]}
    params["initial_water_distribution"]={"n":len(ratios),"quantiles":quantiles,
        "grouping":"pooled measured washer loads; fibre-specific masses absent in aggregate metadata"}
    ctx.checkpoint()
    measured=parse_mendeley(Path(ctx.root)/"raw/D13_Textile/MoretroClothsrawdata.xlsx")
    measured.to_parquet(out/"cloth_measured_points.parquet",index=False)
    soaked=measured[(measured.experiment=="figure1")&(measured.material.str.lower()=="cotton")&(measured.time_h==0)]
    if len(soaked):
        reference=hh_moisture(.65,params["fabrics"]["cotton"]["hh_des"])
        saturation=((soaked.initial_mass_g-soaked.reference_mass_g)/soaked.reference_mass_g*(1+reference)+reference)
        params["fabrics"]["cotton"]["saturation_u"]=float(saturation.median())
        params["saturation_calibration"]={"cotton_median_kg_kg_solid":float(saturation.median()),
            "source":"Mendeley Figure 1 measured water after 1-min immersion and 30-s draining, cotton samples",
            "n":len(saturation),"quantiles":{str(q):float(saturation.quantile(q)) for q in [.1,.5,.9]},
            "cotton_blend":"scenario parameter; public workbook has no directly matching cotton/polyester sample"}
    # A normalized Page curve is a separate experiment benchmark: it does not
    # substitute fabricated laboratory humidity for the missing measurement.
    benchmark=[];fits=[]
    for arrangement in ["unfolded","double","crumpled"]:
        subset=measured[(measured.material.str.lower()=="cotton") & (measured.arrangement==arrangement) & (measured.time_h>0)]
        train=subset[subset.replicate==1]
        if train.empty:continue
        fit=least_squares(lambda z:np.exp(-np.exp(z[0])*train.time_h.to_numpy()**np.exp(z[1]))-train.moisture_ratio.to_numpy(),
                          np.log([.12,1.0]),bounds=(np.log([1e-5,.3]),np.log([2.,3.])))
        k,n=np.exp(fit.x);fits.append({"arrangement":arrangement,"k_h_minus_n":float(k),"n":float(n),"train_n":len(train)})
        for row in subset.to_dict("records"):
            row["predicted_moisture_ratio"]=float(math.exp(-k*row["time_h"]**n));row["residual"]=row["predicted_moisture_ratio"]-row["moisture_ratio"]
            benchmark.append(row)
    pd.DataFrame(benchmark).to_parquet(out/"cloth_repeat_validation.parquet",index=False)
    params["normalized_curve_benchmark"]={"fits":fits,"equation":"MR=exp(-k*t^n)",
        "use":"repeat/arrangement benchmark only; not an outdoor boundary-condition calibration",
        "measured_boundary":"20±1 degC in paper section 2.3; RH and local velocity not reported for this test"}
    ctx.update(35,"校准室内称量基准；保留条件 4、5 作独立验证")
    obs=jstage_observations()
    curves=digitize_jstage_figure3(Path(ctx.root)/"raw/D13_Textile/JSTAGE_2024_Drying_Clothes.pdf",out/"source_evidence")
    # The stated dewatering degree is approximate. Figure 3 provides the actual
    # condition-1 initial level, so prefer its digitized measured mass for that case.
    initial_mass=float(curves[curves.elapsed_h<.4].mass_kg.max())
    obs["initial_water_ratio"]=obs.initial_water_ratio_nominal
    obs.loc[obs.condition==1,"initial_water_ratio"]=initial_mass/2.01-1
    obs["endpoint_tolerance_above_reference"]=(1-obs.dryness_percent/100)*obs.initial_water_ratio
    obs.to_csv(out/"jstage_table4_observations.csv",index=False,encoding="utf-8-sig")
    # Coupled solver calibration is delayed-imported to avoid circular initialization.
    from .physics import simulate_case
    candidate={"candidate_id":"benchmark","lat":35.,"lon":139.,"available_area_m2":4.,"sky_view_factor":0.0,"wind_factor":1.0}
    design={"design_id":"indoor_benchmark","footprint_m2":4.,"spacing_m":.5,"orientation_deg":0.,
            "canopy_cover":0.,"solar_transmittance":1.,"side_openness":1.,"height_m":1.8,
            "cloth_drop_m":1.,"rod_coverage":.8,"nominal_load_kg":2.01,"indoor":True}
    times=pd.date_range("2024-01-01",periods=72,freq="h",tz="UTC")
    train=obs[obs.role=="calibration"]
    def predict(z, rows, return_trajectories=False):
        p=copy.deepcopy(params);p["solver"]["dt_s"]=120.
        p["fabrics"]["cotton"]["surface_resistance_s_m"]=float(math.exp(z[0]))
        values=[];trajectories={}
        for row in rows.itertuples():
            p["solver"]["dry_tolerance"]=float(row.endpoint_tolerance_above_reference)
            p["initial_water_ratio"]={"cotton":float(row.initial_water_ratio),"cotton_blend":float(row.initial_water_ratio)}
            speed=float(math.exp(z[1+int(row.air_sharing)]))
            w=pd.DataFrame({"time_utc":times,"t_air_C":row.t_air_C,"rh_pct":row.rh_pct,
                "wind_m_s":speed,"wind_dir_deg":0.,"pressure_Pa":101325.,"rain_mm_h":0.,
                "ghi_W_m2":0.,"bhi_W_m2":0.,"dhi_W_m2":0.,"lw_W_m2":5.670374419e-8*(row.t_air_C+273.15)**4})
            result=simulate_case(candidate,design,w,"cotton",p,return_trajectory=return_trajectories)
            if return_trajectories:trajectories[int(row.air_sharing)]=result["trajectory"]
            values.append(result["completion_h"]*60.)
        return (np.asarray(values),trajectories) if return_trajectories else np.asarray(values)
    # Finite-difference steps exceed the integration clock, so the endpoint objective
    # has useful gradients; final solver interpolates the threshold crossing.
    result=least_squares(lambda z:(predict(z,train)-train.dry_minutes.to_numpy())/600.,
        np.log([100.,.1,.3]),bounds=(np.log([1.,.005,.005]),np.log([30000.,3.,3.])),
        diff_step=.015,max_nfev=55)
    obs["predicted_minutes"]=predict(result.x,obs)
    obs["residual_minutes"]=obs.predicted_minutes-obs.dry_minutes
    obs.to_csv(out/"jstage_independent_validation.csv",index=False,encoding="utf-8-sig")
    _,curve_predictions=predict(result.x,obs[obs.condition==1],True)
    curve_check=curves.copy();curve_check["predicted_mass_kg"]=np.nan
    solid_reference=2.01/(1+hh_moisture(.65,params["fabrics"]["cotton"]["hh_des"]))
    for mode,traj in curve_predictions.items():
        mask=curve_check.air_sharing==mode
        curve_check.loc[mask,"predicted_mass_kg"]=solid_reference*(1+np.interp(curve_check.loc[mask,"elapsed_h"],traj.elapsed_h,traj.water_kg_per_kg_solid))
    curve_check["mass_residual_kg"]=curve_check.predicted_mass_kg-curve_check.mass_kg
    curve_check.to_csv(out/"jstage_curve_check.csv",index=False,encoding="utf-8-sig")
    resistance,v0,v1=np.exp(result.x)
    # Same material resistance transfers; the fitted room air speeds do not.
    for f in params["fabrics"].values():f["surface_resistance_s_m"]=float(resistance)
    params["physical_calibration"]={"method":"bounded nonlinear least squares, transient water/enthalpy solver",
        "parameters":{"surface_resistance_s_m":float(resistance),"room_speed_without_m_s":float(v0),"room_speed_with_m_s":float(v1)},
        "figure3_curve_RMSE_kg":float(np.sqrt(np.mean(curve_check.mass_residual_kg**2))),
        "figure3_curve_role":"shape check on condition1 already used in calibration, pixel-digitalization resolution 0.01923 kg",
        "training_conditions":[1,2,3],"independent_conditions":[4,5],"optimizer_success":bool(result.success),
        "material_representation":"cotton equivalent for 2.01 kg mixed garments; room velocities are fitted nuisance parameters",
        "endpoint_definition":"BLT R=(m_initial-m)/(m_initial-m_ref)=0.97; converted individually to m/m_ref tolerance",
        "train_MAE_minutes":float(obs.loc[obs.role=="calibration","residual_minutes"].abs().mean()),
        "independent_MAE_minutes":float(obs.loc[obs.role=="independent_condition","residual_minutes"].abs().mean())}
    # Preserve page-level provenance from the actual local PDFs.
    import pypdf
    evidence=out/"source_evidence";evidence.mkdir(exist_ok=True)
    for filename,pages in [("Svennberg_2006_Moisture_Buffering.pdf",[122,137,138]),("JSTAGE_2024_Drying_Clothes.pdf",[0,1])]:
        reader=pypdf.PdfReader(Path(ctx.root)/"raw/D13_Textile"/filename)
        for page in pages:
            text=reader.pages[page].extract_text(extraction_mode="layout")
            (evidence/f"{Path(filename).stem}_page{page+1}.txt").write_text(text,encoding="utf-8")
    _save_json(out/"material_parameters.json",params)
    for path in out.glob("*.*"):ctx.artifact(path)
    ctx.update(100,f"材料参数与基准验证已保存；脱水质量样本 {len(ratios)} 条，称量点 {len(measured)} 个")

