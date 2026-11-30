"""Nominal single-tooth screening, steel/steel and small deflection only."""
import sys,json
import numpy as np
from math import *
from itertools import product
from layout89 import config,e
from eject89 import drive
E=200000.;nu=.30;Estar=E/(2*(1-nu**2));phi=radians(20)
def tooth(m,z,w,Fn,internal=False,clip=.0):
 z1,z2=z;r1=m*z1/2;r2=m*z2/2;b1=r1*cos(phi);b2=r2*cos(phi)
 a=r2-r1 if internal else r2+r1
 lo=sqrt((3.850 if internal else r2+m)**2-b2*b2)-a*sin(phi) if internal else a*sin(phi)-sqrt((r2+m)**2-b2*b2)
 hi=sqrt((r1+m)**2-b1*b1)
 def hertz(p):
  q=(p+a*sin(phi)) if internal else (a*sin(phi)-p)
  red=1/(1/p+(-1 if internal else 1)/q)
  return sqrt(Fn*Estar/(pi*w*red))
 ft=Fn*cos(phi)
 # Lewis factor (20 degree full-depth), not AGMA YJ; does NOT qualify undercut or internal root.
 lewis=[ft/(w*m*pi*(.154-.912/n)) if not(internal and i==1) else None for i,n in enumerate(z)]
 # Required tensile-section thickness for a cantilever tooth at a provisional 500 MPa,
 # lever 2.25m from root to load, 1.5 local multiplier. Ring root requires actual section.
 return dict(teeth=z,module=m,width=w,Fn=Fn,Ft=ft,Lewis_nominal_MPa=lewis,
    root_t_req_500MPa_K1p5=sqrt(6*ft*2.25*m*1.5/(w*500)),
    pitch_pressure_MPa=hertz(r1*sin(phi)),single_tooth_full_path_edge_max_MPa=max(hertz(lo),hertz(hi)),
    pitch_at_half_effective_face_MPa=sqrt(2)*hertz(r1*sin(phi)),engagement_tangent_range=[lo,hi])
def loads(rows):
 # For each shaft bound each reaction separately (max sum need not maximize either end).
 out={};axes,rd,rg=e.layout(True)
 u=np.diff(axes,axis=0);u/=np.linalg.norm(u,axis=1)[:,None]
 for i,name in enumerate(e.names):
  end=[0.,0.]
  for r in rows:
   f=np.array(r['common_mesh_tangentials_N'])
   v=u*tan(phi)+r['sign']*np.array([1,-1,1,-1])[:,None]*u[:,::-1]*[-1,1]
   ids=list(range(max(0,i-1),min(4,i+1)))
   for mult in product([0,1],repeat=len(ids)):
    vs=np.array([(1 if k<i else -1)*v[k]*f[k]*l for k,l in zip(ids,mult)])
    for aa,bb,x in e.coeffs(i,True,-.20):
     end=[max(n,np.linalg.norm(c@vs)) for c,n in zip((aa,bb),end)]
  out[name]=end
 return out
def branch(angle,strad,F,relay_bounds=None):
 with config(angle,strad,relay_bounds):
  rows=drive(F);norm=np.max([a['normal_N'] for a in rows],axis=0)
  rr=loads(rows)
  # Idler double outer support. Each mesh normal anywhere within pad reaction span.
  # Max positive loads without reliable cancellation; beam bending/shear bound.
  pins=[]
  for idx,w in [(0,1.10),(2,1.45)]:
   f=sum(norm[idx:idx+2]);diam=.75;L=w+.64
   pins.append(dict(d=diam,Fn_sum=f,beam_bending_upper_MPa=32*(f*L/4)/(pi*diam**3),
    transverse_shear_upper_MPa=4/3*f/(pi*diam**2/4),lug_projected_bearing_upper_MPa=f/(diam*.25)))
  return dict(motor_arm_angle=angle,straddle=strad,F=F,T=[r['gearhead_Nmm'] for r in rows],per_support_outer_N=rr,
    motor_L415_static_s0=38/max(rr['motor tube']),relay_L415_static_s0=38/max(rr['relay']),
    thrust_F3_static_s0=932/F,pins=pins,
    teeth=[tooth(.16,z,w,float(n)) for z,w,n in zip([[18,27],[27,51],[18,24],[24,48]],[1.10,1.10,1.45,1.45],norm)])
def main():
 old=branch(90,False,42);new=branch(90,True,42)
 S=json.load(open('base/selector87.json'))['frozen_adverse']['primary']
 dry=json.load(open('base/selector_dry87.json'))['rows']['0.23']['primary']
 ratio=dry['sun_mesh_Nmm']/S['sun_mesh_Nmm'];f1=S['one_planet_sun_N']*ratio;f2=S['one_planet_ring_N']*ratio
 # Worst loss budget from 87 includes normal inflation and one-planet carry.
 d=.78;L1=12.13-10.99;L2=12.13-11.62;I=pi*d**4/64
 slope=(f1*L1**2+f2*L2**2)/(2*E*I)
 y=(f1*L1**3/3+f2*L2**2*(3*L1-L2)/6)/(E*I)
 # Spur reaction decomposition on planet/carrier/sun: rear sun bush fraction and
 # ring load ahead of both spindle bearings, and outboard stop cam loads. Loose triangle bound.
 g=dry['gear_support_N_per_sun_Nmm']*dry['sun_mesh_Nmm'];c=dry['spindle_support_cam_reactions_N']
 dog=[]
 for diam in [1.60,1.50]:
  f=23.63353369891652;L=4.30;ii=pi*diam**4/64
  dog.append(dict(diameter=diam,single_section_mean_shear=f/(pi*diam**2/4),bush_projected_at_0p25_MPa=f/(diam*.25),
     flange_full_2mm_MPa=f/(diam*2),flange_at_5um_MPa=f/(diam*.005),beam_stress_upper_MPa=32*(f*L/4)/(pi*diam**3),
     simply_supported_point_defl_upper=f*L**3/(48*E*ii),beam_max_transverse_shear_MPa=4/3*f/(pi*diam**2/4)))
 clear=json.load(open('base/clear85.json'))['rows'];worst=min(clear,key=lambda r:r['remaining_mm'])
 return dict(label='exploratory',old42=old,straddled_same_axes42=new,selector=dict(
   full_dry_primary_tooth_normals=[f1,f2],teeth=[tooth(.14,[16,26],.56,f1),tooth(.14,[14,56],.48,f2,True)],
   pin_root_bending_upper=dry['pin_bending_MPa'],pin_shear_mean=(f1+f2)/(pi*d*d/4),
   pin_deflection_upper_mm=y,pin_slope_upper_deg=degrees(slope),pin_edge_mismatch_across_0p48=.48*slope,
   spindle_reaction_sum_outer_N=g+c,no_possible_two_38N_C0_certificate_from_sum_upper=(g+c>76)),
   seated_dogs=dog,
   loaded_skew=dict(smallest_frozen_clearance=worst,original_clear_rows=len(clear),
    compliance_if_unchanged_budget_mm_N=worst['remaining_mm']/54.4279852471,
    slope_budget_rad_if_all_margin_over_11mm=worst['remaining_mm']/11,
    roller_1GPa_centered_shape_limit_deg=json.load(open('base/pressure85.json'))['centered_tilt_1000MPa_deg'],
    assembly_and_contact_skew_are_different=True))
if __name__=='__main__':print(json.dumps(main(),indent=2,allow_nan=False))
