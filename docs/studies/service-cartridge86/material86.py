"""Independent material counterexample: translating stop bridge passes through fixed postgear case."""
from survey86 import *
def main():
 b=book();a=radians(CAMANG-43.);ca,sa=cos(a),sin(a);root=np.array([-12.55,14.12,0])
 def lc(w):return np.array([w[0],ca*w[1]+sa*w[2],-sa*w[1]+ca*w[2]])-root
 def world(w):
  x,y,z=w+root;return np.array([x,ca*y-sa*z,sa*y+ca*z])
 p=yz(13.5,CAMANG+18)-yz(.410,CAMANG+108)
 # Mirror the explicit branch vertices; comparison with installed CSG below must also pass.
 nodes=[world(np.array([-5.44,0,14.18-1.42])),world(np.array([-5.44,0,14.18-2.14])),[-19.10,9.30,14.54],[-17.2,6.75,14.05],[-14.60,5.2,14.20],[-14.60,4.4,14.1],[-14.72,*p]]
 rin=min(-ConvexHull(mesh(M.sphere(.31,24))).equations[:,3]);best=(-1.,)
 for th in range(0,177):
  d=camstroke(th,'stop')
  for i in range(len(nodes)-1):
   s=np.array(nodes[i])+[d,0,0];t=np.array(nodes[i+1])+[d,0,0]
   for u in np.linspace(0,1,65):
    pt=s+(t-s)*u;x,y,z=lc(pt);R=hypot(x,y)
    val=min(rin,5.01*cos(pi/N)-R,R-(4.48+1.25*.14),z-10.61,12.47-z,np.linalg.norm(pt[1:]-p)-.72)
    if val>best[0]:best=(val,th,i,u,pt)
 v,th,i,u,pt=best;rad=floor((v-1e-8)*1000)/1000
 assert rad>0
 q=pose(b,'LOCK',0,0,selector=th);test=M.sphere(rad,48).translate(pt)
 parts=['stop return fork','selector ring case'];res=[max(0.,(test-q[n]).volume()) for n in parts];assert max(res)<1e-10
 dump('material86.json',dict(label='exploratory',parts=parts,phase='LOCK transfer',selector_deg=th,bridge_segment=i,bridge_fraction=u,world_center_mm=pt.tolist(),minimum_material_inset_mm=v,common_sphere_radius_mm=rad,polygon_overlap_mm3=(q[parts[0]]^q[parts[1]]).volume(),csg_ball_minus_each_part_mm3=res,method='Point on strut swept centerline; convex hull of endpoint meshes contains that line inflated by inscribed sphere of the endpoint polyhedra. Ring: point radius above hole circumradius and below outer polygon apothem, axially between case end faces. Collar cut separately excluded.'))
if __name__=='__main__':main()
