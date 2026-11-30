"""Continuous path-of-contact screens, standard zero-shift 20 degree spur reference geometry."""
import json
from math import *
pa=radians(20)
def extr(m,z1,z2):
 r1=m*z1/2;r2=m*z2/2;a=r1+r2;pb=pi*m*cos(pa)
 hi=lambda r:sqrt((r+m)**2-(r*cos(pa))**2)
 span=hi(r1)+hi(r2)-a*sin(pa)
 return dict(module=m,teeth=[z1,z2],center=a,nominal_path_ratio=span/pb,
  min_base_tangent_mm=[a*sin(pa)-hi(r2),a*sin(pa)-hi(r1)],
  pinion_max_allowed_form_radius=hypot(r1*cos(pa),a*sin(pa)-hi(r2)),
  standard_rack_min_x_for_no_undercut=[1-.5*z*sin(pa)**2 for z in (z1,z2)])
def internal(tip):
 m=.14;p=14*m/2;R=56*m/2; a=R-p; rp=p*cos(pa);rr=R*cos(pa)
 lo=sqrt(tip**2-rr**2)-a*sin(pa);hi=sqrt((p+m)**2-rp**2);pb=pi*m*cos(pa)
 return dict(annulus_tip_R=tip,minimum_pinion_base_tangent_mm=lo,
  standard_tip_attempts_below_base=lo<0,max_pinion_form_R_if_no_undercut=hypot(rp,max(lo,0)),
  min_annulus_R_no_negative_tangent=hypot(rr,a*sin(pa)),
  ratio_if_flanks_exist=(hi-lo)/pb,full_conjugate_path_possible=lo>=0 and hi-lo>pb)
def main():
 return dict(label='exploratory',external=[extr(.14,16,26)]+[extr(.16,*z) for z in [(18,27),(27,51),(18,24),(24,48)]],
  internal=[internal(tip) for tip in [3.78,3.85]],max_large_planet_sweep=2.94+(26+2)*.14/2,
  ring_root_R=(56+2.5)*.14/2,case_R=5.01,
  note='Geometric line-of-action only. No claim on root fillet, swept cutter, as-made backlash, modded efficiency, contact or beam strength.')
if __name__=='__main__':print(json.dumps(main(),indent=2))
