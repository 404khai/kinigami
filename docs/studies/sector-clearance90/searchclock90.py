"""3D occupancy ranking for candidate stack transforms. Not used as a clearance proof."""
from survey90 import *
from scipy.ndimage import distance_transform_edt
def main():
 b=book();h=.35;lo=np.array([-44.,-29.,-29.]);hi=np.array([4.,29.,29.]);xx,y,z=[np.arange(l,r+h,h) for l,r in zip(lo,hi)]
 Y,Z=np.meshgrid(y,z,indexing='ij');pts=np.c_[-Z.ravel(),Y.ravel()];shape=(len(xx),len(y),len(z))
 def put(occ,q):
  a=bb(q);ls=np.where((xx>=a[0])&(xx<=a[3]))[0];w=q.rotate([0,-90,0])
  for j in ls:
   mask=np.zeros(len(pts),bool)
   for poly in w.slice(float(xx[j])).to_polygons():
    s=(pts[:,0]>=poly[:,0].min())&(pts[:,0]<=poly[:,0].max())&(pts[:,1]>=poly[:,1].min())&(pts[:,1]<=poly[:,1].max())
    p=pts[s];m=np.zeros(len(p),bool)
    for (x1,y1),(x2,y2) in zip(poly,np.roll(poly,1,axis=0)):
     if y1!=y2:m^=((y1>p[:,1])!=(y2>p[:,1]))&(p[:,0]<(x2-x1)*(p[:,1]-y1)/(y2-y1)+x1)
    mask[s]^=m
   occ[j]|=mask.reshape(Y.shape)
 take=lambda n:(n.startswith(('selector ','cam ','stop cam drive tube','planet ','compound ')) or any(k in n for k in [' closed cam',' slider shoe',' follower']))
 p0=[];occ=np.zeros(shape,bool)
 for n,(q,g,mt,k) in b.items():
  if take(n):
   if g in ['spin','stop','dpin']:q=(q+q.translate([2.62,0,0])).hull()
   if g=='cam':
    a=CAMANG-43.;C=np.array([-12.55,14.12,0.]);v=mesh(loc(q,-a).translate(-C));q=loc(zpin(0,0,(min(v[:,2]),max(v[:,2])),max(np.linalg.norm(v[:,:2],axis=1))/cos(pi/N)).translate(C),a)
   put(occ,q)
 p=lo+h*np.transpose(occ.nonzero())[::6];occ[:]=0
 for n,(q,g,mt,k) in b.items():
  if take(n) or g=='guest' or 'return fork' in n or n.startswith(('clamshell','pcb lid','pcb cassette','cell cassette','cell lid')):continue
  if g=='yaw':
   for a in range(-15,16,5):put(occ,q.translate(-PIV).rotate([0,0,a]).translate(PIV))
  else:put(occ,q)
 dist=distance_transform_edt(~occ)*h
 out=[]
 for ang in np.arange(-180,180,4):
  th=radians(ang);u=p@np.array([[1,0,0],[0,cos(th),sin(th)],[0,-sin(th),cos(th)]])
  for dx,dy,dz in product(np.arange(-3,7,1.5),[-1.5,0.,1.5],[-1.5,0,1.5,3.0]):
   pos=u+[dx,dy,dz]
   R=np.linalg.norm(pos-[-20.97,0,0],axis=1);r=R.max()
   idx=np.clip(np.rint((pos-lo)/h).astype(int),0,np.array(shape)-1)
   gap=dist[tuple(idx.T)]
   val=sum(np.maximum(0,.65-gap)**2)+sum(np.maximum(0,R-29.65)**2)*5
   out.append([float(val),float(ang),dx,dy,dz,round(r,2)])
 out.sort();print(out[:25],flush=True)
if __name__=='__main__':main()
