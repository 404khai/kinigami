from survey90 import *
from scipy.optimize import differential_evolution
def main():
 b=book();pts=np.array(json.load(open('routes90.json'))['draw'][:6]);m=pose(b,'LOCK',0,0)
 obs=[m[n] for n in ['draw train teeth 0','draw index disc','draw rear L730 seat','draw lock bush 0 seat','draw lock bush 1 seat','draw train teeth 1','cell bulk','draw rear L730','cell lid']]
 other=[m[n].translate(-PIV-[PITCH,0,0]).rotate([0,0,a]).translate(PIV) for a in [0,6,10,13,15,-15] for n in ['barrel','clamshell 0','clamshell 1','cell lid','pcb lid','eject wire']]
 obs+=other;obs=[(q,bb(q),.55 if i>=9 else .19) for i,q in enumerate(obs)];best=1e9
 def obj(w):
  nonlocal best
  p=pts.copy();p[2]+=w[:3];p[3]+=w[3:6];p[1,0]+=w[-1];cost=0.;gmin=2.
  for i in [0,1,2,3]:
   q=strut(p[i],p[i+1],.65);q=(q+q.translate([1.29,0,0])).hull();z=bb(q)
   for m,v,k in obs:
    if max(np.maximum(z[:3]-v[3:],v[:3]-z[3:]))>k:continue
    g=q.min_gap(m,k);cost+=(k-g)**2
    if g==0:cost+=max((q^m).volume(),0)**.7
   rad=max(np.linalg.norm(mesh(q)-[-20.97,0.,0.],axis=1))
   cost+=max(rad-29.25,0)**2
  cost+=.00015*np.dot(w,w)
  if cost<best:best=cost;print(best,np.round(w,5).tolist(),flush=True)
  return cost
 res=differential_evolution(obj,[(-1,1),(-1.5,1),(-1,1),(-1,1.3),(-1.3,1.3),(-1.8,1.3),(-1,1)],popsize=4,maxiter=9,polish=False,seed=18)
if __name__=='__main__':main()
