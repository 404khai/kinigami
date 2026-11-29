"""Reduced beam/face-contact sensitivity for an actual table equilibrium, not rigid sweep credit."""
from math import *
from itertools import product
import sys,json
import numpy as np
sys.path.insert(0,'base')
from pressure85 import bem
def beam(P,a,b,loc=0):
 # Pin simply supported at -a and b; journal Ø1 until t=±1.5, then Ø3
 # across roller. Integrate M/EI exactly (piecewise linear curvature).
 L=a+b;R=P*(b-loc)/L;nodes=sorted(set([-a,-1.5,loc,0.,1.5,b]))
 v=d=0.;sm=ym=None
 for lo,hi in zip(nodes,nodes[1:]):
  I=pi*(3 if abs((hi+lo)/2)<1.5 else 1)**4/64;z=hi-lo;E=200000
  k=(R*(lo+a)-P*max(0,lo-loc))/(E*I);h=(R-(P if lo>=loc else 0))/(E*I)
  d+=v*z+k*z*z/2+h*z**3/6;v+=k*z+h*z*z/2
  if hi==0:sm=v;ym=d
 s0=-d/L
 return dict(mid_slope_rad=sm+s0,mid_d_mm=ym+a*s0,reactions=[R,P-R],max_journal_bending_MPa=32*max(R*(a-1.5),(P-R)*(b-1.5))/pi)
def main():
 w=json.load(open('base/load85.json'))['cases']['0.0']['cage45_table'];F=w['F'];P=w['normals']['wall0'];pr=sin(radians(3))+.23*cos(radians(3))
 # Project axial wall normal plus its adverse radial friction onto sleeve normal.
 # Other force/couple resultants at center have no transverse lever in this slice.
 # This does not assign wall friction to both signs at once.
 pair=[beam(P*pr,a,b) for a,b in product([2.99,3.20],repeat=2)]
 q=max(abs(r['mid_slope_rad']) for r in pair);diff=.005
 # A relative sleeve roll of beta about x tilts its surface normal across
 # local tangential width at 3-degree pressure slope. beta is prescribed ONLY
 # as allowed angular error, not inferred from a pair of unmodeled contacts.
 rows=[]
 for dd in [0,.00050,.001,.005]:
  beta=atan(dd/6.25);eff=degrees(q+asin(sin(beta)*cos(radians(3))))
  r=bem(F,eff,48,shift=.045);rows.append(dict(differential_mm=dd,lever_mm=6.25,projected_deg=eff,pressure=r))
 threshold=json.load(open('base/pressure85.json'))['centered_tilt_1000MPa_deg']['48']
 return dict(label='exploratory',table_wrench=w['w'],P_wall=P,roller_sleeve_load=F,normal_projected_wall_force=P*pr,
   beam_point_central=pair,full_transverse_wall_load_screen=beam(P*sqrt(1+.23**2),3.2,2.99),
   centered_form_free_1GPa_comparison_deg=threshold,tangent_mismatch_at_6p25_before_support_twist=6.25*tan(radians(threshold)-q),
   rows=rows,scope='No link from external wrench to differential sleeve roll, slot-wall pressure center or flex of relieved cheeks; these are conditional loaded skew trials, not a universal angle.')
if __name__=='__main__':print(json.dumps(main(),indent=2,allow_nan=False))
