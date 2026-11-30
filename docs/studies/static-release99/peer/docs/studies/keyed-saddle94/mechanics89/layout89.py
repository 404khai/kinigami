"""Restore frozen 87 calculator globals after an independent layout trial."""
from contextlib import contextmanager
import numpy as np,sys
sys.path.insert(0,'base')
import eject87 as e
@contextmanager
def config(angle=90,straddle=False,relay_bounds=None,wheel=48):
 B,C,G,layout=e.B,e.C,e.G,e.layout
 try:
  e.B=list(B);e.C=C.copy()
  if straddle:e.B[0]=[(-38.61,-37.41),(-34.515,-33.315)]
  if straddle=="split90":
   e.B[0]=[(-38.61,-37.41),(-36.66,-35.46)]
   e.B[1]=[(-37.42,-37.36),(-34.64,-34.58)]
   e.G=[(-37.42,-36.82),(-35.18,-34.58),*G[2:]]
  if relay_bounds is not None:e.B[2]=relay_bounds
  e.C[0]=e.C[2]+8.28*e.vec(angle)
  if wheel!=48:
   def layout50(new):
    axes,d,g=layout(new);assert new
    g[3]=wheel*.08;v=axes[2]-axes[4];L=np.linalg.norm(v);v/=L
    a=d[3]+g[3];b=d[2]+g[2];x=(a*a-b*b+L*L)/(2*L)
    axes[3]=axes[4]+x*v+np.sqrt(a*a-x*x)*v[::-1]*[-1,1]
    return axes,d,g
   e.layout=layout50
  yield
 finally:e.B=B;e.C=C;e.G=G;e.layout=layout
