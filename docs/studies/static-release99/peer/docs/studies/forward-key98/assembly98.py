from key98 import stock,change
from fitgear98 import fit
from nose98 import shifted,SHIFT
from lib98 import *
@lru_cache(None)
def assembly():
 b=Book(book())
 for a in EP:
  n='pushrod '+str(a);q=b[n][0].trim_by_plane([-1,0,0],.885+SHIFT)-cyl((-1.55-SHIFT,-.80-SHIFT),.205,*at(5.82,a))
  change(b,n,q);n='eject rod tie '+str(a);change(b,n,sx(b[n][0],-SHIFT))
 change(b,'annular ejector',shifted(b));stock(b);fit(b)
 return b
def fixture98():return [(n,x-(SHIFT if n=='annular ejector' else 0),p,d) for n,x,p,d in fixture_holes()]
def ramp(t,l,r):return float(np.clip((t-l)/(r-l),0.,1.))
def state(p,t):
 if p=='UNLOCK':
  if t<1/3:return t,0,None,None
  u=t if t<=1/3 else 1/3+2/3*ramp(t,.75,1.)
  e=ramp(t,.45,.55)
  sel=117*ramp(t,1/3,.45)+59*ramp(t,.65,.75)
  return u,e,sel,3*ramp(t,.55,.65)
 if p=='EJECT':return t,1+7.1*t,176,3
 return t,0,None,None
def phase98(p,t):
 u,e,_,_=state(p,t);v=phase(p,u);v['eject']=[e,0,0];v['guest']=[max(0,e-.60-SHIFT),0,0];return v
def pose98(b,p,t,yaw,guest=False,selector=None,auth=None,transfer_fraction=None):
 u,e,s,a=state(p,t);sel=s if selector is None else selector;au=a if auth is None else auth
 m=pose(b,p,u,yaw,guest,sel,au,transfer_fraction);v=phase(p,u);w=phase98(p,t)
 for n,q in m.items():
  g=b[n][1]
  if g in ('eject','guest'):m[n]=sx(q,w[g][0]-v[g][0])
 return m
# Break at every monotone motion change, including initial ring contact.
INTERVALS=[('DRAW',0.,1.)]+[('UNLOCK',a,z) for a,z in zip([0.,1/3,.45,.55,.65,.75],[1/3,.45,.55,.65,.75,1.])]+[('EJECT',0.,.15/7.1),('EJECT',.15/7.1,1.)]
