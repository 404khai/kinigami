"""Fifty inherited conditional free corridors on the final installed head and cage."""
import json,sys, numpy as np
from math import *
from functools import lru_cache
from body92 import book
import head92 as h
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/"upstream91"/"base"))
C,S,F,P="rail-free cage","slotted sleeve and skirt","V plate","guest tri-flat pin"
from clear85 import shifts
def run():
 b=book()
 # No fictitious reduction on the enlarged backing: apply both original budgets
 # truncating NONE of the backing flange; old test used two different cage ODs.
 b.put('strengthened cage',b[C][0],'cage');D='strengthened cage';J='journal endplay hull';B='fixed bridge & bush'
 b.put(J,h.union(h.zpin(-4.245,h.G0,t,.50) for t in [(-3.885,-1.455),(1.455,3.885)]),'roll')
 b.put(B,h.union(v[0] for n,v in b.items() if n.startswith(('eject bush','bush spine','bush bridge','pilot web','cage reset abutment'))))
 rules=[(S,C,(.001,.010,11,.004)),(S,D,(.012,.10,11,.010)),(S,J,(.005,.08,4.05,.004)),(S,B,(.018,.08,17,.010)),(S,F,(.018,.08,17,.010)),(D,F,(.02,.10,11,.010)),(J,F,(.02,.10,4.05,.008)),(S,P,(.030,.15,12,.012)),(D,P,(.030,.15,12,.012)),(J,P,(.030,.15,12,.010))]
 rows=[]
 for n,k,(pos,ang,rad,surf) in rules:
  q,m,*_=b[n];z,v,*_=b[k];err=pos+2*rad*sin(radians(ang)/2)+surf
  for ph in ['LOCK','DRAW','RESET','UNLOCK','PARK']:
   low=1e3;bad=[];cells=0
   @lru_cache(None)
   def vec(t):vv=shifts(ph,t);return vv[m]-vv[v]
   def visit(l,r,dep):
    nonlocal low,cells
    if bad:return
    t=(l+r)/2;center=vec(t);ex=np.linalg.norm(np.maximum(abs(vec(l)-center),abs(vec(r)-center)))+1e-10
    if ex<.38:
     sol=q.translate(center);dg=sol.min_gap(z,.5);g=dg-1e-8-ex
     if g>err:cells+=1;low=min(low,g);return
     if dg<err or dep>=13 or ex<=1.e-9:
      bad.append(dict(t=t,raw_gap=dg,vol=(sol^z).volume()));return
    visit(l,t,dep+1);visit(t,r,dep+1)
   visit(0.,1.,0);rows.append(dict(parts=[n,k],phase=ph,budget=err,cells=cells,remaining=None if bad else low-err,bad=bad))
 return dict(label='exploratory',rows=rows,pass_count=sum(not x['bad'] for x in rows),scope='Rigid interval separation conditional on Take 85 relative translation, rotation, surface envelopes. Free curve is not loaded pose.')
if __name__=='__main__':h.dump('clear92.json',run())
