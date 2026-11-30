"""Take 98 overlays only: immutable Take 94 geometry and pose definitions."""
import os,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
BASE=ROOT.parent/'keyed-saddle94'
sys.path.insert(0,str(ROOT))
sys.path.insert(0,str(BASE))
os.chdir(BASE)
from survey94 import *
def emit(n,d):
 assert d['label']=='exploratory'
 (ROOT/(n+'.json')).write_text(json.dumps(d,sort_keys=True,indent=2,allow_nan=False)+'\n')
def xpr(x,p):
 from scipy.spatial import ConvexHull
 return hull([[a,*v] for a in x for v in p])
def blade(x,start,end,w):
 a=np.array(start);z=np.array(end);d=z-a;t=np.array([-d[1],d[0]])/np.linalg.norm(d)*w/2
 return xpr(x,[a+t,a-t,z+t,z-t])
def overlap(q,z):
 if not cand(bb(q),bb(z)):return 0.
 return max(0.,(q^z).volume())
def sx(q,dx):return q.translate([dx,0.,0.])
def linear_sweep(q,dx):
 from servicepath94 import sweep
 return sweep(q,[dx,0,0])
def hits(q,m,threshold=1e-7):
 return {n:round(v,8) for n,z in m.items() if (v:=overlap(q,z))>threshold}
