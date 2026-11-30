from survey86 import *
b=book();a=radians(CAMANG-43.)
def pt(x,y,t):return np.array([x-12.55,(y+14.12)*cos(a)-t*sin(a),(y+14.12)*sin(a)+t*cos(a)])
sec=yz(13.5,CAMANG+18)-yz(.410,CAMANG+108)
end=np.r_[-14.72,sec]
ls=[]
sets=[]
for angle in [0,30.5,59.,89.,117.,146.5,176.]:
 q=pose(b,'LOCK',0,15,selector=angle);d=np.r_[camstroke(angle,'stop'),0,0]
 obs={k:v.translate(-d) for k,v in q.items() if b[k][1]!='stop' and not k.startswith(('stop depth datum','stop flag pickup'))}
 sets.append((obs,{k:bb(v) for k,v in obs.items()}))
from functools import lru_cache
@lru_cache(None)
def score(u,v):
 q=strut(u,v,.31)-cyl((-15.15,-14.29),.72,*sec);qb=bb(q);res=[]
 for obs,boxes in sets:
  for k,p in obs.items():
   if cand(qb,boxes[k]):
    z=(q^p).volume()
    if z>1e-7:res.append((z,k))
 return sum(z for z,k in res),sorted(res,reverse=True)[:1]
for x in [-9.55,-8.5,-7.8]:
 for x2 in [-9.7,-8.5,-7.0]:
  for t in [11.2,11.8,12.60,13.0]:
   for y in [-5.7,-6.5,-7.40,-8.0]:
    u=[pt(x,0,12.84),pt(x,0,12.23),pt(x2,y,t),pt(-3.6,y,11.6),end];z=[score(tuple(l),tuple(r)) for l,r in zip(u,u[1:])];ls.append((sum(i for i,_ in z),x,x2,t,y,z))
print(sorted(ls)[:5])
