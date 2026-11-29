"""Same-load pilot/exit analysis: crosshead guide closure is not guest guidance."""
from math import *
import json,numpy as np
from scipy.optimize import brentq
from bearing91 import build
from eject89 import drive,MU,k,EC,A
from split89 import guide
from separation87 import loaded,footprint,survey
import separation87
from package91 import head92
def broad(h=0.,q=0.,m=0.,pre=0.,kap=1.):
 p=(20+MU*hypot(25,40)*.6867)/(1-MU**2);g=MU*p
 d=sqrt(3)*5.82;b=d*cos(radians(31))-.071-.26;arm=d+.071+.26
 ae=np.linalg.norm(EC-A)+.044;ecc=np.linalg.norm(EC)+6.32;L=14.
 D=1+kap+2*kap*(MU*arm+.36)/L
 fb=2*kap*MU*(ae+.477)/L+D*(k*MU+.044)/b
 # Ring torsion/ring shear allowed simultaneously, plus transverse side load
 # at the worst nut overhang (whole travel) and extra resisting thread couple.
 base=kap*(2*(p*ecc+g*(8.20+1.94)+h*(26.24-1.58)+m)/L+g+h)
 base+=D*(k*p+(6.32+5.82+.044)*g+h*ae+q)/b+pre*(1+2*kap*MU*arm/L)
 n=base/(1-fb);f=p+MU*n
 hull=max((abs(x-a)+abs(x-bb))/(bb-a) for x in [-26.24,-16.36] for a in [-36.95,-36.69] for bb in [-27.56,-26.33])
 extra=q+MU*1.5*(h*hull+2*m/(36.69-27.56))
 eff=f+extra/(k+MU*3.125)
 return dict(H=h,M=m,Q=q,pre=pre,kap=kap,N=n,F=f,drive_equivalent_F=eff,
  T=[z['gearhead_Nmm'] for z in drive(eff)])
def main():
 separation87.h=head92
 geom=survey();local=loaded(31.5,-.1);cap=.23*20
 with build():
  ideal=broad();breakh=brentq(lambda h:max(broad(h,.9*h)['T'])-23.96,0,2)
  rows=[broad(h,.9*h) for h in [0,.25,.50,.75,1.]];dist=[broad(h,.5+.9*h,1.,.2,1.04) for h in [0,.75,2.]]
  branch=[guide(H=h,M=1.,Q=.5+.9*h,kap=1.04,pre=.20) for h in [0,.75,2.]]
 return dict(label='exploratory',finite_head92=geom,ideal_footprint=footprint(),table_witness=local,table_wrench_components_limits=[20,25*.6867,40*.6867,*local['table_abs_moment_limits']],
   postpilot=dict(same_wrench_lateral=np.linalg.norm(local['external_wrench'][1:3]),ring_lateral_capacity=cap,unsupplied=31.5-cap,ring_roll_capacity=cap*6.32,max_table_roll=46*.6867),
   broad_ideal=ideal,broad_conditional=rows,broad_disturbed=dist,H_budget_if_only_extra_Q_eq_point9H=breakh,individual_adverse_branch_disturbed=branch,
   physical_escape_across_full_table_box=False,interpretation='Fits, tilt, finite contact orientations, pressure and redundant threaded crosshead binding remain unresolved. H is actual side force, M extra bending couple, Q extra thread torque; none is bounded by a nonfloating nut. Axial-slide equilibria of guest, then crosshead, then train; conditional upper bounds are not required forces. After pilot ends forces-only ring cannot maintain the level quasistatic same wrench; missing equilibrium is NOT a jam or a proof of dynamic escape. Need loaded 6D path/recontact after loss of pilot support.')
if __name__=='__main__':print(json.dumps(main(),indent=2))
