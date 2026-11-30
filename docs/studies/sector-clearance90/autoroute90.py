"""Optional voxel path proposal; exact solids and swept certificates are separate."""
from survey90 import *
from scipy.ndimage import distance_transform_edt
from pathlib import Path
import subprocess,sys,struct
def run(g):
 b=book();h=.19 if g=='dpin' else .14;lo=np.array([-38.,-18.,-21.]) if g=='dpin' else np.array([-25.,-8.4,7.]);high=np.array([-9.,10.,27.]) if g=='dpin' else np.array([-8.,17.8,24.4]);xx,y,z=[np.arange(l,r+h,h) for l,r in zip(lo,high)]
 Y,Z=np.meshgrid(y,z,indexing='ij');pts=np.c_[-Z.ravel(),Y.ravel()];shape=(len(xx),len(y),len(z));occ=np.zeros(shape,bool)
 def raster(q):
  ab=bb(q);o=np.zeros(shape,bool)
  if np.any(ab[:3]>high+h) or np.any(ab[3:]<lo-h):return o
  w=q.rotate([0,-90,0])
  for j in np.where((xx>ab[0])&(xx<ab[3]))[0]:
   mask=np.zeros(len(pts),bool)
   for poly in w.slice(float(xx[j])).to_polygons():
    sub=(pts[:,0]>=poly[:,0].min())&(pts[:,0]<=poly[:,0].max())&(pts[:,1]>=poly[:,1].min())&(pts[:,1]<=poly[:,1].max());p=pts[sub];m=np.zeros(len(p),bool)
    for (x1,y1),(x2,y2) in zip(poly,np.roll(poly,1,axis=0)):
     if y1!=y2:m^=((y1>p[:,1])!=(y2>p[:,1]))&(p[:,0]<(x2-x1)*(p[:,1]-y1)/(y2-y1)+x1)
    mask[sub]^=m
   o[j]=mask.reshape(Y.shape)
  return o
 order=['stop','spin','dpin']
 for n,(q,k,mt,kind) in b.items():
  if k in [g,'guest'] or 'return fork' in n and n.split()[0] in order[order.index(g):]:continue
  if k=='cam':
   v=mesh(loc(q,-SCLOCK).translate(-SCENTER));q=loc(zpin(0,0,(v[:,2].min(),v[:,2].max()),max(np.linalg.norm(v[:,:2],axis=1))/.999),SCLOCK).translate(loc(zpin(0,0,(0,1),1).translate(SCENTER),SCLOCK).bounding_box()[:3]) if False else loc(zpin(0,0,(v[:,2].min(),v[:,2].max()),max(np.linalg.norm(v[:,:2],axis=1))/.999).translate(SCENTER),SCLOCK)
  if k=='yaw':
   for a in range(-15,16,3):occ|=raster(q.translate(-PIV).rotate([0,0,a]).translate(PIV))
  else:
   t=raster(q);d={'spin':2.62,'dpin':2.62,'stop':2.62,'draw':1.29,'eject':8.1,'sleeve':-4.6}.get(k,0)
   if d:
    o=t.copy()
    for u in range(1,int(ceil(abs(d)/h))+1):
     if d>0:o[u:]|=t[:-u]
     else:o[:-u]|=t[u:]
    t=o
   occ|=t
 t=occ.copy()
 for j in range(1,int(ceil(2.62/h))+1):occ[:-j]|=t[j:]
 dist=distance_transform_edt(~occ)*h
 a=radians(SCLOCK)
 def world(x,u,v):return [SCENTER[0]+x,(u+SCENTER[1])*cos(a)-(v+SCENTER[2])*sin(a),(u+SCENTER[1])*sin(a)+(v+SCENTER[2])*cos(a)]
 p={'stop':yz(13.5,75)-yz(.410,165),'spin':yz(13.5,PRIMARY),'dpin':yz(17.7,DANG)+yz(5.18,DANG-45)}[g];xf={'stop':-14.72,'spin':-14.75,'dpin':-34.36}[g]
 t={'stop':12.92,'spin':15.85,'dpin':18.85}[g]
 starts=[world(x,0,t) for x in np.arange(-9.50,-4.89,.13)]
 goals=[[xf,*(p+yz(.82,ag))] for ag in range(0,360,8)]
 def ix(p):return tuple(np.rint((np.array(p)-lo)/h).astype(int))
 def pt(i):return np.round(lo+np.array(i)*h,4).tolist()
 def air(p):return dist[ix(p)]
 for gap in [.75,.66,.58,.51,.45,.37,.30]:
  ss=[x for x in starts if air(x)>=gap];gg=[x for x in goals if air(x)>=gap]
  if not ss or not gg:continue
  f='/tmp/route90'+g
  with open(f,'wb') as o:
   o.write(struct.pack('iiiiiff',*shape,len(ss),len(gg),h,gap));dist.astype('f').tofile(o)
   for arr in (ss,gg):np.array([np.ravel_multi_index(ix(v),shape) for v in arr],dtype=np.int32).tofile(o)
  v=subprocess.check_output(['/tmp/router90',f]).split()
  if not v:continue
  seq=np.array([np.unravel_index(int(i),shape) for i in v[::-1]]);ids=[0]
  while ids[-1]<len(seq)-1:
   l=ids[-1];j=next((k for k in range(len(seq)-1,l,-1) if min(dist[tuple(np.rint(np.linspace(seq[l],seq[k],int(np.linalg.norm(seq[l]-seq[k])*5)+3)).astype(int).T)])>=gap),l+1);ids.append(j)
  path=[pt(seq[i]) for i in ids];path[0]=min(ss,key=lambda p:np.linalg.norm(np.array(p)-path[0]));path[-1]=min(gg,key=lambda p:np.linalg.norm(np.array(p)-path[-1]));out=Path('links90.json');data=json.loads(out.read_text()) if out.exists() else {};data[g]=path;out.write_text(json.dumps(data,indent=2)+'\n');print(g,gap,path,flush=True);return
 print(g,'no route',max(map(air,starts)),max(map(air,goals)),flush=True)
if __name__=='__main__':run(sys.argv[1])
