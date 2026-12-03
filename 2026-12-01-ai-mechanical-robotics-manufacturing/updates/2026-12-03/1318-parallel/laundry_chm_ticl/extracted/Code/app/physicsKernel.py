"""Numerical kernel, imported only by a running scientific worker.

Finite-volume balances use one kg of dry textile as the extensive basis.
The enthalpy origin is liquid water at 0 C; ice carries -Lf per kg.  This
allows freezing/melting without a temperature clamp that loses energy.
"""
import math
import numpy as np
try:
    from numba import njit
except ImportError:
    def njit(*args, **kwargs):
        if args and callable(args[0]): return args[0]
        return lambda function:function


@njit(cache=True)
def saturation_pressure(t):
    """ASHRAE psychrometric saturation pressure, Pa, liquid/ice branches."""
    k=t+273.15
    if t<0:
        logp=-5674.5359/k+6.3925247-.009677843*k+.00000062215701*k*k+2.0747825e-9*k**3-9.484024e-13*k**4+4.1635019*math.log(k)
    else:
        logp=-5800.2206/k+1.3914993-.048640239*k+4.1764768e-5*k*k-1.4452093e-8*k**3+6.5459673*math.log(k)
    return math.exp(logp)


@njit(cache=True)
def activity(u, a, b, c):
    # Positive solution to u*C*phi^2+(1-u*B)*phi-u*A=0.
    if u<=1e-12:return 0.0
    discriminant=(1-u*b)**2+4*u*u*a*c
    value=2*u*a/(1-u*b+math.sqrt(discriminant)) if 1-u*b>0 else (u*b-1+math.sqrt(discriminant))/(2*u*c)
    return min(1.0,max(0.0,value))


@njit(cache=True)
def enthalpy_temperature(h,u,cp):
    if h>=0:return h/(cp+4180*u),0.0
    if h>=-333700*u:return 0.0,-h/333700
    return (h+333700*u)/(cp+2100*u),u


@njit(cache=True)
def transfer_coefficients(speed,tair,ts,length,pressure):
    tk=(tair+ts)/2+273.15
    rho=pressure/(287.05*tk)
    mu=1.716e-5*(tk/273.15)**1.5*(273.15+111)/(tk+111)
    nu=mu/rho
    conductivity=.0241*(tk/273.15)**.9
    pr=.71
    reynolds=max(speed,0.0)*length/nu
    forced=.664*math.sqrt(reynolds)*pr**(1/3) if reynolds<5e5 else max(0.,.037*reynolds**.8-871)*pr**(1/3)
    ra=9.81/tk*abs(ts-tair)*length**3/(nu*nu/pr)
    natural=(.825+.387*ra**(1/6)/(1+(.492/pr)**(9/16))**(8/27))**2
    nusselt=(forced**3+natural**3)**(1/3)
    h=nusselt*conductivity/length
    # Chilton-Colburn heat/mass analogy; rho_v difference basis, m/s.
    diffusivity=2.5e-5*(tk/273.15)**1.81*(101325/pressure)
    sc=nu/diffusivity
    km=h/(rho*1006)*(pr/sc)**(2/3)
    return h,km


@njit(cache=True)
def candidate_flux(ts,u,hold,dt,ta,rhov,wind,press,sw,lwin,area,rain,cp,emiss,hh_a,hh_b,hh_c,resist,length,drain_tau,saturation_u,transfer,ambient,exchange,solid,volume):
    h,km=transfer_coefficients(wind,ta,ts,length,press)
    km=1/(1/max(1e-9,km*transfer)+resist)
    satrho=saturation_pressure(ts)/(461.5*(ts+273.15))
    conductance=area*km
    beta=conductance*solid/max(volume,1e-9)
    rate=exchange+beta
    decay=math.exp(-rate*dt)
    time_average=(1-decay)/max(1e-12,rate*dt)
    coeff=conductance*(exchange/rate+beta/rate*time_average)
    offset=conductance*(ambient*exchange/rate*(1-time_average)+rhov*time_average)
    upper=max(1e-9,u+rain+dt*offset)
    unew=min(upper,max(1e-10,u+rain))
    # Fully implicit moisture and activity prevents a 2-minute step from
    # overshooting the sorption equilibrium and creating spurious wet/dry cycles.
    low=0.;high=upper
    for moisture_iteration in range(15):
        aw=activity(unew,hh_a,hh_b,hh_c)
        vapor=coeff*satrho*aw-offset
        drain=max(0.,unew-saturation_u)*dt/drain_tau
        mass_residual=unew-u-rain+dt*vapor+drain
        if mass_residual>0:high=unew
        else:low=unew
        den=hh_a+hh_b*aw-hh_c*aw*aw
        derivative=den*den/(hh_a+hh_c*aw*aw) if aw<1. else 0.
        slope=1+dt*coeff*satrho*derivative+(dt/drain_tau if unew>saturation_u else 0.)
        proposed=unew-mass_residual/slope
        if abs(mass_residual)<1e-11:break
        if proposed<=low or proposed>=high:proposed=(low+high)/2
        unew=proposed
    aw=activity(unew,hh_a,hh_b,hh_c)
    vapor=coeff*satrho*aw-offset
    drain=max(0.,unew-saturation_u)*dt/drain_tau
    # Enforce the discrete water equation at its solved flux, so the stored
    # balance reflects floating-point closure rather than a clipped state.
    unew=u+rain-dt*vapor-drain
    equilibrium=(exchange*ambient+beta*satrho*aw)/rate
    air_new=equilibrium+(rhov-equilibrium)*decay
    qsw=sw
    qlw=emiss*area*(lwin-5.670374419e-8*(ts+273.15)**4)
    qconv=area*h*(ta-ts)
    hv=2501000+1860*ts
    hr=4180*max(ta,0.) if ta>=0 else 2100*ta-333700
    hd=4180*ts if ts>=0 else 2100*ts-333700
    expected=hold+dt*(qsw+qlw+qconv-vapor*hv)+rain*hr-drain*hd
    computed=(cp+4180*unew)*ts if ts>=0 else (cp+2100*unew)*ts-333700*unew
    return computed-expected,unew,expected,vapor,drain,qsw,qlw,qconv,hv,hr,hd,air_new


@njit(cache=True, nogil=True)
def integrate(forcing, p, dt):
    """forcing columns: Ta,RH,wind,P,rain,absorbedSW,LW,exchange,area.

    p: cp,epsilon,HH A/B/C,resistance,length,saturation,drain_tau,
       initial_u,reference_u,capacity_oven_dry,volume,transfer.
    Output records every internal step to preserve actual threshold crossings.
    """
    hours=forcing.shape[0]
    steps_per_hour=int(round(3600/dt));dt=3600/steps_per_hour
    n=hours*steps_per_hour
    trajectory=np.zeros((n+1,13))
    cp,emiss,a,b,c,resist,length,sat_u,drain_tau,u,ref_u,mass,volume,transfer=p
    t0=forcing[0,0]
    enthalpy=(cp+4180*u)*t0 if t0>=0 else (cp+2100*u)*t0-333700*u
    initial_u=u;initial_h=enthalpy
    rhov=forcing[0,1]/100*saturation_pressure(t0)/(461.5*(t0+273.15))
    sum_rain=0.;sum_evap=0.;sum_dew=0.;sum_drain=0.;energy_flux=0.;energy_abs=0.
    liquid_dew=0.;frost=0.;sorption=0.
    max_step_residual=0.
    trajectory[0,1]=u;trajectory[0,2]=t0;trajectory[0,3]=u if t0<0 else 0.;trajectory[0,4]=rhov
    for k in range(n):
        i=k//steps_per_hour
        ta,rh,wind,press,rain_rate,sw,lwin,exchange,area=forcing[i]
        ambient=rh/100*saturation_pressure(ta)/(461.5*(ta+273.15))
        rain=rain_rate*dt
        # Implicit energy solve. A separate interval at T=0 handles latent fusion.
        zero=candidate_flux(0.,u,enthalpy,dt,ta,rhov,wind,press,sw,lwin,area,rain,cp,emiss,a,b,c,resist,length,drain_tau,sat_u,transfer,ambient,exchange,mass,volume)
        expected_zero=zero[2];unew_zero=zero[1]
        # At 0 C the retained and discharged moisture share the cloth's phase
        # fraction. Both masses therefore contribute to the latent interval.
        phase_mass=unew_zero+zero[4]
        mixed_phase=-333700*phase_mass<=expected_zero<=0.
        if mixed_phase:
            ts=0.;f=zero
            frozen_fraction=-expected_zero/(333700*phase_mass) if phase_mass>0. else 0.
            ice=unew_zero*frozen_fraction
            hnew=-333700*ice
        else:
            lo=-75.;hi=85.
            if expected_zero>0:lo=0.
            else:hi=-1e-10
            for iteration in range(23):
                ts=(lo+hi)/2
                f=candidate_flux(ts,u,enthalpy,dt,ta,rhov,wind,press,sw,lwin,area,rain,cp,emiss,a,b,c,resist,length,drain_tau,sat_u,transfer,ambient,exchange,mass,volume)
                if f[0]>0:hi=ts
                else:lo=ts
            hnew=(cp+4180*f[1])*ts if ts>=0 else (cp+2100*f[1])*ts-333700*f[1]
            ice=f[1] if ts<0 else 0.
        unew,expected,vapor,drain,qsw,qlw,qconv,hv,hr,hd,air_new=f[1:]
        if mixed_phase:
            hd=-333700*frozen_fraction
        step_flux=dt*(qsw+qlw+qconv-vapor*hv)+rain*hr-drain*hd
        residual=hnew-enthalpy-step_flux
        max_step_residual=max(max_step_residual,abs(residual))
        energy_flux+=step_flux
        energy_abs+=dt*(abs(qsw)+abs(qlw)+abs(qconv)+abs(vapor*hv))+abs(rain*hr)+abs(drain*hd)
        sum_rain+=rain;sum_drain+=drain
        if vapor>=0:sum_evap+=vapor*dt
        else:
            uptake=-vapor*dt;sum_dew+=uptake
            if rhov>saturation_pressure(ts)/(461.5*(ts+273.15)):
                if ts<0:frost+=uptake
                else:liquid_dew+=uptake
            else:sorption+=uptake
        # Air humidity is the exact solution of the coupled exchange/source
        # equation over this step with the implicit surface activity.
        rhov=max(0.,air_new)
        u=max(0.,unew);enthalpy=hnew
        trajectory[k+1,0]=(k+1)*dt/3600
        trajectory[k+1,1]=u;trajectory[k+1,2]=ts;trajectory[k+1,3]=ice
        trajectory[k+1,4]=rhov;trajectory[k+1,5]=vapor
        trajectory[k+1,6]=qsw;trajectory[k+1,7]=qlw;trajectory[k+1,8]=qconv
        trajectory[k+1,9]=sum_rain;trajectory[k+1,10]=sum_dew
        trajectory[k+1,11]=sum_evap;trajectory[k+1,12]=sum_drain
    water_error=initial_u+sum_rain+sum_dew-sum_evap-sum_drain-u
    energy_error=enthalpy-initial_h-energy_flux
    balances=np.array([water_error,energy_error,energy_abs,max_step_residual,sum_rain,sum_dew,sum_evap,sum_drain,liquid_dew,frost,sorption])
    return trajectory,balances
