"""N, mm. Extremal reactions for a prescribed guest contact, not an imposed displacement."""
import sys,json
from math import *
from itertools import product
import numpy as np
from scipy.optimize import linprog,brentq
sys.path.insert(0,'base')
import eject87 as drv
from separation87 import loaded,er,h
MU=.23; EC=np.array([-4.95,2.23]); A=np.array([-5.82,0.]);P=27.245;COP=6.10*er
k=drv.run(F=1,new=True,aftdelta=-.20)['thread_Nmm']
def drive(F,edges=True,**kwargs):
 return [drv.run(F=F,new=True,aftdelta=-.20,edges=edges,R=3.125,sg=s,**kwargs) for s in [-1,1]]
def t(F):return max(a['gearhead_Nmm'] for a in drive(F))
def minimize_fixed(sense,inner,span=9.4,facets=96):
 # Single-patch basis at each of three rods and both outside axial endpoints.
 # Normal axis h points into the rod. Finite distributed pressure is granted;
 # summing gives ||h||<=n, r_contact=A-r*h/n for each elemental force.
 # Friction x force=-mu*n; h and n moments are linear. Intermediate planes
 # are enclosed by endpoint interpolation with the same friction direction.
 cols=[[1,0,0,sense*k,EC[1],-EC[0]]]; U=[];bounds=[(0,None)]
 for x,az in product([-1.5-span,-1.5],h.EP):
  y,z=h.at(5.82,az);rr=.45;j=len(cols)
  cols.extend([[-MU,0,0,0,-MU*z,MU*y],[0,1,0,-z,0,x-MU*rr],[0,0,1,y,-x+MU*rr,0]])
  bounds.extend([(0,None),(None,None),(None,None)])
  for i in range(facets):
   a=np.zeros(19);a[j:j+3]=[-cos(pi/facets) if inner else -1,cos(2*pi*i/facets),sin(2*pi*i/facets)]
   U.append(a)
 # external force on ring=-P X. Axial drag, 3 force + 3 moment balances.
 mat=np.array(cols).T;rhs=P*np.array([1,0,0,0,COP[1],-COP[0]])
 c=[1]+[0]*18
 s=linprog(c,A_eq=mat,b_eq=rhs,A_ub=U,b_ub=np.zeros(len(U)),bounds=bounds,method='highs')
 assert s.success and np.max(abs(mat@s.x-rhs))<1e-8
 dual=float(rhs@s.eqlin.marginals);res=max(abs(c-mat.T@s.eqlin.marginals-np.array(U).T@s.ineqlin.marginals-s.lower.marginals-s.upper.marginals))
 assert abs(dual-s.fun)<1e-8 and res<1e-8
 return dict(F=s.fun,dual=dual,dual_stationarity=float(res),N_each=s.x[1::3].tolist(),
             audit='inner cone static pressure allocation only' if inner else 'outer cone lower bound',
             sense=sense,T_at_F=t(s.fun))
def guide(L,delta=1.5,rod=.471,leverage=None):
 # Sole round rod at A, opposed front and back transverse contacts. One
 # bilateral tangential antirotation slot at B; no other redundant bearings.
 # N_A and N_B are magnitudes (one pressure resultant per station, no preload).
 # Tangential slot at B takes the entire screw thread torque about A.
 b=5.82*sqrt(3) if leverage is None else leverage
 e=np.linalg.norm(EC-COP);ew=np.linalg.norm(EC-A)
 # Bound rear reaction from transverse moment about A's front station.
 # F=P+mu*N; off-line drag at B; allow halfwidth and front axial noncoplanarity.
 D=2*(1+(MU*b+delta)/L)*k/b
 fb=2*MU*(ew+rod)/L+D*MU
 assert fb<1
 n=(2*P*e/L+D*P)/(1-fb);f=P+MU*n
 return dict(L=L,front_station_axial_mismatch=delta,feedback=fb,N_upper=n,F_upper=f,T_upper=t(f),
             B_reaction=k*f/b,e=e,free_nut_no_thread_side_load=True)
def main():
 old=loaded(31.5,-.1);w=loaded(31.5,-.5)
 nominal=[minimize_fixed(s,i) for s,i in product([-1,1],[False,True])]
 return dict(label='exploratory',old_lower=old['LP_dual_lower'], T_at_old_lower=[a['gearhead_Nmm'] for a in drive(old['LP_dual_lower'])],
   at_35=t(35),at_42=t(42),break_even_F=brentq(lambda F:t(F)-23.96,40,48),
   fixed_contact_minimum=nominal,
   determinate_guides=[guide(L) for L in [6.4,9.4,14.,16.,18.,20.,25.]],
   span_for_35=brentq(lambda l:guide(l)['F_upper']-35,16,30),span_for_42=brentq(lambda l:guide(l)['F_upper']-42,9,20),
   chamfer=dict(exit_axial=.30,radial=.12,remaining_wall=.12,flare_tan=.4,
     cone_drag_per_inward_N=(MU-.4)/(1+MU*.4),unaffected_x=-.5,unaffected_table_example=w['external_wrench'],
     P=20+MU*31.5,comment='An unflared interior land remains. Ring/P equilibrium is unaffected there. No force guarantee from the flare.'),
   drive_rows_at_42=drive(42), free_ring_side_capacity_N=MU*20,
   adverse_side_deficit_N=31.5-MU*20, table_max_lateral_N=hypot(25,40)*.6867,
   free_ring_torsion_capacity_Nmm=MU*20*6.32,table_roll_moment_Nmm=46*.6867,
   physical_escape_across_table_box=False,
   scope='No constrained quasi-static exit after the pilot ends. Dynamics might separate, recontact or tip; no jam claim.')
if __name__=='__main__':print(json.dumps(main(),indent=2,allow_nan=False))
