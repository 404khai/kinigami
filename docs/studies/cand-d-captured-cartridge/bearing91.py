"""Static radial, shaft bending and dry drive on the actual dished 50T train."""
import sys,json,numpy as np
from math import *
from itertools import product
from contextlib import contextmanager
sys.path.insert(0,'base')
from layout89 import config,e
from strength89 import loads
from eject89 import drive
from scipy.optimize import brentq
FINAL=[(-35.74,-33.44),(-30.94,-28.64)]
@contextmanager
def build(bands=FINAL,rr=.999):
 old=getattr(e,'RELAY_R',None)
 try:
  with config(straddle='split90',relay_bounds=bands,wheel=50):
   e.RELAY_R=rr;yield
 finally:
  if old is None:del e.RELAY_R
  else:e.RELAY_R=old
def row(F,c0=98):
 rr=drive(F);o=loads(rr)
 axes,rd,rg=e.layout(True);dv=np.diff(axes,axis=0);dv/=np.linalg.norm(dv,axis=1)[:,None]
 M=0.;T=0.
 for r in rr:
  f=np.array(r['common_mesh_tangentials_N'])
  n=dv*tan(radians(20))+r['sign']*np.array([1,-1,1,-1])[:,None]*dv[:,::-1]*[-1,1]
  for m1,m2 in product((0,1),repeat=2):
   fs=np.array([m1*f[1]*n[1],-m2*f[2]*n[2]])
   for av,bv,(a,b,x,y) in e.coeffs(2,True,-.20):
    Q=[-av@fs,-bv@fs,*fs];xx=np.array([a,b,x,y])
    for v in xx:M=max(M,np.linalg.norm(np.maximum(0,v-xx)@Q))
  T=max(T,f[1]*rg[1],f[2]*rd[2])
 d=2*getattr(e,'RELAY_R',.749);sig=32*M/(pi*d**3);tau=16*T/(pi*d**3)
 return dict(F=F,T=[r['gearhead_Nmm'] for r in rr],relay=o['relay'],motor=o['motor tube'],static_margin=c0/max(o['relay']),s0_motor=38/max(o['motor tube']),
  independent_mesh_force_and_station_shaft_bound=dict(moment_Nmm=M,torque_Nmm=T,nominal_solid_VM_MPa=sqrt(sig**2+3*tau**2),key_min_area_at_200MPa=T/(d/2*200)))
def main():
 f=json.load(open('base/front89.json'))['single_cylindrical_pilot_box']['F_upper'];rows={}
 for name,bands,r,c0 in [('old',[(-34.41,-33.21),(-30.69,-29.49)],.749,38),('rejected_aft',[(-37.60,-35.30),(-30.94,-28.64)],.999,98),('dished',FINAL,.999,98)]:
  with build(bands,r):
   s=[row(x,c0) for x in [35.,42.692,f]]
   rows[name]=dict(bands=bands,relay_r=r,rows=s,F_at_s01p8=f*c0/max(s[-1]['relay'])/1.8,
    F_at_23p96=brentq(lambda x:max(z['gearhead_Nmm'] for z in drive(x))-23.96,40,70))
 return dict(label='exploratory',NSK='692 open: 2 x 6 x 2.3, C0r 98 N, Cr 365 N; shaft abutment d>=3.2 mm; housing Da<=4.8 mm; r<=.15 mm.',source='https://www.nsk.com/engineering/products/bearings/ball-bearings/deep-groove-ball-bearings/extra-small-ball-bearings-and-miniature-ball-bearings-metric-series/692-esm-md.html',baseline_direct_s0=98/44.564,shaft_shoulder_d=3.23,housing_shoulder_D=4.77,layouts=rows,
  caveat='Whole-face/two-sign radial statics, zero preload. Not actual fit, dish bending, preload, Hertz fatigue or installed bearing life. Rejected deep aft bearing intersects yaw flange. Gear material must transfer pressure to shaft through dished web; projected wheel and bearing overlap in x on final layout.')
if __name__=='__main__':print(json.dumps(main(),indent=2))
