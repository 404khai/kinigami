"""Independent geometric falsifiers for unmodified flat A/B, without fragile booleans."""
from survey94 import *
import importlib.util
from pathlib import Path
def main():
 sp=importlib.util.spec_from_file_location('frozen_head92',Path('take92-reference/head92.py'));h=importlib.util.module_from_spec(sp);sp.loader.exec_module(h)
 old=h.Book();h.local(old);x=-10.21
 def slab(y,w,a):return np.array([[x+i*a,y+.025*j,w*k] for i,j,k in product((-1,1),repeat=3)])
 bottom=slab(4.20,.80,.60);mid=slab(9.65,1.70,.60);rows=[]
 for tag,v in [('A',np.vstack([bottom,slab(10.55,2.35,.60)])),('B',np.vstack([bottom,mid,slab(10.55,2.50,1.10)]))]:
  # A boundary vertex of a finite solid strictly INSIDE the convex head
  # (including margin to every hull plane) witnesses material intrusion.
  planes=ConvexHull(v).equations;ck=[]
  for k,d in [('slotted sleeve and skirt',-4.60),('rail-free cage',.245),('draw driver',1.29)]:
   vertices=mesh(old[k][0]);best=None
   for dx in [0.,d/4,d/2,3*d/4,d]:
    vv=vertices+[dx,0,0];vv=vv[(vv[:,1]>4.60)&(vv[:,1]<10.7)&(vv[:,0]>x-1.2)&(vv[:,0]<x+1.2)]
    if not len(vv):continue
    depth=-(vv@planes[:,:3].T+planes[:,3]).max(axis=1);i=depth.argmax()
    if depth[i]>1e-7 and (not best or depth[i]>best['inside_mm']):best=dict(dx=dx,stock_vertex_mm=vv[i].tolist(),inside_mm=float(depth[i]))
   ck.append(dict(part=k,travel_mm=d,strict_inside_witness=best))
  r=float(max(np.linalg.norm(v[:,1:],axis=1)));rows.append(dict(variant=tag,max_radius_mm=r,centerline_radial_wall_at_farthest_corner_mm=10.9-r,travel_checks=ck))
 dump('variants94.json',dict(label='exploratory',rows=rows,scope='Take 93 flat-head controls against frozen Take 92 head at five travel samples. Positive depth proves that material intrudes; missing witnesses do not prove separation. Adapted curved B with a localized width transition is audited separately in the full installed book.'))
if __name__=='__main__':main()
