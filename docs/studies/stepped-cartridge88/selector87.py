"""Dry cam equilibrium, then stepped-planet relative-frame power and support balance."""
from math import *
import sys,json
sys.path.insert(0,'base')
from selector85 import bound,cell,rise,A
MU=.23;ETA=.84;I=1+(26/14)*(56/16)
qs=json.load(open('base/selector85.json'))['dormant_seated_dog_axial_cone_allowance_N']
def solve(part,offset,dorm=qs,W=1.90,l1=2.15,infl=1.,span=(11.02,12.07),eta=.84):
 cam=bound(part,MU,offset,dwell=dorm,W=W,l1=l1)
 # Bound cam transverse load anywhere on ramp, independently of max torque.
 q=max(cell(j/1024,(j+1)/1024,part,MU,offset,0,.14,dorm,W,l1)['active_axial'] for j in range(1024))
 s=2.62*1.5/A/(5.44-2.62);kn=(s+MU)/(1-MU*s)
 carrier_cam_side=q*hypot(1,kn)+dorm*hypot(1,MU)
 # One planet may carry the entire load; no preload or torque circulation.
 # Use sun torque delivered to gear mesh as unknown, not gearhead torque.
 # Tangential force on the large planet cannot exceed Ts/rs; on the small
 # planet <= Fs*26/14 for positive input power and resisting journal drag.
 cs=infl/(1.12*cos(radians(20)));cr=(26/14)*cs
 # Signed face load statics: sum of norms <= triangle bound even with
 # tangential forces aligned. Both forces within sleeve support interval.
 # Require equivalent bearing pressure bands covering [11.02,12.07].
 def lever(x,a,b):return (abs(x-a)+abs(x-b))/(b-a)
 cp=cs*lever(10.99,*span)+cr*lever(12.10,*span)
 # Include independent carrier arm bending moments from the two planes.
 cb=cs*lever(10.99,13.80,19.17)+cr*lever(11.62,13.80,19.17)+cs*lever(12.15,13.80,19.17)
 # Cams lie between stations, allowing .30 mm overhang at the outer end.
 kcam=1+2*.30/(19.17-13.80)
 kpin=MU*.39*cp;kc=.023*.75*cb
 speed_rel=(16/26)*(1-1/I)
 # Relative sun power is (I-1)*Ts per unit carrier speed; >=eta^2
 # transfer to annulus in the carrier frame, deduct 100% of pin losses
 # even though some would otherwise have gone into second mesh losses.
 # External output torque = Ts + reaction on grounded ring, before
 # carrier-ground drag; neglect positive return moment from sun/carrier bush.
 gain=1+(I-1)*eta**2 - I*speed_rel*kpin-kc
 assert gain>0
 ts=(cam['upper_Nmm']+.023*.75*kcam*carrier_cam_side)/gain
 gh=.30+ts*(1+MU*.55*cs)
 rootbend=ts*(cs*(12.13-10.99)+cr*(12.13-11.62))
 rough_gain=I*eta**2-I*speed_rel*kpin-kc
 rough_gh=.30+(1+MU*.55*cs)*(cam['upper_Nmm']+.023*.75*kcam*carrier_cam_side)/rough_gain
 return dict(inflation=infl,planet_pressure_planes=list(span),pessimistic_all_power_two_mesh_Nmm=rough_gh,
    dry_gearhead_eff_at_rated_motor=gh/(.156*256),pin_root_nominal_section_modulus_mm3=pi*.39**3/4,
    sun_torque_sleeve_torsional_stress_MPa=2*ts*.55/(pi*(.55**4-.455**4)),
    cam_upper=cam['upper_Nmm'],guide_feedback=cam['enclosure_feedback'],guide_and_pin_at_cam_peak=cam['at_cell'],
    max_ramp_axial=q,transverse_cam_N=carrier_cam_side,gearhead_Nmm=gh,margin_to_18=18-gh,
    sun_mesh_Nmm=ts,one_planet_sun_N=cs*ts,one_planet_ring_N=cr*ts,
    source_sun_bush_loss_Nmm=MU*.55*cs*ts,planet_journal_loss_Nmm=kpin*ts,
    carrier_brg_loss_Nmm=kc*ts+.023*.75*kcam*carrier_cam_side,carrier_total_reaction_N=cb*ts+kcam*carrier_cam_side,
    one_planet_bore_reaction_sum=cp*ts,planet_pin_root_moment_Nmm=rootbend,
    circular_pin_nominal_cantilever_stress_MPa=4*rootbend/(pi*.39**3),available_gear_torque_gain=gain,relative_spin_per_input=speed_rel)
def main():
 return dict(label='exploratory',ideal_ratio=I,pitch_center_mm=.14*(16+26)/2,planet_tip_sweep_R=.14*(16+26)/2+.14*(26+2)/2,
  case_outer_R=5.01,assumed_two_mesh_eta=ETA,dormant_load=qs,
  frozen_offset=.245,frozen_adverse={part:solve(part,.245,infl=1/ETA,span=(11.13,11.96)) for part in ['primary','pilot']},
  rows={str(o):{part:solve(part,o) for part in ['primary','pilot']} for o in [.46,.25,.245,.20,.12]})
if __name__=='__main__':print(json.dumps(main(),indent=2,allow_nan=False))
