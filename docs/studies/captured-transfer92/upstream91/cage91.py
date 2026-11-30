"""Closed-sided yoke. Coordinate frame X toward guest, Y radial, Z tangential."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'base'))
import head90 as h
from math import *
import numpy as np
from functools import lru_cache
S='slotted sleeve and skirt';C='rail-free cage';F='V plate';P='guest tri-flat pin'
def boxes(x,y,t):return h.box(x,y,t)
def half():
 B=boxes
 # Full end cheek beyond maximum journal endplay; no long slot through this wall.
 # All additions meet the h>=5.25 face, as on the tapered, relieved 90 head.
 spine=B((-9.48,-2.68),(4.38,5.96),(3.905,4.975))
 front=B((-5.25,-2.68),(4.28,7.84),(2.84,4.975))
 slot=h.union(h.zpin(-4.245,y,(2.7,3.905),.525) for y in [4.89,7.10]).hull()
 # End wall above spine retains journal across its full radial travel.
 front-=slot
 return (spine+front).trim_by_plane((0,cos(radians(40)),sin(radians(40))),5.25)
def rotate(m):
 return h.union(h.loc(m if sign==1 else m.mirror([0,0,1]),a) for a in h.PH for sign in [-1,1])
@lru_cache(None)
def build():
 b=h.Book();h.local(b);s,g,mt,k=b[S];c,cg,cm,ck=b[C]
 # Replace sleeve's six lift blades; same signed normal roller law on another journal lane.
 bladeold=boxes((-5.651,1.481),(3.79,8.05),(3.4799,3.7201))
 s-=rotate(bladeold)
 pr=h.law(-.56);xs=np.unique(np.r_[[-5.65,1.26],pr[(pr[:,0]>-5.65)&(pr[:,0]<1.26),0]])
 ys=np.interp(xs,pr[:,0],pr[:,1])
 blade=h.shape(list(zip(xs,ys))+list(zip(xs[::-1],np.maximum(3.80,ys-.48)[::-1])),(2.49,2.73))
 bracket=boxes((1.255,1.48),(h.G1-.56-.48,9.6),(2.49,2.73))^h.cyl((-15.15,1.48),9.60)
 # One-piece thicker backing flange, through-relieved around all stationary pushrods.
 plate=h.ring((-9.48,-8.45),1.24,6.24)+rotate(boxes((-9.48,-8.45),(3.55,5.96),(2.84,4.975)))
 for a in h.EP:plate-=h.cyl((-9.5,-8.4),.84,*h.at(5.82,a))
 for a in h.PH:
  for sign in [-1,1]:
   plate-=h.loc(boxes((-9.49,-8.44),(3.40,8),sorted([sign*2.35,sign*2.84])),a)
 cage=plate+rotate(half())
 # Sleeve clears backing outer ring and yoke for full relative +4.845 mm stroke.
 # Local axial/radial parked clearance at flange via annulus, not simply shrinking cage for the test.
 for a in h.PH:
  for sg in [-1,1]:
   s-=h.loc(boxes((-9.61,1.50),(3.40,7.98),sorted([sg*2.68,sg*5.12])),a)
 s+=rotate(blade+bracket)
 b[S]=(s,g,mt,k);b[C]=(cage,cg,cm,ck)
 return b
if __name__=='__main__':
 b=build()
 print({n:(b[n][0].volume(),len(b[n][0].decompose())) for n in [C,S]})
