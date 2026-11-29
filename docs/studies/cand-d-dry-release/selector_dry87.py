"""Refine complete sun/carrier free body, including cam loads ahead of BOTH bearings."""
from math import *
from itertools import product
import json
from selector87 import solve,qs,ETA,I,MU,rise,A
def run(part,mu):
 a=solve(part,.245,infl=1/ETA,span=(11.13,11.96))
 k=lambda z:1+2*max(0,13.80-z,z-19.17)/(19.17-13.80)
 # Opposing sun/planet tooth forces are internal to the carrier/planet/sun group.
 # The rear ground-bush reaction is the remaining external force. Sun is simply
 # supported across the tooth load; no reaction couple beyond the two supports.
 # (b-zs)/(b-a)*K(a) is fractional linear in a or b, monotone in zs.
 cb_s=max((b-zs)/(b-z)*k(z) for z,b,zs in product([10.66,10.98],[12.15,12.49],[10.99,11.55]))
 ts0=a['sun_mesh_Nmm'];cs=a['one_planet_sun_N']/ts0;cr=a['one_planet_ring_N']/ts0
 Kpin=a['planet_journal_loss_Nmm']/ts0;Ksun=a['source_sun_bush_loss_Nmm']/ts0
 gb=cb_s*cs+k(11.62)*cr
 # Exact phase-independent upper: maximum derivative and minimum radius on
 # EACH individual cell. Include the most aft stop load at 14.18-1.00=13.18.
 vmax=0.
 for i in range(1024):
  t=min((i+1)/1024,max(i/1024,.5));vmax=max(vmax,2.62*6*t*(1-t)/A/(5.44-rise((i+1)/1024)))
 K=(vmax+MU)/(1-MU*vmax)
 cams=(a['max_ramp_axial']*hypot(1,K)+qs*hypot(1,MU))*k(13.18)
 # All two meshes at .84 in carrier frame and journal drag debited in full.
 gain=1+(I-1)*ETA**2-I*a['relative_spin_per_input']*Kpin-mu*.75*gb
 T=(a['cam_upper']+mu*.75*cams)/gain
 rough=(a['cam_upper']+mu*.75*cams)/(gain-(1-ETA**2))
 return dict(spindle_mu=mu,spindle_support_cam_reactions_N=cams,max_cam_slope=vmax,
    gear_support_N_per_sun_Nmm=gb,rear_sun_ground_reaction_lever_upper=cb_s,
    gearhead_Nmm=.30+T*(1+Ksun),all_power_mesh_pessimism_Nmm=.30+rough*(1+Ksun),
    margin_to_18=18-(.30+T*(1+Ksun)),sun_mesh_Nmm=T,pin_bending_MPa=a['circular_pin_nominal_cantilever_stress_MPa']*T/ts0,
    evidence='Conditional efficiency, no circulating torque/preload; complete sun carrier free body.')
def main():
 return dict(label='exploratory',rows={str(mu):{p:run(p,mu) for p in ['primary','pilot']} for mu in [.023,.23]})
if __name__=='__main__':print(json.dumps(main(),indent=2))
