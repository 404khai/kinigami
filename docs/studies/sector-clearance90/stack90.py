"""Rigid transform search: independent pairs checked with finite yaw cells after freezing."""
from survey90 import *
from scipy.optimize import differential_evolution
def main():
 b=book();names=['stop closed cam','sleeve closed cam','draw closed cam','selector ring case','selector 0615/06-1','stop cam follower guide 0','stop cam follower guide 1','spin cam follower guide 0','spin cam follower guide 1','dpin cam follower guide 0','dpin cam follower guide 1']
 def collarq(n):
  q=b[n][0]
  if 'closed cam' in n:
   v=mesh(loc(q,-SCLOCK).translate(-SCENTER));q=loc(zpin(0,0,(v[:,2].min(),v[:,2].max()),6.174).translate(SCENTER),SCLOCK)
  return q
 mov=[collarq(n) for n in names]
 others={}
 for n,(q,g,mt,k) in b.items():
  if g=='guest' or n.startswith(('selector ','planet','compound','cam ','clamshell','cell cassette','pcb cassette','pcb lid','cell lid','stop cam drive tube')) or any(z in n for z in ['cam follower guide','closed cam','return fork','slider shoe',' follower']):continue
  if g=='yaw':others[n]=[q.translate(-PIV).rotate([0,0,a]).translate(PIV) for a in [-15,-7.5,0,7.5,15]]
  elif g in ['spin','dpin','stop']:others[n]=[(q+q.translate([2.62,0,0])).hull()]
  else:others[n]=[q]
 qs=[q for n in others for q in others[n]];ns=[n for n in others for _ in others[n]];bounds=np.array([bb(q) for q in qs]);ctr=np.array([-20.97,0,0]);V=[mesh(q) for q in mov];V=np.vstack([v[ConvexHull(v).vertices] for v in V]);best=1e9
 def obj(w,prt=False):
  nonlocal best
  ang,dx,dy,dz=w;t=np.array([dx,dy,dz]);T=radians(ang);rot=np.array([[1,0,0],[0,cos(T),sin(T)],[0,-sin(T),cos(T)]])
  vs=V@rot+t;rad=np.linalg.norm(vs-ctr,axis=1).max();score=max(rad-29.80,0)**2*32;minimum=1.
  rows=[]
  for n,m in zip(names,mov):
   q=loc(m,ang).translate(t);z=bb(q)
   ids=np.where(np.all(np.maximum(bounds[:,:3]-z[3:],z[:3]-bounds[:,3:])<.28,axis=1))[0]
   for i in ids:
    g=q.min_gap(qs[i],.28);minimum=min(g,minimum)
    if g<.28:
     v=max(0.,(q^qs[i]).volume()) if g<1e-8 else 0.;score+=(.28-g)**2+v**.7
     if prt:rows.append((n,ns[i],round(g,3),round(v,4)))
  if score<best:best=score;print(round(score,5),np.round(w,4).tolist(),rad,minimum,flush=True)
  if prt:print(rows,flush=True)
  return score
 obj([0,0,0,0],True)
 # local search across recess orientations. Prefer distant new clock to losing skin.
 res=differential_evolution(obj,[(-18,14),(-2.6,5.4),(-2.8,2.8),(-2.6,2.6)],popsize=5,maxiter=20,seed=1,polish=False)
 obj(res.x,True)
if __name__=='__main__':main()
