"""Voxel search aid only. Use independent finite-solid enclosure on frozen polyline."""
from survey88 import *
from scipy.ndimage import distance_transform_edt
from heapq import heappop,heappush
def run():
 b=book();h=.16;b0=np.array([-23.8,1.8,9.]);high=np.array([-8,17.8,21.8])
 xx,y,z=[np.arange(l,r+h,h) for l,r in zip(b0,high)]
 Y,Z=np.meshgrid(y,z,indexing='ij');pts=np.c_[-Z.ravel(),Y.ravel()];shape=(len(xx),len(y),len(z));occ=np.zeros(shape,bool)
 def raster(q):
  box=bb(q);o=np.zeros(shape,bool)
  if np.any(box[:3]>high+h) or np.any(box[3:]<b0-h):return o
  w=q.rotate([0,-90,0])
  for j in np.where((xx>box[0])&(xx<box[3]))[0]:
   mask=np.zeros(len(pts),bool)
   for poly in w.slice(float(xx[j])).to_polygons():
    p=pts;sub=(p[:,0]>=poly[:,0].min())&(p[:,0]<=poly[:,0].max())&(p[:,1]>=poly[:,1].min())&(p[:,1]<=poly[:,1].max());p=p[sub];m=np.zeros(len(p),bool)
    for (x1,y1),(x2,y2) in zip(poly,np.roll(poly,1,axis=0)):
     if y1!=y2:m^=((y1>p[:,1])!=(y2>p[:,1]))&(p[:,0]<(x2-x1)*(p[:,1]-y1)/(y2-y1)+x1)
    mask[sub]^=m
   o[j]=mask.reshape(Y.shape)
  return o
 for n,(q,g,mt,k) in b.items():
  if g in ['guest','stop'] or n.startswith('stop flag pickup'):continue
  if g=='cam':
   a=CAMANG-43.;C=np.array([-12.55,14.12,0]);v=mesh(loc(q,-a).translate(-C));r=max(np.linalg.norm(v[:,:2],axis=1));q=loc(zpin(0,0,(v[:,2].min(),v[:,2].max()),r).translate(C),a)
  if g=='yaw':
   for a in [-15,-10,-5,0,5,10,15]:occ|=raster(q.translate(-PIV).rotate([0,0,a]).translate(PIV))
  else:
   t=raster(q)
   if g in ['spin','dpin','draw']:
    o=t.copy()
    for d in range(1,int(ceil((1.29 if g=='draw' else 2.62)/h))+1):o[d:]|=t[:-d]
    t=o
   occ|=t
 t=occ.copy()
 for j in range(1,int(ceil(2.62/h))+1):occ[:-j]|=t[j:]
 dist=distance_transform_edt(~occ)*h
 a=radians(CAMANG-43.)
 def world(x,u,v):return [-12.55+x,(u+14.12)*cos(a)-v*sin(a),(u+14.12)*sin(a)+v*cos(a)]
 p=yz(13.5,CAMANG+18)-yz(.410,CAMANG+108)
 def ix(p):return tuple(np.rint((np.array(p)-b0)/h).astype(int))
 def pt(i):return np.round(b0+np.array(i)*h,3).tolist()
 starts=[world(x,0,12.92) for x in np.arange(-9.5,-4.8,.32)]
 goals=[[-14.72,*(p+yz(.82,a))] for a in range(0,360,15)]
 print("endpoint air",[(p,dist[ix(p)]) for p in starts],[(p,dist[ix(p)]) for p in goals],flush=True);np.save("/tmp/bridge88dist",dist)
 for minair in [.46,.40,.34,.28]:
  free=dist>=minair;good=[ix(x) for x in starts if free[ix(x)]];ends={ix(x) for x in goals if free[ix(x)]}
  if not good or not ends:continue
  pq=[(0.,i) for i in good];D={i:0 for i in good};prev={};moves=[(dx,dy,dz,hypot(hypot(dx,dy),dz)) for dx,dy,dz in product([-1,0,1],repeat=3) if dx or dy or dz]
  from heapq import heapify
  heapify(pq)
  while pq:
   cost,i=heappop(pq)
   if i in ends:break
   if D[i]!=cost:continue
   for dx,dy,dz,l in moves:
    j=(i[0]+dx,i[1]+dy,i[2]+dz)
    if not all(0<e<size-1 for e,size in zip(j,shape)) or not free[j]:continue
    c=cost+l*(1+.14/(dist[j]-.15))
    if c<D.get(j,1e10):D[j]=c;prev[j]=i;heappush(pq,(c,j))
  if i not in ends:continue
  seq=[i]
  while seq[-1] not in good:seq.append(prev[seq[-1]])
  seq.reverse();ids=[0]
  while ids[-1]!=len(seq)-1:
   l=ids[-1];j=next((k for k in range(len(seq)-1,l,-1) if np.all(free[tuple(np.rint(np.linspace(seq[l],seq[k],int(np.linalg.norm(np.subtract(seq[l],seq[k]))*4)+3)).astype(int).T)])),l+1);ids.append(j)
  print(minair,[pt(seq[k]) for k in ids], 'exact ends', min(starts,key=lambda p:np.linalg.norm(np.array(p)-pt(seq[0]))),min(goals,key=lambda p:np.linalg.norm(np.array(p)-pt(seq[-1]))));break
 else:print('no route found')
if __name__=='__main__':run()
