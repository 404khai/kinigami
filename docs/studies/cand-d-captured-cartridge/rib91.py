"""Fixed master station local curved-strap and rib stress; separate bronze domain."""
from fem91 import *
from scipy.spatial import ConvexHull
from scipy.sparse.linalg import factorized
from itertools import product
def make(size,reinforced=False):
 gmsh.initialize([],False);gmsh.option.setNumber('General.Terminal',0);gmsh.option.setNumber('General.NumThreads',1);o=gmsh.model.occ
 p=np.array([[x,y+d,z] for y,hw,hx in [(3.64,.8,.23),(4.2,.8,.6),(9.96,1.70,.60)] for x,d,z in product([-hx,hx],[-.025,.025],[-hw,hw])])
 h=ConvexHull(p);pts=[o.addPoint(*v) for v in p];edges={};ss=[]
 for plane in np.unique(h.equations.round(8),axis=0):
  ids=np.where(abs(p@plane[:3]+plane[3])<1.e-6)[0];n=plane[:3];u=p[ids[-1]]-p[ids[0]];u/=np.linalg.norm(u);v=np.cross(n,u)
  order=ids[ConvexHull(np.array([p[ids]@u,p[ids]@v]).T).vertices];ls=[]
  for i,j in zip(order,np.roll(order,-1)):
   if (i,j) in edges:line=edges[i,j]
   elif (j,i) in edges:line=-edges[j,i]
   else:line=o.addLine(pts[i],pts[j]);edges[i,j]=line
   ls.append(line)
  ss.append(o.addPlaneSurface([o.addWire(ls)]))
 rib=[(3,o.addVolume([o.addSurfaceLoop(ss)]))]
 def cyl(x,l,r):return [(3,o.addCylinder(x,3.64,0,l,0,0,r))]
 rib=o.cut(rib,cyl(-.7,1.4,.847))[0];b=o.fuse(rib,cyl(-.60,1.20,1.51) if reinforced else cyl(-.18,.36,1.07))[0]
 b=o.cut(b,cyl(-.7,1.4,.782))[0];assert len(b)==1
 if reinforced=='relieved':
  for sign in [-1,1]:
   b=o.cut(b,[(3,o.addCone(sign*.20,3.64,0,sign*.09,0,0,.782,.852))])[0]
   b=o.cut(b,cyl(.29 if sign>0 else -.7,.41,.852))[0]
 o.synchronize();gmsh.option.setNumber('Mesh.MeshSizeMax',size);gmsh.option.setNumber('Mesh.MeshSizeMin',.038)
 gmsh.option.setNumber('Mesh.MeshSizeFromCurvature',24);gmsh.model.mesh.generate(3)
 tags,xyz,_=gmsh.model.mesh.getNodes();xyz=xyz.reshape(-1,3)
 _,tet=gmsh.model.mesh.getElementsByType(4);idx=np.empty(tags.max()+1,int);idx[tags]=np.arange(len(tags));tet=idx[tet].reshape(-1,4);vol=o.getMass(*b[0]);gmsh.finalize()
 used,ii=np.unique(tet,return_inverse=True);return MeshTet(xyz[used].T,ii.reshape(tet.shape).T,sort_t=False),vol
def run(size,reinforced=False):
 m,vol=make(size,reinforced);b=Basis(m,ElementVector(ElementTetP1()))
 la,mu=lame_parameters(110000,.33);K=asm(linear_elasticity(la,mu),b)
 D=np.unique(b.nodal_dofs[:,m.p[1]>=9.70]);ii=np.setdiff1d(np.arange(b.N),D);sK=factorized(K[ii][:,ii].tocsc())
 faces=m.facets[:,m.boundary_facets()];xyz=m.p[:,faces];ctr=xyz.mean(axis=1)
 area=np.linalg.norm(np.cross((xyz[:,1]-xyz[:,0]).T,(xyz[:,2]-xyz[:,0]).T),axis=1)/2
 ecc=ctr[1:].T-[3.64,0];rho=np.linalg.norm(ecc,axis=1);n=ecc/rho[:,None]
 hit=(rho<.785)&(rho>.765)
 R=json.load(open('support91.json'))['nominal_guided'];rv=[]
 from support91 import solve as guide_solve,table
 for xoff in ([-.14,0.,.14] if reinforced=='relieved' else [-.49,0.,.49] if reinforced else [0.]):
  for j in [0,1]:
   R=guide_solve(table(),[-14.75+(xoff if j==0 else -xoff),-10.21+(xoff if j==1 else -xoff),-10.21],0,0)[0]
   reaction=-np.asarray(R[1+2*j:3+2*j]);power=np.linalg.norm(reaction);unit=reaction/power
   for width in [35,75]:
    cw=cos(radians(width));dot=n@unit;cross=n[:,0]*unit[1]-n[:,1]*unit[0]
    # Smooth finite positive compressive traction sector, exactly rebuilt
    # to the required direction/resultant. No Hertz peak or edge impacts.
    widthx=((.0599 if xoff else .1999) if reinforced=='relieved' else (.1099 if xoff else .5999) if reinforced else .1799)
    w=np.maximum(0,dot-cw)*area*hit*(abs(ctr[0]-xoff)<widthx);ws=np.stack([w*(cross<0),w*(cross>=0)])
    a=np.linalg.solve(n.T@ws.T,reaction);assert min(a)>0
    forces=n*(a@ws)[:,None];f=np.zeros(b.N)
    for k in [1,2]:
     np.add.at(f,b.nodal_dofs[k,faces].ravel(),np.tile(forces[:,k-1]/3,3))
    u=np.zeros(b.N);u[ii]=sK(f[ii]);strain=sym_grad(b.interpolate(u));s=linear_stress(la,mu)(strain).mean(axis=-1)
    vm=np.sqrt(1.5*np.sum((s-np.eye(3)[:,:,None]*np.trace(s,axis1=0,axis2=1)[None,None,:]/3)**2,axis=(0,1)))
    cent=m.p[:,m.t].mean(axis=1);peak=np.argmax(vm);strap=cent[1]<4.50
    cell_volume=b.dx.sum(axis=1)
    rv.append(dict(station=j,nominal_patch_center_x=xoff,actual_pressure_centroid_x=ctr[0]@(a@ws)/(a@ws).sum(),load=power,pressure_width_each_side_deg=width,peak=float(vm[peak]),peak_xyz=cent[:,peak].tolist(),strap_peak=float(vm[strap].max()),rib_beyond_boss=float(vm[cent[1]>4.75].max()),volume_above_400_mm3=cell_volume[vm>400].sum(),guess_E_max_displacement_mm=np.linalg.norm(u[b.nodal_dofs],axis=0).max()))
 return dict(mesh=size,reinforced=reinforced,volume=vol,elements=m.nelements,rows=rv)
if __name__=='__main__':print(json.dumps(dict(label='exploratory',rows=[run(x,rr) for rr in [False,True] for x in [.24,.15,.095]],scope='Master support alone; analytic circular bore and planar hull stock. Grounded from y=9.70, lateral loaded rod, no initial squeeze or axial traction. No elastic coupling to cage, no material yield assignment; E=110 GPa assumed, stress field independent of E for prescribed forces/rigid fixing. Reinforced=True is Take92 trial 2, R1.51 full housing with 1.20-long R.782 land; broad full-width pressure and adverse .22 mm edge bands at ±.49 mm. Reactions computed at nominal patch centers; small facet-centroid discrepancy reported.'),indent=2))
