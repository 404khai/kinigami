"""Re-clocked pressure-to-pin lever. Frozen support loss coefficients, new cam/gear loads."""
from math import *
import json,numpy as np
from cam89 import bound,cell,rise,A
from strength89 import tooth
qs=json.load(open('base/selector85.json'))['dormant_seated_dog_axial_cone_allowance_N'];mu=.23
def v(a):return np.array([cos(radians(a)),sin(radians(a))])
def solve(part,clock,ang,offset=.245,lever=None,overhang=4.,project=False):
 z,sg=(14.65,1) if part=='primary' else (14.18,-1)
 pin=13.50*v(clock)-(0 if part=='primary' else .410)*v(clock+90)
 rv=[14.12*v(ang)+(z+sg*h)*v(ang+90) for h in [.90,1.0]]
 e=max(np.linalg.norm(p-pin) for p in rv)+.06 if lever is None else lever
 e_l1=(max(sum(abs((pt-pin)@v(axis)) for axis in [ang,ang+90]) for pt in rv)+sqrt(2)*.06) if project else None
 cam=bound(part,mu,offset,dwell=qs,lever=e,overhang=overhang,e_l1=e_l1)['upper_Nmm'];old=json.load(open('base/selector87.json'))['frozen_adverse'][part]
 dry=json.load(open('base/selector_dry87.json'))['rows']['0.23'][part];q=max(cell(i/1024,(i+1)/1024,part,mu,offset,0,.14,qs,1.90,2.15,e,overhang,e_l1)['active_axial'] for i in range(1024))
 cs=old['one_planet_sun_N']/old['sun_mesh_Nmm'];cr=old['one_planet_ring_N']/old['sun_mesh_Nmm']
 kp=old['planet_journal_loss_Nmm']/old['sun_mesh_Nmm'];KS=old['source_sun_bush_loss_Nmm']/old['sun_mesh_Nmm']
 gb=dry['gear_support_N_per_sun_Nmm'];vmax=dry['max_cam_slope'];K=(vmax+mu)/(1-mu*vmax);kc=1+2*(13.80-13.18)/(19.17-13.80)
 cams=(q*hypot(1,K)+qs*hypot(1,mu))*kc;out={}
 for m in [.023,.23]:
  gn=1+(7.5-1)*.84**2-7.5*old['relative_spin_per_input']*kp-m*.75*gb
  ts=(cam+m*.75*cams)/gn;Fn=[cs*ts,cr*ts];L1=12.13-10.99;L2=12.13-11.62;E=200000.;d=.78;EI=E*pi*d**4/64;M=Fn[0]*L1+Fn[1]*L2
  # Upper rear & front bearing reactions given only norm envelopes on separated loads.
  # Fraction at rear = 1/2(K+1) when load to left of both; station ordering may reverse for cams;
  # signed projection endpoints used separately for arbitrary force directions.
  def lever(a,b,z,i):return abs(((b-z),(z-a))[i]/(b-a))
  from itertools import product
  bb=[]
  for i in (0,1):
   kcam=max(lever(a,b,z,i) for a,b,z in product([12.60,13.80],[19.17,20.37],[13.18,18.65]))
   kr=max(lever(a,b,z,i) for a,b,z in product([12.60,13.80],[19.17,20.37],[11.62,12.10]))
   ks=max(lever(a,b,z,i)*(bb-zs)/(bb-z) for a,b,z,bb,zs in product([12.60,13.80],[19.17,20.37],[10.66,10.98],[12.15,12.49],[10.99,11.55]))
   bb.append(ks*Fn[0]+kr*Fn[1]+kcam*cams/kc)
  out[str(m)]=dict(gearhead=.30+ts*(1+KS),allpower_through_two=.30+(cam+m*.75*cams)/(gn-1+.84**2)*(1+KS),
    sun=ts,cam=cam,bearing_sum_upper=ts*gb+cams,per_spindle_bearing_upper=bb,
    full_load_mesh_normals=Fn,teeth=[tooth(.14,[16,26],.56,Fn[0]),tooth(.14,[14,56],.48,Fn[1],True)],
    pin_mean_shear=sum(Fn)/(pi*d*d/4),pin_nominal_bending_MPa=32*M/(pi*d**3),
    max_pin_slope_deg=degrees(sum(f*l*l for f,l in zip(Fn,[L1,L2]))/(2*EI)),
    max_pin_deflection=(Fn[0]*L1**3/3+Fn[1]*L2**2*(3*L1-L2)/6)/EI)
 return dict(remote_pin=pin.tolist(),pressure_band=[p.tolist() for p in rv],lever_max_with_reserve=e,lever_l1_with_reserve=e_l1,overhang=overhang,selector_clock=ang,pin_clock=clock,rows=out)
def main():
 # Check a calculation-identical case before changing the lever.
 for p in ['primary','pilot']:
  ev=solve(p,111,30,lever={'primary':7.6002,'pilot':7.4166}[p]+.06)['rows']['0.23']['gearhead']
  assert abs(ev-json.load(open('base/selector_dry87.json'))['rows']['0.23'][p]['gearhead_Nmm'])<1e-10
 return dict(label='exploratory',refined_directed={p:solve(p,c,30,project=True,overhang=2.0) for p,c in [('primary',93),('pilot',75)]},narrower_primary_at_0p22=solve('primary',93,30,offset=.22),rejected_111=solve('primary',111,30),trial={p:solve(p,c,30) for p,c in [('primary',93),('pilot',75)]},
   scope='14.12 mm local center, axial overhang <=4 mm, body-to-pinnose axial/collar line unchanged, no added bridge drag. Qualify pad/fork/tube deflection first.')
if __name__=='__main__':print(json.dumps(main(),indent=2,allow_nan=False))
