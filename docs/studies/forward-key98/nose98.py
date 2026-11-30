"""Host-only revised annular ejector, not a recess in the guest."""
from lib98 import *
SHIFT=.55
def shifted(b):
 q=b['annular ejector'][0];q=sx(q,-SHIFT)
 # Aft-open blind sockets for three fixed pilot webs. All socket floors
 # are aft of the ejecting face, web moves axially toward the open ends.
 for a in EP:q-=loc(box((-1.64,-1.11),(5.18,7.02),(-.36,.36)),a+16)
 # Restore axial/radial roller-blade clearance to the actual shifted nose.
 pr=law(-.56)
 xx=np.unique(np.r_[[-2.20,.20],pr[(pr[:,0]>=-2.23)&(pr[:,0]<=.12),0]+.07])
 yy=np.maximum(3.80,np.interp(xx-.07,pr[:,0],pr[:,1])-.48)-.07
 for a in PH:
  for sign in [-1,1]:
   cut=shape([*zip(xx,yy),(xx[-1],9.),(xx[0],9.)],sorted([sign*2.405,sign*2.815]))
   q-=loc(cut,a)
 return M(q.to_mesh64())
def test():
 b=book();m=pose(b,'LOCK',0,0,True);q=shifted(b)
 print('RING',len(q.decompose()),q.volume(), bb(q))
 for ph,t in [('LOCK',0),('DRAW',1),('UNLOCK',.5),('PARK',0)]:
  m=pose(b,ph,t,0,True)
  H=hits(q,m);print(ph,t,H)
if __name__=='__main__':test()
