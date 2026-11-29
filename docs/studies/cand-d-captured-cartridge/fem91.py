"""3-D linear-elastic cage, explicit finite patches. Independent CAD construction."""
from math import *
import os,sys,json
import numpy as np
import gmsh
from skfem import MeshTet, Basis, ElementTetP1, ElementVector, asm, condense, solve
from skfem.helpers import sym_grad
from skfem.models.elasticity import linear_elasticity,lame_parameters,linear_stress
from scipy.spatial import cKDTree
from scipy.sparse.linalg import spsolve
def gm(size,rod=.75):
 gmsh.initialize([],False);gmsh.option.setNumber('General.Terminal',0);gmsh.option.setNumber('General.NumThreads',1);gmsh.option.setNumber('Mesh.MaxNumThreads3D',1)
 o=gmsh.model.occ
 def v(t):return [(3,t)]
 def bx(x,y,z):return v(o.addBox(x[0],y[0],z[0],x[1]-x[0],y[1]-y[0],z[1]-z[0]))
 def cx(x,r,y=0,z=0):return v(o.addCylinder(x[0],y,z,x[1]-x[0],0,0,r))
 def cz(x,y,z,r):return v(o.addCylinder(x,y,z[0],0,0,z[1]-z[0],r))
 def cut(a,b):return o.cut(a,b)[0]
 def add(a,b):return o.fuse(a,b)[0]
 def rot(a,ang):o.rotate(a,0,0,0,1,0,0,ang);return a
 cyl=cut(cx((-9.48,-8.45),6.24),cx((-9.50,-8.40),1.24))
 # Make a single tab, slot and bracketing cheek at each sign to avoid a coincident mirror.
 def sided(a,sg):return tuple(sorted(np.array(a)*sg))
 for j in range(3):
  ang=j*2*pi/3
  for sg in [-1,1]:
   yz=lambda a:sided(a,sg)
   tab=bx((-9.48,-8.45),(3.55,5.96),yz((2.84,4.975)))
   cyl=add(cyl,rot(tab,ang))
 for j in range(3):
  ang=j*2*pi/3;e=ang+pi/3
  cyl=cut(cyl,cx((-8.94,-8.42),.255,2.77*cos(ang),2.77*sin(ang)))
  cyl=cut(cyl,cx((-9.5,-8.4),.84,5.82*cos(e),5.82*sin(e)))
  for sg in [-1,1]:cyl=cut(cyl,rot(bx((-9.5,-8.4),(3.40,8),sided((2.35,2.84),sg)),ang))
 for j in range(3):
  ang=j*2*pi/3
  for sg in [-1,1]:
   yz=lambda a:sided(a,sg)
   arm=bx((-9.48,-2.68),(4.38,5.96),yz((3.905,4.975)))
   cheek=bx((-5.25,-2.68),(4.28,7.84),yz((2.84,4.975)))
   t=yz((2.7,3.905));slot=bx((-4.77,-3.72),(4.89,7.1),t)
   for y in [4.89,7.1]:slot=add(slot,cz(-4.245,y,t,.525))
   cheek=add(arm,cut(cheek,slot))
   trim=rot(bx((-10,-2),(-9,5.25),(-12,12)),sg*radians(40))
   cyl=add(cyl,rot(cut(cheek,trim),ang))
  # Each rod is embedded into integral plate, not attached over only a point.
  cyl=add(cyl,cx((-16.50,-9.25),rod,3.64*cos(ang),3.64*sin(ang)))
 bell=cut(cx((-16.75,-16.16),3.72),cx((-16.8,-16.1),1.24))
 cyl=add(cyl,cut(bell,cx((-16.95,-16.10),2.00,-4.95,2.23)))
 assert len(cyl)==1
 # Discretize the machined slot; the load interpolation below uses its surface nodes.
 o.synchronize();gmsh.option.setNumber('Mesh.MeshSizeMax',size);gmsh.option.setNumber('Mesh.MeshSizeMin',size*.38)
 gmsh.option.setNumber('Mesh.MeshSizeFromCurvature',8);gmsh.option.setNumber('Mesh.Algorithm3D',1)
 gmsh.model.mesh.generate(3);tags,pts,_=gmsh.model.mesh.getNodes();pts=pts.reshape(-1,3)
 _,tet=gmsh.model.mesh.getElementsByType(4);idx=np.empty(tags.max()+1,dtype=int);idx[tags]=np.arange(len(tags));tet=idx[tet].reshape(-1,4)
 vol=o.getMass(*cyl[0]);gmsh.finalize()
 return MeshTet(pts.T,tet.T,sort_t=False),vol
def run(size=.46,rod=.75,fixture='clamp'):
 m,vol=gm(size,rod);z=json.load(open('wrench91.json'))['patches']
 b=Basis(m,ElementVector(ElementTetP1()));la,mu=lame_parameters(200000.,.30);A=asm(linear_elasticity(la,mu),b);f=np.zeros(b.N)
 fs=m.boundary_facets();faces=m.facets[:,fs];xyz=m.p[:,faces];mid=xyz.mean(axis=1);area=np.linalg.norm(np.cross((xyz[:,1]-xyz[:,0]).T,(xyz[:,2]-xyz[:,0]).T),axis=1)/2
 # Distribute the per-side resultant with non-negative nodal weights preserving
 # first moments of the original finite witness. Surface discretization is only
 # a regularization, NOT a resolved Hertz pressure peak.
 from scipy.optimize import linprog
 ends=[]
 for j in range(3):
  a=2*pi*j/3;B=np.array([[1,0,0],[0,cos(a),-sin(a)],[0,sin(a),cos(a)]])
  loc=B.T@mid
  for ss in [-1,1]:
   hit=(abs(loc[0]+3.72)<2e-6)&(ss*loc[2]>2.839)&(ss*loc[2]<3.906)&(loc[1]>4.77)&(loc[1]<5.40)
   nd=np.unique(faces[:,hit]);pp=(B.T@m.p[:,nd])[1:];metric=(pp[0,None,:]-5.)**2
   for r in (r for r in z if r['j']==j and ss*r['p'][2]>0):
    target=np.array(r['p'][1:]);dist=np.sum((pp-target[:,None])**2,axis=0)
    sol=linprog(dist,A_eq=np.vstack([np.ones(len(nd)),pp]),b_eq=np.r_[1,target],bounds=(0,None),method='highs'); assert sol.success,(j,ss,pp.shape,target)
    delta=B@r['F']
    for k in range(3):f[b.nodal_dofs[k,nd]]+=delta[k]*sol.x
 from scipy.sparse import csr_matrix,bmat
 extra={}
 if fixture=='clamp':
  D=b.get_dofs(lambda x:abs(x[0]+16.75)<1.e-6).all()
  K,rhs,u,I=condense(A,f,D=D);u[I]=spsolve(K,rhs)
 else:
  # Kinematically determinate bilateral average-displacement rows, NOT clamped
  # rods. Contact forces at opposite radial directions are carried by opposing
  # sides of a wraparound bush (linearized resultant, not local contact stress).
  # One row distributes the axial reaction over the three spring seat patches.
  rows=[];names=[];x=m.p
  def weights(hit):
   assert hit.any()
   return np.bincount(faces[:,hit].ravel(),weights=np.tile(area[hit]/3,3),minlength=x.shape[1])/area[hit].sum()
  def add(name,w,v):
   row=np.zeros(b.N)
   for k in range(3):row[b.nodal_dofs[k]]=w*v[k]
   names.append(name);rows.append(row)
  W=np.zeros(x.shape[1])
  for i in range(3):
   e=pi/3+2*pi*i/3;yz=2.27*np.array([cos(e),sin(e)]);rad=np.linalg.norm(mid[1:]-yz[:,None],axis=0)
   W+=weights((abs(mid[0]+16.16)<1e-7)&(rad>.87)&(rad<1.27))/3
  add('spring_seats_equal',W,[1,0,0])
  for j,xx,tag in [(0,-14.75,'aft'),(0,-10.21,'front'),(1,-10.21,'roll')]:
   az=2*pi*j/3;yz=3.64*np.array([cos(az),sin(az)]);rad=np.linalg.norm(mid[1:]-yz[:,None],axis=0)
   w=weights((rad>.62)&(rad<.755)&(abs(mid[0]-xx)<(.18 if j else .20)))
   if j:
    add(tag,w,[0,-sin(az),cos(az)])
   else:
    for k in [1,2]:add(tag+str(k),w,np.eye(3)[k])
  C=csr_matrix(np.array(rows));K=bmat([[A,C.T],[C,None]],format='csc')
  sol=spsolve(K,np.r_[f,np.zeros(len(rows))]);u=sol[:b.N];I=np.arange(b.N)
  extra=dict(fixture_reactions=dict(zip(names,(-sol[b.N:]).tolist())))
 strain=sym_grad(b.interpolate(u));s=linear_stress(la,mu)(strain).mean(axis=-1)
 vm=np.sqrt(1.5*np.sum((s-np.eye(3)[:,:,None]*np.trace(s,axis1=0,axis2=1)[None,None,:]/3)**2,axis=(0,1)))
 xyz=m.p[:,m.t].mean(axis=1);x=xyz[0];disp=u[b.nodal_dofs];xfree=(x> -8.40)&(x< -5.28)
 def peak(mask):
  sel=np.where(mask)[0];i=sel[np.argmax(vm[sel])];return [float(vm[i]),xyz[:,i].tolist()]
 ends=[]
 for j in range(3):
  a=j*2*pi/3;B=np.array([[1,0,0],[0,cos(a),-sin(a)],[0,sin(a),cos(a)]])
  xx=B.T@m.p;u0=[]
  for ss in [-1,1]:
   d2=(xx[0]+3.72)**2+(xx[1]-4.93)**2+(xx[2]-ss*3.10)**2
   u0.append(B.T@disp[:,np.argmin(d2)])
  ends.append(dict(local_face_offsets=[v.tolist() for v in u0],slope_norm_deg=degrees(atan(np.linalg.norm((u0[1]-u0[0])[:2])/6.20))))
 reaction=(A@u-f)[b.nodal_dofs]
 return dict(mesh=size,fixture=fixture,volume=vol,elements=m.nelements,free_nodes=len(I)//3,**extra,wall_nodes=ends,
   moment_balance_err_Nmm=np.linalg.norm(np.cross(m.p.T,(reaction+f[b.nodal_dofs]).T).sum(axis=0)),
   err_force=np.linalg.norm(((A@u-f)[b.nodal_dofs]).sum(axis=1)+f[b.nodal_dofs].sum(axis=1)),all=peak(x==x),longitudinal_arms=peak(xfree),plate=peak((x>=-9.48)&(x<=-8.45)),rods=peak(x< -9.48),cheek=peak(x>=-5.25),
   max_motion=np.linalg.norm(disp,axis=0).max(),force=np.sum(f[b.nodal_dofs],axis=1).tolist())
if __name__=='__main__':print(json.dumps(dict(label='exploratory',rows=[run(float(z),fixture=f) for z in sys.argv[1:] or [.48,.36,.28] for f in ['clamp','guides']]),indent=2))
