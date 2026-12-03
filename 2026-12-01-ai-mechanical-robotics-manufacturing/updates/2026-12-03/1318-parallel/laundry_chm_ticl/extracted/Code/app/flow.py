"""CPU 3-D voxel airflow with a staggered-grid pressure projection.

This is a local finite-volume numerical model with explicit effective viscosity,
not an OpenFOAM invocation or a wind-tunnel dataset.  All convergence measures
and mesh sensitivity values are retained.  Pressure and velocity operators use
the same face connectivity, giving an independently checkable mass residual.
"""
from __future__ import annotations
import hashlib
import json
import math
from pathlib import Path
from functools import lru_cache
from concurrent.futures import ThreadPoolExecutor
from .computePolicy import cpu_threads, memory_limited_workers

E9_WORKER = False
USE_CUDSS = False


def _face_masks(solid):
    import numpy as np
    fluid=~solid;nx,ny,nz=solid.shape
    u=np.zeros((nx+1,ny,nz),bool);v=np.zeros((nx,ny+1,nz),bool);w=np.zeros((nx,ny,nz+1),bool)
    u[1:-1]=fluid[:-1]&fluid[1:];u[0]=fluid[0];u[-1]=fluid[-1]
    v[:,1:-1]=fluid[:,:-1]&fluid[:,1:]
    w[:,:,1:-1]=fluid[:,:,:-1]&fluid[:,:,1:]
    return u,v,w


def _pressure_system(solid,dx):
    import numpy as np
    from scipy.sparse import coo_matrix
    from scipy.sparse.linalg import factorized
    from scipy.ndimage import label
    fluid=~solid
    # Remove sealed air pockets: they have no pressure reference and no inlet.
    labels,n=label(fluid)
    connected=np.unique(labels[-1]);connected=connected[connected>0]
    fluid=np.isin(labels,connected);solid=~fluid
    index=np.full(solid.shape,-1,dtype=int);index[fluid]=np.arange(fluid.sum())
    rows=[];cols=[];values=[];diag=np.zeros(fluid.sum())
    for axis in range(3):
        a=[slice(None)]*3;b=[slice(None)]*3;a[axis]=slice(None,-1);b[axis]=slice(1,None)
        i=index[tuple(a)];j=index[tuple(b)];ok=(i>=0)&(j>=0)
        ii=i[ok];jj=j[ok]
        rows.extend(ii.tolist());cols.extend(jj.tolist());values.extend((-np.ones(len(ii))/dx**2).tolist())
        rows.extend(jj.tolist());cols.extend(ii.tolist());values.extend((-np.ones(len(ii))/dx**2).tolist())
        np.add.at(diag,ii,1/dx**2);np.add.at(diag,jj,1/dx**2)
    outlet=index[-1];ids=outlet[outlet>=0];np.add.at(diag,ids,2/dx**2)
    rows.extend(np.arange(len(diag)).tolist());cols.extend(np.arange(len(diag)).tolist());values.extend(diag.tolist())
    matrix=coo_matrix((values,(rows,cols)),shape=(len(diag),len(diag))).tocsc()
    if not len(diag):raise ValueError("风场体素中没有连通至出口的流体单元。")
    if len(diag)<=40000:
        if E9_WORKER:
            from .e9CpuPressure import pressure_solver
            def cpu_solver(system):
                return pressure_solver(system, factorized)
            if USE_CUDSS:
                from .cudss import pressure_solver as gpu_solver
                solve = gpu_solver(matrix, cpu_solver)
            else:
                solve = cpu_solver(matrix)
        else:
            solve=factorized(matrix)
    else:
        from scipy.sparse.linalg import cg,LinearOperator
        operator=matrix.tocsr()
        try:
            import pyamg
            multilevel=pyamg.smoothed_aggregation_solver(operator,symmetry="symmetric")
            preconditioner=multilevel.aspreconditioner(cycle="V")
        except ImportError:
            inverse_diagonal=1/diag
            preconditioner=LinearOperator(operator.shape,matvec=lambda x:inverse_diagonal*x)
        previous=np.zeros(len(diag))
        def solve(rhs):
            nonlocal previous
            answer,status=cg(operator,rhs,x0=previous,M=preconditioner,rtol=1e-10,atol=1e-12,maxiter=1200)
            if status!=0:raise ArithmeticError(f"压力Poisson迭代未收敛，info={status}")
            previous=answer
            return answer
    return solid,index,solve


def _cell_to_face(a,axis):
    import numpy as np
    pads=[(0,0)]*3;pads[axis]=(1,1)
    padded=np.pad(a,pads,mode="edge")
    left=[slice(None)]*3;right=[slice(None)]*3
    left[axis]=slice(None,-1);right[axis]=slice(1,None)
    return .5*(padded[tuple(left)]+padded[tuple(right)])


def _transport(field,advector,dx,nu,component):
    import numpy as np
    result=np.zeros_like(field)
    for axis in range(3):
        pad=[(0,0)]*3;pad[axis]=(1,1)
        g=np.pad(field,pad,mode="edge")
        if axis==2 and component!=2:g[:,:,0]=-field[:,:,0]
        before=[slice(None)]*3;after=[slice(None)]*3
        before[axis]=slice(None,-2);after[axis]=slice(2,None)
        low=g[tuple(before)];high=g[tuple(after)]
        gradient=np.where(advector[axis]>=0,(field-low)/dx,(high-field)/dx)
        result-=advector[axis]*gradient
        result+=nu*(high-2*field+low)/dx**2
    return result


def solve_airflow(solid,dx,reference_wind=2.,max_steps=1500,tolerance=.002,checkpoint=None,drag_coefficient=None):
    """Projection of finite-volume momentum; inlet x-min, p=0 x-max.

    u/v/w are staggered face velocities. Sides/top are slip boundaries,
    ground and solid normal faces are zero; obstacle tangential momentum is
    damped by the voxel viscosity stencil. The eddy viscosity is an explicit
    constant mixing-length closure, reported in every result.
    """
    import numpy as np
    solid,index,solve=_pressure_system(solid.copy(),dx)
    if USE_CUDSS and hasattr(solve, "on_device"):
        device_flow = solve.on_device(solid, index, dx, reference_wind, max_steps, tolerance,
                                      checkpoint, drag_coefficient)
        if device_flow is not None:
            return device_flow
    masks=_face_masks(solid);nx,ny,nz=solid.shape
    z=(np.arange(nz)+.5)*dx;z0=.1
    profile=reference_wind*np.log((z+z0)/z0)/math.log((10+z0)/z0)
    inlet=np.broadcast_to(profile,(ny,nz))*masks[0][0]
    u=np.broadcast_to(profile,(nx+1,ny,nz)).copy()*masks[0]
    v=np.zeros((nx,ny+1,nz));w=np.zeros((nx,ny,nz+1))
    nu=max(.02,.04*reference_wind*dx)
    dt=min(.22*dx/max(reference_wind,1e-3),.12*dx*dx/nu)
    logs=[];previous_probe=None;running=[];converged=False
    pressure=np.zeros(solid.shape)
    drag_faces=None if drag_coefficient is None else tuple(_cell_to_face(drag_coefficient,i) for i in range(3))
    advance = None
    if E9_WORKER and not USE_CUDSS and math.frexp(dx)[0] == 0.5:
        # Power-of-two spacing preserves the original divisions exactly with reciprocal multiplication.
        from .e9Momentum import make_stepper
        advance = make_stepper((u, v, w), index, pressure, solve, masks, drag_faces, inlet, dt, dx, nu)
    for step in range(max_steps):
        if checkpoint is not None and step%10==0:checkpoint()
        if advance is not None:
            un, vn, wn, actual_dt = advance(u, v, w)
        else:
            uc=.5*(u[:-1]+u[1:]);vc=.5*(v[:,:-1]+v[:,1:]);wc=.5*(w[:,:,:-1]+w[:,:,1:])
            adv_u=(u,_cell_to_face(vc,0),_cell_to_face(wc,0))
            adv_v=(_cell_to_face(uc,1),v,_cell_to_face(wc,1))
            adv_w=(_cell_to_face(uc,2),_cell_to_face(vc,2),w)
            # CFL is checked on the actual resolved velocity, not only at the inlet.
            speed=max(float(np.max(np.abs(u))),float(np.max(np.abs(v))),float(np.max(np.abs(w))),1e-3)
            actual_dt=min(dt,.25*dx/speed)
            un=(u+actual_dt*_transport(u,adv_u,dx,nu,0))*masks[0]
            vn=(v+actual_dt*_transport(v,adv_v,dx,nu,1))*masks[1]
            wn=(w+actual_dt*_transport(w,adv_w,dx,nu,2))*masks[2]
            if drag_faces is not None:
                local_speed=np.sqrt(uc*uc+vc*vc+wc*wc)
                un/=1+actual_dt*drag_faces[0]*_cell_to_face(local_speed,0)
                vn/=1+actual_dt*drag_faces[1]*_cell_to_face(local_speed,1)
                wn/=1+actual_dt*drag_faces[2]*_cell_to_face(local_speed,2)
            un[0]=inlet
            div=(un[1:]-un[:-1]+vn[:,1:]-vn[:,:-1]+wn[:,:,1:]-wn[:,:,:-1])/dx
            rhs=-div[~solid]/actual_dt
            pressure.fill(0.);pressure[~solid]=solve(rhs)
            un[1:-1]-=actual_dt*(pressure[1:]-pressure[:-1])/dx*masks[0][1:-1]
            un[-1]+=actual_dt*2*pressure[-1]/dx*masks[0][-1]
            vn[:,1:-1]-=actual_dt*(pressure[:,1:]-pressure[:,:-1])/dx*masks[1][:,1:-1]
            wn[:,:,1:-1]-=actual_dt*(pressure[:,:,1:]-pressure[:,:,:-1])/dx*masks[2][:,:,1:-1]
            un*=masks[0];vn*=masks[1];wn*=masks[2];un[0]=inlet
            if not np.isfinite(un).all():raise ArithmeticError("风场速度发散，已停止该算例。")
        if step%20==0:
            residual=(un[1:]-un[:-1]+vn[:,1:]-vn[:,:-1]+wn[:,:,1:]-wn[:,:,:-1])/dx
            rel=float(np.sqrt(np.mean((un-u)**2)+np.mean((vn-v)**2)+np.mean((wn-w)**2)))/max(reference_wind,1e-9)
        u,v,w=un,vn,wn
        if step%20==0:
            uc=.5*(u[:-1]+u[1:]);vc=.5*(v[:,:-1]+v[:,1:]);wc=.5*(w[:,:,:-1]+w[:,:,1:])
            center=(slice(max(0,nx//2-2),nx//2+3),slice(max(0,ny//2-2),ny//2+3),slice(0,min(nz,3)))
            probe=float(np.mean(np.sqrt(uc[center]**2+vc[center]**2+wc[center]**2)))
            running.append(probe)
            variation=float(np.std(running[-10:])/max(1e-5,np.mean(running[-10:]))) if len(running)>=10 else 1.
            maximum=float(np.max(np.abs(residual[~solid])))
            flux_in=float(u[0].sum()*dx*dx);flux_out=float(u[-1].sum()*dx*dx)
            logs.append({"iteration":step+1,"dt_s":actual_dt,"velocity_relative_change":rel,
                "divergence_max_s_1":maximum,"probe_m_s":probe,"probe_recent_cv":variation,
                "boundary_flow_relative_error":abs(flux_in-flux_out)/max(1e-9,abs(flux_in))})
            if step>=200 and maximum<1e-7 and (rel<tolerance or variation<.01):
                converged=True;break
    uc=.5*(u[:-1]+u[1:]);vc=.5*(v[:,:-1]+v[:,1:]);wc=.5*(w[:,:,:-1]+w[:,:,1:])
    return {"u":uc,"v":vc,"w":wc,"_u_face":u,"_v_face":v,"_w_face":w,"solid":solid,"pressure_kinematic":pressure,
        "converged":converged,"iterations":step+1,"log":logs,"dx_m":dx,"viscosity_m2_s":nu,
        "reference_wind_m_s":reference_wind,"model":"3D staggered finite-volume momentum + pressure projection; constant effective viscosity",
        "last_divergence_max_s_1":logs[-1]["divergence_max_s_1"],
        "boundary_flow_relative_error":logs[-1]["boundary_flow_relative_error"]}


def solve_passive_scalar(flow,dx,source_cell,source_kg_s=1e-5,max_steps=1500,checkpoint=None,source_mask=None):
    """Conservative humidity tracer at the rack, independent of textile kinetics.

    Inlet scalar=0; the resulting excess concentration yields a local residence
    time, with source-minus-outlet-minus-storage balance retained explicitly.
    """
    import numpy as np
    from scipy.sparse import coo_matrix
    from scipy.sparse.linalg import spsolve
    solid=flow["solid"];fluid=~solid;idx=np.full(solid.shape,-1,int);idx[fluid]=np.arange(fluid.sum())
    u=flow.get("_u_face",_cell_to_face(flow["u"],0)).copy();v=flow.get("_v_face",_cell_to_face(flow["v"],1)).copy();w=flow.get("_w_face",_cell_to_face(flow["w"],2)).copy()
    masks=_face_masks(solid);u*=masks[0];v*=masks[1];w*=masks[2]
    n=int(fluid.sum());diag=np.zeros(n);rows=[];cols=[];vals=[]
    diffusivity=flow["viscosity_m2_s"]/.7
    for axis,vel in enumerate((u,v,w)):
        a=[slice(None)]*3;b=[slice(None)]*3;face=[slice(None)]*3
        a[axis]=slice(None,-1);b[axis]=slice(1,None);face[axis]=slice(1,-1)
        i=idx[tuple(a)];j=idx[tuple(b)];ok=(i>=0)&(j>=0);ii=i[ok];jj=j[ok];speed=vel[tuple(face)][ok]
        pos=np.maximum(speed,0)/dx;neg=np.maximum(-speed,0)/dx;d=diffusivity/dx**2
        np.add.at(diag,ii,pos+d);np.add.at(diag,jj,neg+d)
        rows.extend(ii.tolist());cols.extend(jj.tolist());vals.extend((-neg-d).tolist())
        rows.extend(jj.tolist());cols.extend(ii.tolist());vals.extend((-pos-d).tolist())
    left=idx[0];ok=left>=0;np.add.at(diag,left[ok],2*diffusivity/dx**2)
    right=idx[-1];ok=right>=0;np.add.at(diag,right[ok],np.maximum(u[-1][ok],0)/dx)
    rows.extend(range(n));cols.extend(range(n));vals.extend(diag.tolist())
    matrix=coo_matrix((vals,(rows,cols)),shape=(n,n)).tocsr()
    source=np.zeros(n)
    cell=tuple(int(i) for i in source_cell)
    if idx[cell]<0:
        locations=np.argwhere(fluid);location=locations[np.argmin(((locations-np.array(cell))**2).sum(axis=1))];cell=tuple(location)
    if source_mask is None:source_mask=np.zeros_like(fluid);source_mask[cell]=True
    source_mask=source_mask&fluid
    if not source_mask.any():source_mask[cell]=True
    source[idx[source_mask]]=source_kg_s/(source_mask.sum()*dx**3)
    rtol, atol = 1e-9, 1e-14
    tolerance = max(atol, rtol*np.linalg.norm(source))
    if n<=40000:
        if USE_CUDSS:
            from .cudss import solve_tracer
            concentration = solve_tracer(matrix, source, tolerance, spsolve)
        else:
            concentration=spsolve(matrix,source)
    else:
        from scipy.sparse.linalg import spilu,LinearOperator,bicgstab,gmres
        incomplete=spilu(matrix.tocsc(),drop_tol=.001,fill_factor=4)
        preconditioner=LinearOperator(matrix.shape,matvec=incomplete.solve)
        concentration,status=bicgstab(matrix,source,M=preconditioner,rtol=rtol,atol=atol,maxiter=1000)
        if status or not np.linalg.norm(matrix@concentration-source) <= tolerance:
            # Restart from the last finite iterate when BiCGSTAB loses biorthogonality.
            guess = concentration if np.isfinite(concentration).all() else None
            concentration, _ = gmres(matrix,source,x0=guess,M=preconditioner,
                                     rtol=rtol,atol=atol,restart=20,maxiter=50)
    residual=matrix@concentration-source
    residual_norm = np.linalg.norm(residual)
    if not residual_norm <= tolerance:
        raise ArithmeticError(f"水汽标量输运未收敛：残差 {residual_norm:.6g}，容差 {tolerance:.6g}")
    field=np.zeros(solid.shape);field[fluid]=concentration
    local=float(field[source_mask].mean())
    outlet=float((np.maximum(u[-1],0)*field[-1]).sum()*dx*dx)
    back_diffusion=float(field[0].sum()*2*diffusivity*dx)
    return {"excess_humidity_kg_m3":field,"source_cell":cell,"source_kg_s":source_kg_s,
        "linear_residual_max":float(abs(residual).max()),
        "local_concentration_kg_m3":local,"scalar_global_mass_relative_error":abs(outlet+back_diffusion-source_kg_s)/source_kg_s,
        "local_exchange_m3_s":float(source_kg_s/max(local,1e-12))}


def voxel_geometry(candidate,wind_direction_deg,dx,domain_m=(80.,80.,32.)):
    import numpy as np
    import pandas as pd
    from scipy.ndimage import label
    from shapely.geometry import Point
    from shapely.affinity import rotate,translate
    from shapely import contains_xy
    from .physics import _read_geometry
    path=candidate.get("buildings_path")
    if not path or not Path(path).exists():raise FileNotFoundError("详细风场需要候选点 buildings_path 指向清理后的真实建筑。")
    buildings=pd.read_parquet(path)
    good=buildings.height_m.where(buildings.height_m>0).dropna()
    if not len(good):raise ValueError("详细建筑风场没有有效实测/插补高度。")
    buildings["height_m"]=buildings.height_m.where(buildings.height_m>0).fillna(float(good.median()))
    nx,ny,nz=[max(4,int(math.ceil(d/dx))) for d in domain_m]
    xs=(np.arange(nx)+.5)*dx-nx*dx/2;ys=(np.arange(ny)+.5)*dx-ny*dx/2
    xx,yy=np.meshgrid(xs,ys,indexing="ij");roof=np.zeros((nx,ny))
    # Wind comes FROM bearing; flow direction is the opposite compass bearing.
    # Rotate world flow vector onto +x in the local computational frame.
    angle=90.-(float(wind_direction_deg)+180.)
    rotation=-angle
    cx=float(candidate["x"]);cy=float(candidate["y"])
    for row in buildings.itertuples():
        geom=_read_geometry(row.geometry)
        if geom.distance(Point(cx,cy))>math.hypot(domain_m[0],domain_m[1])/2+20:continue
        transformed=rotate(translate(geom,xoff=-cx,yoff=-cy),rotation,origin=(0,0),use_radians=False)
        footprint=contains_xy(transformed,xx,yy)
        roof[footprint]=np.maximum(roof[footprint],float(row.height_m))
    # Each open column extends to the lid, so its top layer contains every
    # possible inlet-to-outlet path projected onto the horizontal plane.
    labels,_=label(roof <= (nz-.5)*dx)
    inlet=labels[0][labels[0]>0]
    if not np.intersect1d(inlet,labels[-1]).size:
        # Retain the nominal air depth above the real roofs blocking throughflow.
        nz+=math.ceil(float(roof.max())/dx)
    zs=(np.arange(nz)+.5)*dx
    solid=zs[None,None,:]<roof[:,:,None]
    return solid,{"nx":nx,"ny":ny,"nz":nz,"domain_m":[nx*dx,ny*dx,nz*dx],"rotation_deg":rotation,
                  "inlet_outlet_connected":True,"xs":xs,"ys":ys,"zs":zs}


@lru_cache(maxsize=1024)
def _cached_grid_has_inlet(fields,mtime_ns):
    import numpy as np
    # Saved pressure grids contain only outlet-connected air cells.
    with np.load(fields) as saved:
        return bool((~saved["solid"][0]).any())


def _run_direction(candidate,design,direction,dx,params,checkpoint=None):
    import numpy as np
    from .materials import _save_json
    folder=Path(candidate["buildings_path"]).parents[3]/"physics/flow_cache";folder.mkdir(parents=True,exist_ok=True)
    source=Path(candidate["buildings_path"])
    from .physics import rack_geometry
    rack=rack_geometry(candidate,design)
    signature={"candidate":str(candidate["candidate_id"]),"rack":rack,"design":design,"source_mtime":source.stat().st_mtime_ns,
               "drag_coefficient":float(params["solver"].get("cloth_drag_coefficient",1.2)),"direction":direction,"dx":dx,"domain_m":[80,80,32],"solver_version":6}
    key=hashlib.sha256(json.dumps(signature,sort_keys=True).encode()).hexdigest()[:24]
    metadata=folder/f"{key}.json";fields=folder/f"{key}.npz"
    previous_iterations=0
    if metadata.exists() and fields.exists():
        result=json.loads(metadata.read_text(encoding="utf-8"))
        if result.get("converged"):
            if result["grid"].get("inlet_outlet_connected") or _cached_grid_has_inlet(fields,fields.stat().st_mtime_ns):
                return result
        else:
            previous_iterations=int(result.get("iterations",0))
    solid,grid=voxel_geometry(candidate,direction,dx)
    x,y,z=np.meshgrid(grid["xs"],grid["ys"],grid["zs"],indexing="ij")
    # Rack represented as a porous momentum sink inside the resolved air volume.
    # Coarse cells use a fractional vertical overlap, preserving projected cloth area.
    relative_axis=math.radians(90-float(design.get("orientation_deg",0))+grid["rotation_deg"])
    along=x*math.cos(relative_axis)+y*math.sin(relative_axis)
    across=-x*math.sin(relative_axis)+y*math.cos(relative_axis)
    horizontal=(abs(along)<=rack["length_m"]/2)&(abs(across)<=rack["width_m"]/2)
    height=float(design.get("height_m",1.8));drop=float(design.get("cloth_drop_m",1.))
    overlap=np.clip(np.minimum(z+dx/2,height)-np.maximum(z-dx/2,max(0.,height-drop)),0,dx)/dx
    frontal_per_volume=rack["rod_length_m"]*drop*float(design.get("rod_coverage",.8))/(rack["area_m2"]*max(drop,.1))
    incidence=abs(math.sin(math.radians(float(direction)-float(design.get("orientation_deg",0)))))
    porous=.5*float(params["solver"].get("cloth_drag_coefficient",1.2))*frontal_per_volume*incidence*horizontal*overlap
    porous+=(1-float(design.get("side_openness",1.)))*horizontal*overlap/max(rack["width_m"],.1)
    flow_steps=max(int(params.get("detailed",{}).get("max_flow_steps",1500)),previous_iterations*2)
    flow=solve_airflow(solid,dx,max_steps=flow_steps,checkpoint=checkpoint,drag_coefficient=porous)
    if not flow["converged"]:
        flow_steps*=2
        flow=solve_airflow(solid,dx,max_steps=flow_steps,checkpoint=checkpoint,drag_coefficient=porous)
    z=np.asarray(grid["zs"]);target=max(.15,float(design.get("height_m",1.8))-float(design.get("cloth_drop_m",1.))/2)
    nx,ny,nz=solid.shape
    nearby=(slice(max(0,nx//2-1),min(nx,nx//2+2)),slice(max(0,ny//2-1),min(ny,ny//2+2)))
    speed=np.sqrt(flow["u"]**2+flow["v"]**2+flow["w"]**2)
    means=np.array([np.mean(speed[nearby[0],nearby[1],k]) for k in range(nz)])
    local=float(np.interp(target,np.r_[0,z],np.r_[0,means]))
    scalar=solve_passive_scalar(flow,dx,(nx//2,ny//2,max(0,int(target/dx))),checkpoint=checkpoint,source_mask=horizontal&(overlap>0))
    result={k:v for k,v in flow.items() if k not in ["u","v","w","_u_face","_v_face","_w_face","solid","pressure_kinematic"]}
    result.update(signature,wind_factor=local/flow["reference_wind_m_s"],local_wind_m_s=local,
        scalar_linear_residual=scalar["linear_residual_max"],scalar_global_mass_relative_error=scalar["scalar_global_mass_relative_error"],local_exchange_m3_s=scalar["local_exchange_m3_s"],
        air_exchange_s_1=scalar["local_exchange_m3_s"]/(rack["area_m2"]*height),
        grid={k:v for k,v in grid.items() if k not in ["xs","ys","zs"]},field_file=str(fields))
    result["domain_m"]=grid["domain_m"]
    result["converged"]=bool(flow["converged"] and scalar["scalar_global_mass_relative_error"]<1e-6)
    np.savez_compressed(fields,u=flow["u"],v=flow["v"],w=flow["w"],solid=flow["solid"],
        pressure=flow["pressure_kinematic"],humidity_tracer=scalar["excess_humidity_kg_m3"])
    _save_json(metadata,result)
    return result


@lru_cache(maxsize=128)
def _detailed_horizon(buildings_path, source_mtime_ns, x, y, height):
    import pandas as pd
    from .physics import horizon_from_buildings
    buildings = pd.read_parquet(buildings_path)
    return horizon_from_buildings(x, y, height, buildings, sector_deg=1.)


def _occupied_bearings(weather):
    import numpy as np
    from .physics import _wind_direction
    sectors = (np.round(_wind_direction(weather) / 45).astype(int) % 8) * 45
    return sorted(set(sectors.tolist()))


def detailed_candidate(candidate,design,weather,params,dx=None,checkpoint=None):
    import numpy as np
    from .e9DirectionPool import active_direction_pool
    dx=float(dx or params.get("detailed",{}).get("dx_m",2.))
    c=dict(candidate)
    results=[];factors=np.full(8,np.nan);exchanges=np.full(8,np.nan)
    # Each occupied wind octant is explicitly solved; cached geometry responses
    # are reused by different weather windows and textile types.
    bearings = _occupied_bearings(weather)
    planned = active_direction_pool.get()
    if planned is not None:
        results = planned.resolve(c, design, bearings)
    else:
        cells = math.ceil(80/dx)**2 * math.ceil(32/dx)
        workers = memory_limited_workers(len(bearings), 512*1024**2 + 4096*cells)
        def solve_bearing(bearing):
            if checkpoint is not None:
                checkpoint()
            return _run_direction(c, design, int(bearing), dx, params, checkpoint)
        if workers > 1:
            from threadpoolctl import threadpool_limits
            with threadpool_limits(limits=max(1, cpu_threads()//workers), user_api='blas'):
                with ThreadPoolExecutor(max_workers=workers) as pool:
                    results = list(pool.map(solve_bearing, bearings))
        else:
            results = [solve_bearing(bearing) for bearing in bearings]
    for bearing, item in zip(bearings, results):
        factors[bearing//45] = item["wind_factor"]
        exchanges[bearing//45] = item["air_exchange_s_1"]
    filled=np.flatnonzero(np.isfinite(factors))
    factors=np.interp(np.arange(8)*45,filled*45,factors[filled],period=360)
    c["wind_factor"]=factors.tolist()
    c["air_exchange_s_1"]=np.interp(np.arange(8)*45,filled*45,exchanges[filled],period=360).tolist()
    c["rack_drag_resolved"]=True
    # Refine solar azimuth sampling to 1 degree, then hourly interpolation by
    # _forcing accepts the dense horizon (it does not invent additional objects).
    path = Path(c["buildings_path"])
    height = max(.15, float(design.get("height_m", 1.8)) - float(design.get("cloth_drop_m", 1.)) / 2)
    h = _detailed_horizon(path, path.stat().st_mtime_ns, float(c["x"]), float(c["y"]), height)
    c["horizon_deg"]=h.tolist();c["sky_view_factor"]=float(np.mean(np.cos(np.deg2rad(h))**2))
    info={"method":"3D voxel momentum/pressure projection + passive vapor scalar + 1-degree ray intersections",
        "dx_m":dx,"occupied_wind_octants":len(results),"converged":all(i["converged"] for i in results),
        "max_divergence_s_1":max(i["last_divergence_max_s_1"] for i in results),
        "max_scalar_mass_relative_error":max(i["scalar_global_mass_relative_error"] for i in results),
        "max_boundary_flow_relative_error":max(i["boundary_flow_relative_error"] for i in results),
        "directions":results}
    return c,info


def run_detailed_validation(ctx):
    import numpy as np
    import pandas as pd
    from .physics import _candidates,load_weather_window,simulate_case
    from .materials import load_params,_save_json
    out=Path(ctx.out)/"physics";cases=pd.read_parquet(out/"cases.parquet")
    candidates=_candidates(ctx).set_index("candidate_id",drop=False)
    # Cover weather class, city, fabric and design through a deterministic round-robin.
    count=int(ctx.config.get("physics",{}).get("detailed_cases",48))
    cities=sorted(cases.city.unique());chosen=[]
    city_groups={city:[g.sort_values("case_id") for _,g in cases[cases.city==city].groupby(["weather_type","season","fabric"],sort=True)] for city in cities}
    for roundno in range(int(math.ceil(count/max(1,len(cities))))):
        for cityno,city in enumerate(cities):
            groups=city_groups[city]
            # Spread each city's selections across its weather/fabric strata.
            index=(roundno*max(1,len(groups)//4)+cityno)%len(groups)
            pool=groups[index];chosen.append(pool.iloc[(roundno+cityno)%len(pool)])
            if len(chosen)>=count:break
        if len(chosen)>=count:break
    params=load_params(ctx.out);records=[]
    path=out/"detailed_validation.parquet"
    completed=pd.read_parquet(path) if path.exists() else pd.DataFrame()
    if len(completed):completed=completed[completed.case_id.isin([row.case_id for row in chosen])].copy()
    accepted=(completed.flow_converged&(completed.grid_relative_completion_change<.1)&(completed.time_relative_completion_change<.05)) if len(completed) else None
    done=set(completed.loc[accepted,"case_id"]) if len(completed) else set()
    if len(completed):records=completed[accepted].to_dict("records")
    trajectory_dir=out/"detailed_trajectories";trajectory_dir.mkdir(exist_ok=True)
    unresolved=[]
    adaptive_path=out/"detailed_adaptive_state.json"
    adaptive=json.loads(adaptive_path.read_text(encoding="utf-8")) if adaptive_path.exists() else {}
    for i,row in enumerate(chosen):
        if row.case_id in done:continue
        ctx.checkpoint();ctx.update(i/max(1,len(chosen))*100,f"详细空间数值复算 {i+1}/{len(chosen)}：{row.city}")
        c=candidates.loc[row.candidate_id].to_dict();design=json.loads(row.design_json)
        weather=load_weather_window(ctx,row.patch_id,row.window_id)
        all_results={}
        level=int(adaptive.get(str(row.case_id),{}).get("next_level",0))
        schedules=[(4.,2.,1.5),(2.,1.5,1.),(1.5,1.,.75),(1.,.75,.5)]
        grids=schedules[min(level,len(schedules)-1)]
        base_dt=max(3.75,60./2**level)
        case_params=json.loads(json.dumps(params))
        case_params.setdefault("detailed",{})["max_flow_steps"]=int(params.get("detailed",{}).get("max_flow_steps",1500))*2**level
        # Two spatial grids and two time steps, with identical measured forcing.
        for dx in grids[:2]:
            cc,info=detailed_candidate(c,design,weather,case_params,dx=dx,checkpoint=ctx.checkpoint)
            if not info["converged"]:unresolved.append(str(row.case_id))
            p=json.loads(json.dumps(params));p["solver"]["dt_s"]=base_dt
            r=simulate_case(cc,design,weather,row.fabric,p,return_trajectory=True)
            r["trajectory"].to_parquet(trajectory_dir/f"{row.case_id}_dx{dx:g}_dt{base_dt:g}.parquet",index=False)
            all_results[dx]={"result":r,"info":info,"candidate":cc}
        coarse=all_results[grids[0]]["result"];fine=all_results[grids[1]];fine_result=fine["result"];fine_dx=grids[1]
        grid_change=abs(fine_result["completion_h"]-coarse["completion_h"])/max(.1,fine_result["completion_h"])
        if grid_change>=.1:
            cc,info=detailed_candidate(c,design,weather,case_params,dx=grids[2],checkpoint=ctx.checkpoint)
            p=json.loads(json.dumps(params));p["solver"]["dt_s"]=base_dt
            refined=simulate_case(cc,design,weather,row.fabric,p,return_trajectory=True)
            refined["trajectory"].to_parquet(trajectory_dir/f"{row.case_id}_dx{grids[2]:g}_dt{base_dt:g}.parquet",index=False)
            grid_change=abs(refined["completion_h"]-fine_result["completion_h"])/max(.1,refined["completion_h"])
            coarse=fine_result;fine={"result":refined,"info":info,"candidate":cc};fine_result=refined;fine_dx=grids[2]
        p=json.loads(json.dumps(params));p["solver"]["dt_s"]=base_dt/2
        temporal=simulate_case(fine["candidate"],design,weather,row.fabric,p,return_trajectory=True)
        temporal["trajectory"].to_parquet(trajectory_dir/f"{row.case_id}_dx{fine_dx:g}_dt{base_dt/2:g}.parquet",index=False)
        time_change=abs(temporal["completion_h"]-fine_result["completion_h"])/max(.1,temporal["completion_h"])
        final_dt=base_dt/2
        if time_change>=.05:
            p["solver"]["dt_s"]=base_dt/4
            refined_time=simulate_case(fine["candidate"],design,weather,row.fabric,p,return_trajectory=True)
            refined_time["trajectory"].to_parquet(trajectory_dir/f"{row.case_id}_dx{fine_dx:g}_dt{base_dt/4:g}.parquet",index=False)
            time_change=abs(refined_time["completion_h"]-temporal["completion_h"])/max(.1,refined_time["completion_h"])
            temporal=refined_time;final_dt=base_dt/4
        if grid_change>=.1 or time_change>=.05 or not fine["info"]["converged"]:unresolved.append(str(row.case_id))
        record={"case_id":row.case_id,"candidate_id":row.candidate_id,"city":row.city,"fabric":row.fabric,"window_id":row.window_id,
            "reduced_completion_h":float(row.completion_h),"coarse_completion_h":coarse["completion_h"],
            "fine_completion_h":fine_result["completion_h"],"fine_dt30_completion_h":temporal["completion_h"],
            "grid_relative_completion_change":grid_change,"finest_dx_m":fine_dx,"finest_dt_s":final_dt,
            "time_relative_completion_change":time_change,
            "reduced_Q24_kg":float(row.Q24_kg),"detailed_Q24_kg":temporal["Q24_kg"],
            "reduced_P24":int(row.P24),"detailed_P24":temporal["P24"],
            "flow_converged":bool(all_results[grids[0]]["info"]["converged"] and fine["info"]["converged"]),"adaptive_level":level,
            "mass_divergence_max_s_1":fine["info"]["max_divergence_s_1"],
            "water_balance_error_kg":temporal["water_balance_error_kg"],
            "energy_relative_residual":temporal["energy_relative_residual"],
            "detailed_wind_factor_json":json.dumps(fine["candidate"]["wind_factor"]),
            "fine_fields_json":json.dumps([j["field_file"] for j in fine["info"]["directions"]])}
        records.append(record)
        passed=record["flow_converged"] and grid_change<.1 and time_change<.05
        adaptive[str(row.case_id)]={"last_level":level,"next_level":level if passed else level+1,
            "converged":passed,"finest_dx_m":fine_dx,"finest_dt_s":final_dt,
            "grid_change":grid_change,"time_change":time_change}
        _save_json(adaptive_path,adaptive)
        frame=pd.DataFrame(records);tmp=path.with_suffix(".parquet.tmp");frame.to_parquet(tmp,index=False);tmp.replace(path)
    frame=pd.DataFrame(records)
    summary={"requested_cases":count,"computed_cases":len(frame),"flow_converged_cases":int(frame.flow_converged.sum()),
        "grid_relative_change_median":float(frame.grid_relative_completion_change.median()),
        "time_relative_change_median":float(frame.time_relative_completion_change.median()),
        "Q24_classification_agreement":float((frame.reduced_P24==frame.detailed_P24).mean()),
        "grid_acceptance":.1,"time_acceptance":.05,
        "numerically_converged_cases":int((frame.flow_converged&(frame.grid_relative_completion_change<.1)&(frame.time_relative_completion_change<.05)).sum()),
        "method":"actual 3D spatial velocity/pressure and vapor scalar; 4/2 m, adaptive1.5m grids; 60/30 s, adaptive15s textile integration",
        "status":"computed" if not unresolved else "requires_additional_numerical_refinement"}
    _save_json(out/"detailed_summary.json",summary)
    ctx.artifact(path);ctx.artifact(out/"detailed_summary.json")
    if unresolved:
        raise ArithmeticError(f"{len(set(unresolved))} 个详细算例尚未达到空间/时间/流场收敛；场量和误差已保存，可从这些算例继续加密。")
    ctx.update(100,f"{len(frame)} 项详细空间复算与网格/时间步对照完成")
