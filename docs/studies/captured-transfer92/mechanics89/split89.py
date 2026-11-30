"""Take 90's same-axis split-idler trial. No relocated motor-can or coax efficiency credit."""
import json
from math import *
from itertools import product
import numpy as np
from scipy.optimize import brentq
from layout89 import config,e
from strength89 import tooth,loads
from eject89 import drive,t,P
from coupling89 import robust
def guide(H=0,M=0,Q=0,kap=1.,pre=0.,slot_float=.26,rollerr=.044):
 # Slot normal tangent to radius at 60 deg, not perpendicular to chord A-->B.
 # Bound both lever erosion and maximum friction moment arm from patch location.
 # Angular slot setting +/-1 degree; .027 + .024 radial clearance + .020 datum error.
 d=sqrt(3)*5.82; b=d*cos(radians(31))-.071-slot_float
 return robust(H=H,M=M,Q=Q,kap=kap,pre=pre,b=b,arm=d+.071+slot_float,rollerr=rollerr,rad=.477,delta=.36,eA=.044)
def bearing(F,wheel=48):
 rows=drive(F);n=np.max([r['normal_N'] for r in rows],axis=0);out=loads(rows);tq=max(r['gearhead_Nmm'] for r in rows)
 # Tube ring stress conservatively before cut; use .535 nominal bore and .75 journal OD.
 # Pin acyclic simply-supported over the fixed supports exterior to end bands.
 pins=[]
 for i,w in [(1,2.84),(3,1.45)]:
  fn=max(n[i-1:i+1]);s=sum(n[i-1:i+1]);L=w+.64
  # mesh locations are only <=.60 in from outside ends on first idler;
  # fixed pin carries bush END-BAND pressure, not direct tooth loads.
  nrear,nfront=out[e.names[i]];bw=.06 if i==1 else w*.1
  # Assume retained .25 housing lugs with .07 axial end clearance, accurate centerline support.
  over=.07+.25+bw;d=.75;I=pi*d**4/64
  old=e.B[i];x0=e.G[i-1][0];x1=e.G[i][1]
  try:
   e.B[i]=[(x0-.32,x0-.07),(x1+.07,x1+.32)]
   lug=loads(rows)[e.names[i]]
  finally:e.B[i]=old
  # Global pin+idler free body cancels internal bush forces. Maximum
  # beam moment at either end contact <= outer lug reaction x overhang;
  # between those points M is a linear vector. Allow distributed pressure
  # within either band with up to the bounded norm of its (no squeeze)
  # single-direction resultant; charge both to the local in-band term.
  M=over*max(lug)+bw*max(nrear,nfront)
  pins.append(dict(pin_d=d,assumed_lug_w=.25,longest_span=L,bush_end_w=bw,opposing_bush_reactions=[nrear,nfront],
     bush_end_bearing_peak_projected_MPa=max(nrear,nfront)/(bw*d),
     pin_sigma_b_upper_MPa=32*M/(pi*d**3),pin_max_shear_upper_MPa=4/3*(max(lug)+max(nrear,nfront))/(pi*d*d/4),
     pin_elastic_slope_outer_deg=degrees(M*L/(200000*I)),elastic_deflection_outer_mm=M*L**2/(8*200000*I),
     lug_R_upper_N=lug,lug_projected_upper_MPa=max(lug)/(d*.25)))
 # Provisional keys/flanges: two keys not necessarily equally loaded. Required A at stated allowables.
 shafts={}
 for key,r,ri in [('motor tube',.750,.535),('relay',.749,0.),('screw',1.50,0.)]:
  T=max(v['shaft'][key]['incoming_balance_Nmm'] for v in rows);J=pi*(r**4-ri**4)/2
  shafts[key]=dict(torque=T,ODr=r,bore_r_trial=ri,nominal_shear_MPa=T*r/J,
    required_one_key_shear_area_at_200MPa=T/(r*200),required_bearing_area_at_300MPa=T/(r*300))
 return dict(F=F,gearhead=[r['gearhead_Nmm'] for r in rows],C0=38,per_support_outer=out,
    s0_per_L415={a:38/max(out[a]) for a in ['motor tube','relay']},F3_C0a=932,F3_s0=932/F,
    normal_N=n.tolist(),pins=pins,shafts=shafts,teeth=[tooth(.16,z,w,float(nn)) for z,w,nn in zip(
      [[18,27],[27,51],[18,24],[24,wheel]],[.60,.60,1.45,1.45],n)])
def main():
 with config(straddle='split90'):
  rr=[guide(H=h,M=1.,Q=.5+.9*h,kap=1.04,pre=.20) for h in [0,.25,.50,.75,1,2,4,8]]
  calc=lambda h:guide(H=h,M=1.,Q=.5+.9*h,kap=1.04,pre=.20)
  # 37.42 to -36.82 and -35.18 to -34.58 give separate pressure planes on same hub. 
  marks=[35,41.69203998,42,42.69115852]
  rows=[bearing(f) for f in marks]
  relay42=max(rows[2]['per_support_outer']['relay']);max_eqF=42*38/relay42
  for row in rr:row['relay_reaction_upper_with_extra_losses']=relay42*row['equiv_F_for_train']/42
  return dict(label='exploratory',max_H_for_relay_C0_screen=brentq(lambda h:calc(h)['equiv_F_for_train']-max_eqF,0,3),
   max_unperturbed_F_for_relay_C0=max_eqF,split_drive=rows,gear_stations=e.G,idler_supports=e.B[1],guide_ideal=guide(),guide_no_radial_excursion_or_A_roll=guide(slot_float=0.,rollerr=0.),guide_disturbed=rr,
   at_23p96_F=brentq(lambda f:t(f)-23.96,42,70),
   max_H_for_42=brentq(lambda h:calc(h)['F']-42,0,4),max_H_for_23p96=brentq(lambda h:calc(h)['T']-23.96,0,5),
   caveat='F caps for imposed ring pressure only. No upper H/M/Q/preload or contact orientation shown for threaded crosshead; impossible to rate. Ring/guide pairs and elastic flex must be shown.')
if __name__=='__main__':print(json.dumps(main(),indent=2,allow_nan=False))
