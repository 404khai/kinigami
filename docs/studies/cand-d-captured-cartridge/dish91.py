"""Integral 51T bell local bending under 50T table-bound mesh force."""
from rib91 import *
from bearing91 import drive,build
def wheel(h):
 gmsh.initialize([],False);gmsh.option.setNumber('General.Terminal',0);gmsh.option.setNumber('General.NumThreads',1);o=gmsh.model.occ
 def cyl(a,b,r):return [(3,o.addCylinder(a,0,0,b-a,0,0,r))]
 def ring(a,b,i,r):return o.cut(cyl(a,b,r),cyl(a-.01,b+.01,i))[0]
 bands=[(-35.18,-34.58,3.49,4.08),(-34.65,-33.16,3.49,3.775),(-33.31,-33.13,1.064,3.775),(-33.31,-32.89,.999,1.42)]
 q=ring(*bands[0])
 for band in bands[1:]:q=o.fuse(q,ring(*band))[0]
 assert len(q)==1
 o.synchronize();gmsh.option.setNumber('Mesh.MeshSizeMax',h);gmsh.option.setNumber('Mesh.MeshSizeMin',min(.085,h));gmsh.option.setNumber('Mesh.MeshSizeFromCurvature',28);gmsh.model.mesh.generate(3)
 tags,pts,_=gmsh.model.mesh.getNodes();pts=pts.reshape(-1,3);_,tet=gmsh.model.mesh.getElementsByType(4);idx=np.empty(tags.max()+1,int);idx[tags]=np.arange(len(tags));tet=idx[tet].reshape(-1,4);gmsh.finalize()
 ids,ii=np.unique(tet,return_inverse=True);return MeshTet(pts[ids].T,ii.reshape(tet.shape).T,sort_t=False)
def run(h):
 m=wheel(h);b=Basis(m,ElementVector(ElementTetP1()));la,mu=lame_parameters(200000.,.3);K=asm(linear_elasticity(la,mu),b)
 D=np.unique(b.nodal_dofs[:,np.linalg.norm(m.p[1:],axis=0)<1.0001]);I=np.setdiff1d(np.arange(b.N),D);sK=factorized(K[I][:,I].tocsc())
 faces=m.facets[:,m.boundary_facets()];p=m.p[:,faces];c=p.mean(axis=1)
 area=np.linalg.norm(np.cross((p[:,1]-p[:,0]).T,(p[:,2]-p[:,0]).T),axis=1)/2
 phi=np.arctan2(c[2],c[1]);outer=np.min(np.linalg.norm(p[1:],axis=0),axis=0)>4.079
 with build():ft=max(z['common_mesh_tangentials_N'][1] for z in drive(53.48178641600697))
 out=[]
 for spread in [5,12]:
  for edge in ['full','aft','front']:
   w=np.maximum(0,1-abs(phi)/radians(spread))*outer*area
   if edge=='aft':w*=c[0]<-35.
   if edge=='front':w*=c[0]>-34.76
   assert w.sum()>0;w/=w.sum();f=np.zeros(b.N);ff=np.array([0,-ft*tan(radians(20)),ft])
   for k in range(3):
    np.add.at(f,b.nodal_dofs[k,faces].ravel(),np.tile(w*ff[k]/3,3))
   u=np.zeros(b.N);u[I]=sK(f[I]);s=linear_stress(la,mu)(sym_grad(b.interpolate(u))).mean(axis=-1)
   vm=np.sqrt(1.5*np.sum((s-np.eye(3)[:,:,None]*np.trace(s,axis1=0,axis2=1)[None,None,:]/3)**2,axis=(0,1)))
   cent=m.p[:,m.t].mean(axis=1);rad=np.linalg.norm(cent[1:],axis=0);disk=(cent[0]>-33.309)&(cent[0]<-33.131)&(rad>1.42)&(rad<3.49)
   j=np.argmax(vm)
   out.append(dict(spread_half_angle=spread,face_band=edge,force=ff.tolist(),applied_torque=np.cross(c.T,(ff[:,None]*w).T).sum(axis=0)[0],VM_peak=vm[j],peak_xyz=cent[:,j].tolist(),VM_dish=vm[disk].max(),max_disp=np.linalg.norm(u[b.nodal_dofs],axis=0).max()))
 return dict(h=h,elements=m.nelements,rows=out)
if __name__=='__main__':print(json.dumps(dict(label='exploratory',meshes=[run(h) for h in [.28,.19,.14,.10]],scope='Take92 stepped integral hub, cylindrical pitch envelope instead of teeth, finite angular and axial load patches of same table-bound mesh force. Inner hub fixed at r=.999. No physical tooth contact or race/shaft fit; omits pinion, shaft compliance, backlash and exact relief fillets; prescribed clock and pressure distributions, not a local peak bound over contact splits. Clock zero equivalent by axisymmetry before mesh error.'),indent=2))
