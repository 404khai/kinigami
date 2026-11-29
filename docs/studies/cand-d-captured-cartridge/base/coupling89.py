"""Bounding feedback in a non-redundant guide with a residual lateral nut load."""
from math import *
import json
import numpy as np
from scipy.optimize import brentq
from eject89 import k,EC,A,COP,P,MU,t
def robust(L=14,H=0,M=0,Q=0,kap=1.,pre=0.,delta=.36,T=t,b=5.82*sqrt(3),eA=0.,Mroll=0.,arm=None,rad=.471,rollerr=0.,station=(-26.24,-16.36),front=-1.58):
 # H bounds nut side force in any direction; M transverse free couple; Q
 # EXTRA thread torque over kF (must be characterized for H, tilt, preload).
 # pre bounds sum independent squeeze/breakaway equivalent normal, incl B.
 # All side/couple moments are in physical N, Nmm, keyed reactions normal to travel.
 if arm is None: arm=b
 ae=float(np.linalg.norm(EC-A))+eA;ecc=float(np.linalg.norm(EC-COP))
 lever=max(abs(x-front) for x in station)
 # Slot reaction hB <=(kF+Q+H*ae+Mroll)/b; actual B normal <= |hB|+pre
 # A stations n_i<=kap*|R_i|+pre_i; M about front <=P*ecc+mu*N*(ae+rad)
 # +H*lever+M+mu*b*nB+delta*|hB|. sum |R_i|<=2 |Rrear|+H+|hB|.
 fac=kap+1+2*kap*(MU*arm+delta)/L
 fb=2*kap*MU*(ae+rad)/L+fac*(k*MU+rollerr)/b
 base=kap*(2*(P*ecc+H*lever+M)/L+H)+fac*(k*P+Q+H*ae+Mroll)/b+pre*(1+2*kap*MU*arm/L)
 assert fb<1
 N=base/(1-fb);F=P+MU*N
 # Conservative sum of screw radial bearing load increases (two-point support).
 # For rings/bushes at both band extremes and the entire nut x interval.
 ground=max((abs(x-a)+abs(x-bb))/(bb-a) for x in station for a in [-36.95,-36.69] for bb in [-27.56,-26.33])
 ext=Q+MU*1.50*(ground*H+2*M/(36.69-27.56))
 # old drive homogeneous after subtraction of 0.30 input drag; an extra
 # output torque is identical to an incremental equivalent axial load in its torque balance.
 eqF=F+ext/(k+MU*3.125)
 return dict(H=H,M=M,Q=Q,kap=kap,preload_equiv_N=pre,L=L,feedback=fb,guide_normal_upper=N,F=F,thread_torque_upper=k*F+Q,
    screw_extra_torque=ext,extra_screw_radial_reaction_sum=ground*H+2*M/(36.69-27.56),equiv_F_for_train=eqF,T=T(eqF),
    slot_transverse_N=(k*F+Q+H*ae+Mroll+rollerr*N)/b)
def main():
 rows=[robust(H=h,M=1.,Q=.5+.9*h,kap=1.04,pre=.20) for h in [0,.25,.5,1,2,4,8]]
 v=lambda h:robust(H=h,M=1.,Q=.5+.9*h,kap=1.04,pre=.20)
 upper=(20+MU*hypot(25,40)*.6867)/(1-MU**2)
 return dict(label='exploratory',ideal=robust(),disturbed=rows,
   H_breaks_42=brentq(lambda h:v(h)['F']-42,0,4),
   H_breaks_torque_comparison=brentq(lambda h:v(h)['T']-23.96,0,4),
   original_dry_sliding_collar_Friction_at_42=MU*42,
   box_upper_ring_pressure_one_cylindrical_pilot_pure_axial_slide=upper,
   restrictions='A/B sole active guide. Q is an explicit extra thread contact torque bound, not implied by H; arbitrary rigid nut couple, binding or unbounded preload invalidates result.')
if __name__=='__main__':print(json.dumps(main(),indent=2,allow_nan=False))
