from pathlib import Path
import json,sys,os
from itertools import product
from math import *
import numpy as np
ROOT=Path(__file__).resolve().parent
SRC=ROOT/os.environ.get('STOCK','frozen102b');sys.path.insert(0,str(SRC))
from package import book,poses,reg,R
from solids import cylinder,B,rx
def mesh(q):
    m=q.to_mesh64();return np.asarray(m.vert_properties)[:,:3][m.tri_verts]
def xyz(q):return np.asarray(q.to_mesh64().vert_properties)[:,:3]
def normals(q):
    p=mesh(q);n=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]);lens=np.linalg.norm(n,axis=1);ok=lens>1e-10
    return p[ok],n[ok]/lens[ok,None]
def emit(name,**data):
    (ROOT/(name+'.json')).write_text(json.dumps(dict(label='exploratory',**data),indent=2,sort_keys=True,allow_nan=False)+'\n')
def stock_mass(v):
    pkg=json.loads((SRC/'package.json').read_text());rho=pkg['rho_g_mm3']
    return sum(2.5 if m=='motor' else 6.5 if m=='cell' else q.volume()*rho[m] for q,m,_ in v.values())
def boxes(m):
    w=m*.00980665
    return [-20.,w,25*w,40*w,46*w,50.8*w,hypot(50.8,46)*w]
def drive(mu):return 23.96*108*.90*tan(atan(1/12))/tan(atan(1/12)+atan(mu))
def tx(q,M):return q.transform(M[:3])
