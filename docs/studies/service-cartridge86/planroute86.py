from survey86 import *
from scipy.ndimage import distance_transform_edt,maximum_filter1d
from scipy.sparse.csgraph import dijkstra
from heapq import heappush,heappop
from itertools import product
# Clearance occupancy grid, a search aid only; exact final route is frozen and CSG-checked.
def main():
 b=book();h=.25;b0=np.array([-26,2,9]);axes=[np.arange(a,z+h,h) for a,z in zip(b0,[-11,18,24])]
 xx,y,z=axes;Y,Z=np.meshgrid(y,z,indexing='ij');pts=np.c_[-Z.ravel(),Y.ravel()]
 occ=np.zeros((len(xx),len(y),len(z)),bool)
 for n,(q,g,mt,k) in b.items():
  if g in ['guest','spin'] or 'cam' in n and 'closed cam' in n or n in ['sleeve index pin']:continue
  bb0=bb(q);bb0[:3]-=[6,.6,.6];bb0[3:]+=[6,.6,.6]
  if np.any(bb0[3:]<b0) or np.any(bb0[:3]>[xx[-1],y[-1],z[-1]]):continue
  w=q.rotate([0,-90,0]);o=np.zeros_like(occ)
  for i,x in enumerate(xx):
   if not w.bounding_box()[2]<x<w.bounding_box()[5]:continue
   pp=w.slice(float(x)).to_polygons();mask=np.zeros(len(pts),bool)
   for poly in pp:
    for (x1,y1),(x2,y2) in zip(poly,np.roll(poly,1,axis=0)):
     if y1!=y2:mask^=((y1>pts[:,1])!=(y2>pts[:,1]))&(pts[:,0]<(x2-x1)*(pts[:,1]-y1)/(y2-y1)+x1)
   o[i]=mask.reshape(Y.shape)
  if g in ('stop','dpin'):o=maximum_filter1d(o,23,axis=0)
  # Spin bridge moves +2.62 w.r.t. fixed parts; obstacle in bridge frame shifts -2.62.
  oo=o.copy()
  for j in range(1,12):oo[:-j]|=o[j:]
  occ|=oo
 # Solid enclosing discs, disallow passing through rotating grooves.
 a=radians(CAMANG-43);u=Y*cos(a)+Z*sin(a)-14.12;v=-Y*sin(a)+Z*cos(a)
 for t1,t2 in [(13.18,14.44),(14.39,15.65),(17.39,18.65)]:
  for i,x in enumerate(xx):
   xr=np.clip(-12.55,x,x+2.62)+12.55
   occ[i]|=(xr*xr+u*u<=6.16**2)&(v>=t1)&(v<=t2)
 dist=distance_transform_edt(~occ)*h;free=dist>.54
 def idx(p):return tuple(np.rint((np.array(p)-b0)/h).astype(int))
 def point(i):return b0+np.array(i)*h
 a0,b1=idx([-17.99,9.71,19.67]),idx([-14.60,7.3526,11.322])
 def nearest(j):
  good=np.array(np.where(free)).T;return tuple(good[np.argmin(np.linalg.norm(good-j,axis=1))])
 start,goal=nearest(a0),nearest(b1);print('endpoint shifts',point(start),point(goal))
 moves=[(np.array(d),np.linalg.norm(d)) for d in product([-1,0,1],repeat=3) if any(d)]
 pq=[(0.,0.,start)];D={start:0};prev={}
 while pq:
  _,c,i=heappop(pq)
  if i==goal:break
  if D[i]!=c:continue
  for d,l in moves:
   j=tuple(i+d)
   if min(j)<0 or any(j[k]>=free.shape[k] for k in range(3)) or not free[j]:continue
   cc=c+l*(1+.18/max(.05,dist[j]-.4))
   if cc<D.get(j,1e8):
    D[j]=cc;prev[j]=i;heappush(pq,(cc+np.linalg.norm(np.array(goal)-j),cc,j))
 seq=[goal]
 while seq[-1]!=start:seq.append(prev[seq[-1]])
 seq=seq[::-1];short=[seq[0]]
 def valid(p,q):
  return all(free[tuple(k)] for k in np.rint(np.linspace(p,q,round(3*np.linalg.norm(np.subtract(p,q)))+2)).astype(int))
 while short[-1]!=goal:
  short.append(next((k for k in seq[::-1] if seq.index(k)>seq.index(short[-1]) and valid(short[-1],k)),seq[seq.index(short[-1])+1]))
 print('route', [point(i).tolist() for i in short])
if __name__=='__main__':main()
