"""Ideal surfaces for forces; independently screen frozen faceted solids along actual relative paths."""
from math import *
from itertools import product
import json,sys
import numpy as np
from scipy.optimize import linprog,brentq
sys.path.insert(0,'base')
import head86 as h
mu=.23; d=3.5; R=5.1; az=300
er=np.array(h.at(1,az)); s=R-4.30/cos(radians(20))
def loaded(n=30.,x=-1.4,nut_side=0.):
 # Guest coordinates about its own ball-pattern origin. Centroid of annular
 # pressure is realized with three nonnegative axial patches at radius 6.15.
 p=20+mu*n;cop=6.10;rs=np.array([-4.95,2.23])@er
 m=-((d-x+mu*(R-s))*n-(cop-s)*p)
 # Variables: screw, ring, ring shear, pilot normal, pilot x*normal, ring cop*push.
 # Add any 2-D projected radial reactions at either edge of the entire bush stack.
 # Each true moving guide contact contributes |h|<=normal, and axial sliding drag.
 # Independent ± signs allow convex combinations; ignore orthogonal/roll
 # constraints, allow all guide friction at any radial position in the full OD.
 # This is an OUTER relaxation -> minimum screw demand is a lower bound.
 cols=[[1,0,0,0,0,-rs],[ -1,1,0,s,0,0],[0,0,1,.7,-1,-(d+.7)],
       [0,-mu,-1,d+mu*(R-s),0,0],[0,0,0,-1,0,0],[0,0,0,-1,0,1]]
 for g,sg,r in product([-10.90,-1.50],[-1,1],[-2.91-.471,5.82+.471]):
  cols.append([-mu,0,0,0,sg,g*sg+mu*r])
 # For the sensitivity only, permit a lateral screw reaction budget at
 # the nut; no radial-drag or torque penalty. A free thread bending couple
 # would be yet another unknown load path, NOT covered by this bound.
 for loc,sg in product([-26.24+d+.60,-24.46+d+.60],[-1,1]):
  cols.append([0,0,0,0,sg,loc*sg])
 A=np.array(cols).T
 U=[]
 def le(*pairs):
  a=np.zeros(len(cols))
  for i,k in pairs:a[i]=k
  U.append(a)
 for si in (-1,1):le((2,si),(1,-mu));le((5,si),(1,-6.32))
 le((4,-1),(3,-2))
 lim=np.zeros(len(cols));lim[-4:]=1;U.append(lim)
 ub=np.r_[np.zeros(len(U)-1),nut_side]
 res=linprog([1,0,0,0,0,0]+[0]*(len(cols)-6),A_eq=A,b_eq=[0,20,-n,-m,0,0],A_ub=U,b_ub=ub,
             bounds=[(0,None),(0,None),(None,None),(0,None),(None,0),(None,None)]+[(0,None)]*(len(cols)-6),method='highs')
 assert res.success
 wrench=[-20,*(n*er),0,*(-m*er[::-1]*[1,-1])]
 # Dual feasibility (including bound prices on variables fixed to one sign).
 obj=np.r_[1.,np.zeros(len(cols)-1)]
 dual_resid=np.linalg.norm(obj-A.T@res.eqlin.marginals-np.array(U).T@res.ineqlin.marginals-res.lower.marginals-res.upper.marginals,ord=np.inf)
 dual_val=np.array([0,20,-n,-m,0,0])@res.eqlin.marginals+ub@res.ineqlin.marginals
 assert dual_resid<1e-9 and max(res.ineqlin.marginals)<1e-12 and abs(dual_val-res.fun)<1e-9
 # Relative to translated guest origin; moment axis X cross er.
 return dict(nut_side_allowance=nut_side,pilot_x=x,pilot_normal=n,level_guest_shift=s,guest_advance=d,ring_CoP=cop,
  feasible_guest_ring_push_N=p,external_wrench=wrench,table_abs_moment_limits=[46*.6867,50.8*.6867,hypot(50.8,46)*.6867],
  ring_push_lower_any_contact_distribution=(20+mu*n)/(1+mu*mu),
  lower_screw_thrust_floating_nut_projected_LP=res.fun,relaxed_solution=res.x.tolist(),
  guest_moment_balance_residual=m+(d-x+mu*(R-s))*n-(cop-s)*p,
  screw_projection_mm=rs,LP_dual_lower=dual_val,LP_dual_residual=dual_resid,
  after_pilot_clears_unsupported_lateral_deficit_N=n-mu*20)
def footprint():
 # Extreme radial distance of disk intersect 6 half planes, then translate.
 # Max over each circular arc is at its endpoints or +er. On a flat segment
 # the norm is convex, so only endpoints matter. Check every corner as well.
 dirs=np.array([h.at(1,a+u) for a in h.PH for u in (-40,40)])
 pts=[4.60*er];H=4.30;RR=4.60
 for i,u in enumerate(dirs):
  for sg in [-1,1]:pts.append(H*u+sg*sqrt(RR**2-H**2)*u[::-1]*[-1,1])
  for v in dirs[i+1:]:
   mat=np.array([u,v])
   if abs(np.linalg.det(mat))>.001:pts.append(np.linalg.solve(mat,[H,H]))
 pts=[p for p in pts if np.linalg.norm(p)<=RR+1e-10 and (dirs@p).max()<=H+1e-10]
 radius=max(np.linalg.norm(p+s*er) for p in pts)
 assert abs(radius-R)<1e-12
 return dict(max_clipped_and_shifted_radius=radius,limiting_pilot_radius=R,
             contact_point_body_yz=((R-s)*er).tolist())
def survey():
 b=h.Book();h.local(b)
 fixed=h.phase('EJECT',0);guest={n:v[0] for n,v in b.items() if v[1]=='guest'}
 # One enclosing convex swept body for each guest part and each straight segment.
 # Coordinates (ring advance; guest advance; transverse offset). Specified paths
 # test admissibility; they do not impose constraints or supply force.
 routes={'straight':[(0,0,0),(.6,0,0),(8.1,7.5,0)],
         'pilot_branch':[(.6,0,0),(4.1,3.5,0),(4.1,3.5,s),(4.2,3.6,s)]}
 rows={}
 for name,points in routes.items():
  stages=[]
  for lo,hi in zip(points,points[1:]):
   gaps=[];touch=[];question=[]
   for n,ob in guest.items():
    for moving in [False,True]:
     def rel(pt):return np.r_[pt[1]-(pt[0] if moving else 0),pt[2]*er]
     a,z=rel(lo),rel(hi)
     sweep=ob.translate(a) if np.linalg.norm(a-z)<1e-12 else (ob.translate(a)+ob.translate(z)).hull()
     for k,(q,g,*_) in b.items():
      if g in ['guest','yaw'] or (g=='eject')!=moving:continue
      oth=q.translate(fixed[g]);gap=float(sweep.min_gap(oth,.5))
      if n=='guest eject boss' and k=='annular ejector':
       touch.append([n,k,'opposed planes; parallel offset >=0']);continue
      if k=='pilot' and n=='guest tri-flat pin' and name=='pilot_branch' and hi[2]>0:
       touch.append([n,k,'six-plane projection, designated terminal contact']);continue
      if gap<1e-8:question.append([n,k,round((sweep^oth).volume(),9)])
      else:gaps.append((gap,n,k))
   stages.append(dict(end=list(hi),non_designated_min=min(gaps),working=touch,
                      hull_requires_refinement=question,pairs=len(gaps)+len(touch)+len(question)))
  rows[name]=stages
 # A side shift toward the head station opposite the ball at clock 300 was
 # previously guessed. It is not a valid pilot contact pose: ball hits ring first.
 e=4.1;v=h.phase('EJECT',e/8.10)
 obs=b['guest ball and stem 300'][0].translate(np.r_[d,-s*er])
 conflicts={name:(obs^b[name][0].translate(v['eject'])).volume() for name in ['annular ejector','pushrod 300']}
 azr=atan2(2.90,4.25);theta=radians(8.)
 Q=np.array([[1,0,0],[0,cos(azr),-sin(azr)],[0,sin(azr),cos(azr)]])
 Rot=Q@np.array([[cos(theta),sin(theta),0],[-sin(theta),cos(theta),0],[0,0,1]])@Q.T
 C=np.array([1.75+.70+6.32*tan(theta),0,0])
 part=b['guest tri-flat pin'][0].transform(np.column_stack((Rot,C-.70*Rot[:,0])))
 tilted={k:{'overlap_mm3':max(0.,(part^b[k][0].translate(fixed[b[k][1]])).volume()),'gap_mm':part.min_gap(b[k][0].translate(fixed[b[k][1]]),1.)} for k in ['pilot','rail-free cage']}
 return dict(tilted_8deg_oblique_1p75mm=tilted,routes=rows,opposite_shift_invalid_mm=s,opposite_shift_overlaps_mm3=conflicts,
   straight_terminal_pin_ahead_of_plate_mm=7.50-6.76,straight_terminal_ball_ahead_mm=7.5-1.5,
   ideal_straight_ring_push_N=20,straight_neutral_guest_path_no_dynamic_guarantee=True)
def main():
 geom=survey()
 return dict(label='exploratory',geometry=geom,ideal_footprint=footprint(),loaded=loaded(),
  min_lateral_nut_reaction_to_allow_35_N=brentq(lambda h:loaded(31.5,-.1,h)["LP_dual_lower"]-35.,8.,9.),
  adverse_table=[loaded(31.5,-.1,m) for m in (0.,1.,2.,4.,8.)])
if __name__=='__main__':print(json.dumps(main(),indent=2,allow_nan=False))
