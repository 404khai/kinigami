"""Reprofile staggered pair without moving bearings, holes or stationary support pads."""
from lib98 import *
import eject87 as audit
X=(-35.18,-34.58)
def geometry(b,t=23):
 # Forward idler + dished relay tooth sum remains 78, rear remains 18+27.
 # Keep the aft idler rim, common hub, dished relay and all true shaft centers.
 rel=audit.C[2];R=b['eject train root 2'][0];v=bb(b['eject train teeth 2'][0]);idc=(v[[1,2]]+v[[4,5]])/2
 for i,c,old,new in [(0,rel,51,78-t),(2,idc,27,t)]:
  od=lambda z:.08*z+.16
  root=lambda z:.08*z-.224
  n='eject train root '+str(i);q,g,m,k=b[n]
  q=(q+ring(X,root(old)-.01,root(new),*c)) if new>old else q-ring(X,root(new),od(old)+.1,*c)
  b[n]=(q,g,m,k)
  n='eject train teeth '+str(i);q,g,m,k=b[n]
  q=q-cyl((X[0]-.001,X[1]+.001),od(old)+.01,*c)
  b[n]=(q+ring(X,root(new),od(new),*c),g,m,k)
 return idc
def torque(b,F,t=23):
 original=audit.layout
 c,d,g=original(True);c[0]=audit.C[0]
 for j in (1,3):
  v=bb(b[('eject train' if j==1 else 'eject thrust mesh')+' teeth 2'][0]);c[j]=(v[1:3]+v[4:])/2
 d[1]=.08*t;g[1]=.08*(78-t);g[3]=.08*50
 audit.layout=lambda new:(c,d,g)
 audit.RELAY_R=.999
 audit.G=[(-37.42,-36.82),(-35.18,-34.58),(-32.80,-31.35),(-32.80,-31.35)]
 audit.B[0]=[(-38.81,-37.61),(-36.66,-35.46)];audit.B[1]=[(-37.42,-37.36),(-34.64,-34.58)];audit.B[2]=[(-35.74,-33.44),(-30.94,-28.64)]
 try:return [audit.run(F=F,R=3.125,sg=s,new=True,edges=True) for s in (-1,1)]
 finally:audit.layout=original
