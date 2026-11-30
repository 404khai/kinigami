"""Convex relaxation: minimum necessary contact pressure in the keyed frame socket."""
from package91 import book,h
from support91 import *
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
def screen(poly,xd,force,div):
 v=poly.to_mesh64();t=np.array(v.vert_properties)[:,:3][v.tri_verts];rows=[]
 for tri in t:
  nr=np.cross(tri[1]-tri[0],tri[2]-tri[0]);nr/=np.linalg.norm(nr);cen=tri.mean(axis=0)
  # Boolean creates artificial inward cylinder where insert emerges into
  # barrel bore. It has NO backing. Only outer machined faces can react.
  if nr[1:]@cen[1:]< -9.5 and np.max(np.linalg.norm(tri[:,1:],axis=1))<9.701:continue
  tris=[tri]
  for k in range(div):
   tris2=[]
   for A,B,C in tris:
    ab=(A+B)/2;bc=(B+C)/2;ca=(C+A)/2
    tris2.extend([[A,ab,ca],[ab,B,bc],[ca,bc,C],[ab,bc,ca]])
   tris=tris2
  for verts in tris:rows.append((np.array(verts)-xd,-nr))
 a=np.array([np.linalg.norm(np.cross(v[1]-v[0],v[2]-v[0]))/2 for v,n in rows]);n=len(a)
 # Each cell pressure <=p implies total force <=p*area; freely assign its
 # resultant among 3 vertices (arbitrary pressure centroid). This relaxation
 # lowers the optimum vs any actual bounded-pressure field, mesh-refinable.
 E=np.array([wrench(pt,nr) for verts,nr in rows for pt in verts]).T;E=np.column_stack([E,np.zeros(6)])
 U=coo_matrix((np.r_[np.ones(3*n),-a],(np.r_[np.repeat(np.arange(n),3),np.arange(n)],np.r_[np.arange(3*n),np.full(n,3*n)])),shape=(n,3*n+1))
 s=linprog(np.r_[np.zeros(3*n),1],A_ub=U,b_ub=np.zeros(n),A_eq=E,b_eq=np.r_[-force,[0.,0,0]],bounds=(0,None),method='highs')
 assert s.success
 # Independent virtual-work certificate: bound the work on each finite
 # triangle by area times its maximum positive virtual normal displacement.
 v=s.eqlin.marginals;target=np.r_[-force,[0,0,0]];cap=a@np.maximum(0,(v@E[:,:-1]).reshape(-1,3).max(axis=1))
 return dict(div=div,face_cells=n,feasible=s.success,min_necessary_MPa=s.fun,virtual_twist=v.tolist(),dual_ratio_MPa=(v@target)/cap,eq_max_residual=np.max(abs(E@s.x-target)))
def main():
 b=book();p=h.ring((-16.10,-.02),9.70,10.90);R=solve(table(),[-14.75,-10.21,-10.21],0,0)[0];out=[]
 for j,x in enumerate([-14.75,-10.21]):
  key=b['cage ground station '+str(j)][0]^p
  F=np.r_[0,-R[1+2*j:3+2*j]];out.append(dict(station=j,seat_volume=key.volume(),rows=[screen(key,np.array([x,3.64,0]),F,k) for k in [0,1,2,3]]))
 return dict(label='exploratory',stations=out,scope='As-meshed exact matching closed mortise, six static equations at frictionless rod and joint, rigid materials, no adhesive or mechanical ties. Each triangle may concentrate all its admissible pressure arbitrarily at its vertices. This grants more support than real unilateral contacts; not a predicted peak or material Von Mises. Free-station friction/load splits, elastic socket flexibility, yield and joint fatigue remain open.')
if __name__=='__main__':print(json.dumps(main(),indent=2))
