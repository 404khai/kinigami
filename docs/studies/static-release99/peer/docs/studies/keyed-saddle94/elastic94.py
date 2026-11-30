"""3D elastic screens: prescribed equilibrated face loads, not contact convergence."""
from joint94 import *
from meshpy import tet
from skfem import MeshTet, Basis, ElementTetP1, ElementVector, asm
from skfem.models.elasticity import linear_elasticity,linear_stress,lame_parameters
from skfem.helpers import sym_grad
from scipy.spatial import cKDTree
from scipy.sparse.linalg import spsolve
from scipy.linalg import qr
def loads(b):
 # Apply the piecewise constant feasible tractions. Subdivide each cell
 # again for integration on the independent, nonconforming tetra surface.
 t=inner(b)
 for _ in range(2):
  A,B,C=t.transpose(1,0,2);ab=(A+B)/2;bc=(B+C)/2;ca=(C+A)/2
  t=np.concatenate([np.stack(v,axis=1) for v in [(A,ab,ca),(ab,B,bc),(ca,bc,C),(ab,bc,ca)]])
 _,(p,f)=pressure(t,0,True);w=np.array([[2/3,1/6,1/6],[1/6,2/3,1/6],[1/6,1/6,2/3]])
 a=(np.einsum('ij,njk->nik',w,t).reshape(-1,3),np.repeat(-f/3,3,axis=0))
 _,(p,f)=outer();pp=[];ff=[]
 for pt,fc in zip(p,f):
  if np.linalg.norm(fc)<1e-12:continue
  clock=min((45,135,225,315),key=lambda a:np.linalg.norm(pt[1:]-10.24*np.array(at(1,a))))
  R=np.r_[0,at(1,clock)];T=np.r_[0,at(1,clock+90)]
  along=T*1.50 if abs(fc@R)>abs(fc@T) else R*.20
  for t,u in product((-.375,-.125,.125,.375),repeat=2):pp.append(pt+t*.70*np.array([1,0,0])+u*along);ff.append(fc/16)
 return a,(np.array(pp),np.array(ff))
def run(b,name,size,cap,load):
 q=b[name][0];v=q.to_mesh64();p,t=np.unique(np.array(v.vert_properties)[:,:3].round(8),axis=0,return_inverse=True);t=t[v.tri_verts];aa=np.linalg.norm(np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]]),axis=1)
 mi=tet.MeshInfo();mi.set_points(p);mi.set_facets(t[aa>1e-12].tolist())
 gm=tet.build(mi,options=tet.Options(f'pq2.2a{size}S{cap}Q'));tt=np.asarray(gm.elements);ids,tn=np.unique(tt,return_inverse=True);nodes=np.asarray(gm.points)[ids];m=MeshTet(nodes.T,tn.reshape(tt.shape).T,sort_t=False)
 B=Basis(m,ElementVector(ElementTetP1()));la,mu=lame_parameters(197000. if name!='barrel' else 71700.,.30 if name!='barrel' else .33);K=asm(linear_elasticity(la,mu),B);rhs=np.zeros(B.N)
 faces=m.facets[:,m.boundary_facets()].T;ps=nodes[faces];o=ps[:,0];u=ps[:,1]-o;v=ps[:,2]-o;norm=np.cross(u,v);norm/=np.linalg.norm(norm,axis=1)[:,None];aa=np.sum(u*u,axis=1);ab=np.sum(u*v,axis=1);bb=np.sum(v*v,axis=1);det=aa*bb-ab*ab
 tree=cKDTree(ps.mean(axis=1));max_dx=0
 for pts,fs in load:
  for pt,fc in zip(pts,fs):
   if np.linalg.norm(fc)<1e-10:continue
   for cs in [tree.query(pt,k=24)[1],None]:
    if cs is None:cs=np.arange(len(faces))
    dp=pt-o[cs];mu1=np.sum(dp*u[cs],axis=1);mv=np.sum(dp*v[cs],axis=1)
    l1=(bb[cs]*mu1-ab[cs]*mv)/det[cs];l2=(aa[cs]*mv-ab[cs]*mu1)/det[cs];l0=1-l1-l2;dist=abs(np.sum(dp*norm[cs],axis=1))
    ok=np.flatnonzero((dist<2e-6)&(l0>=-1e-6)&(l1>=-1e-6)&(l2>=-1e-6))
    if len(ok):break
   assert len(ok),(name,pt,fc)
   i=ok[np.argmin(dist[ok])];w=[l0[i],l1[i],l2[i]];inds=faces[cs[i]]
   rhs[B.nodal_dofs[:,inds]]+=fc[:,None]*np.array(w)
   max_dx=max(max_dx,np.linalg.norm(pt-np.array(w)@nodes[inds]))
 if name=='barrel':
  ix=[]
  for a in (80,187,320):
   R=np.array(at(1,a));T=np.array(at(1,a+90))
   ix.extend(np.flatnonzero((nodes[:,0]>=-4.385)&(nodes[:,0]<=-3.885)&(nodes[:,1:]@R>10.65)&(abs(nodes[:,1:]@T)<.80)))
  if len(set(ix))<6:
   # Artificial front-face support sensitivity instead of a fictitious
   # fastener when tetra nodes do not resolve the three ear pads.
   ix=np.flatnonzero(nodes[:,0]>-.021);fixture='ideal complete front-end clamp'
  else:fixture='fixed nodes shared with the three front mounting bands'
  D=B.nodal_dofs[:,ix].ravel()
 else:
  # Six independent constraints remove rigid modes under balanced loads.
  ix=[np.argmin(np.linalg.norm(nodes-v,axis=1)) for v in [[-15.8,10,0],[-7,0,-10],[-15.8,-10,0]]];A=[]
  for i in ix:
   for e in np.eye(3):A.append(np.r_[e,np.cross(nodes[i],e)])
  dof=B.nodal_dofs[:,ix].T.ravel();D=dof[qr(np.array(A).T,pivoting=True)[2][:6]];fixture='six rigid-mode DOFs only; no load-bearing clamp'
 free=np.setdiff1d(np.arange(B.N),D);d=np.zeros(B.N);d[free]=spsolve(K[free][:,free],rhs[free]);reac=K@d-rhs
 s=linear_stress(la,mu)(sym_grad(B.interpolate(d))).mean(axis=-1);vm=np.sqrt(1.5*np.sum((s-np.eye(3)[:,:,None]*np.trace(s,axis1=0,axis2=1)[None,None,:]/3)**2,axis=(0,1)));P=nodes[m.t.T].mean(axis=1);i=np.argmax(vm)
 return dict(material='7075-T6' if name=='barrel' else '17-4PH H1025',cells=len(tt),nodes=len(nodes),steiner_cap=cap,target_max_volume_mm3=size,fixture=fixture,max_vm_MPa=float(vm[i]),peak_xyz_mm=P[i].tolist(),yield_to_peak=(503 if name=='barrel' else 1000)/float(vm[i]),max_projection_error_mm=max_dx,constrained_nodes=int(len(set(D))//3) if name=='barrel' else None,sum_support_reaction_N=reac[B.nodal_dofs].sum(axis=1).tolist(),max_individual_constraint_reaction_N=float(max(abs(reac[D]))),free_residual_max_N=float(max(abs(reac[free]))))
def main():
 b=book();a,z=loads(b);rows=[]
 for size,cap in [(.14,2500),(.065,6500),(.025,12500)]:
  for name,loads_ in [('barrel mortise insert',[a,z]),('barrel',[(z[0],-z[1])])]:
   row=run(b,name,size,cap,loads_);print(name,cap,row['cells'],row['max_vm_MPa'],flush=True);rows.append(row)
 dump('elastic94.json',dict(label='exploratory',rows=rows,scope='Exact polygonal stock, linear tetrahedra; provisional E/nu, assigned unilateral equilibrated pressure rather than coupled displacement/contact; no mesh-converged upper bound or actual clamp stiffness. Isolated station 1 witness, not combined dry guides or scaled installed-mass maximum.'))
if __name__=='__main__':main()
