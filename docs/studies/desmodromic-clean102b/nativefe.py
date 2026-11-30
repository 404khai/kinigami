"""Native linear tetra elasticity with area-integrated assigned tractions; not contact FE."""
from pathlib import Path
import numpy as np
from meshpy import tet
from skfem import MeshTet, Basis, ElementTetP1, ElementVector, asm
from skfem.models.elasticity import linear_elasticity,linear_stress,lame_parameters
from skfem.helpers import sym_grad
from scipy.sparse.linalg import spsolve
from scipy.spatial import ConvexHull
from shapely.geometry import box as rect, Polygon
from shapely.affinity import rotate

def solve(q,step,cap,mat,clamp,loads):
    surf=q.to_mesh64();p,inv=np.unique(np.round(np.array(surf.vert_properties)[:,:3],8),axis=0,return_inverse=True)
    tri=inv[surf.tri_verts];u=p[tri];ar=np.linalg.norm(np.cross(u[:,1]-u[:,0],u[:,2]-u[:,0]),axis=1)
    mi=tet.MeshInfo();mi.set_points(p);mi.set_facets(tri[ar>1e-10].tolist())
    gm=tet.build(mi,options=tet.Options(f'pq2.2a{step}S{cap}Q'))
    tt=np.asarray(gm.elements);ids,idx=np.unique(tt,return_inverse=True);pn=np.asarray(gm.points)[ids]
    m=MeshTet(pn.T,idx.reshape(tt.shape).T,sort_t=False);V=Basis(m,ElementVector(ElementTetP1()))
    E,nu=(197000,.30) if mat=='H1025' else (71700,.33)
    lm,mu=lame_parameters(E,nu);K=asm(linear_elasticity(lm,mu),V);rhs=np.zeros(V.N)
    faces=m.facets[:,m.boundary_facets()].T;surf=pn[faces];patch=[]
    for face_x,poly,force in loads:
        cand=faces[np.max(abs(surf[:,:,0]-face_x),axis=1)<1e-6];fn=np.zeros(len(pn));area=0.
        for tr in cand:
            uv=pn[tr,1:3];sub=Polygon(uv).intersection(poly);A=sub.area
            if A<1e-12:continue
            pt=np.asarray(sub.centroid.coords)[0]
            wt=np.linalg.solve(np.vstack((uv.T,np.ones(3))),np.r_[pt,1])
            fn[tr]+=A*wt;area+=A
        assert area>.001,(face_x,area)
        rhs[V.nodal_dofs]+=np.array(force)[:,None]*fn/area
        patch.append(dict(x=face_x,area_mm2=area,average_traction_MPa=(np.array(force)/area).tolist()))
    D=V.nodal_dofs[:,clamp(pn)].ravel();F=np.setdiff1d(np.arange(V.N),D)
    assert len(D)>=9
    d=np.zeros(V.N);d[F]=spsolve(K[F,:][:,F],rhs[F]);r=K@d-rhs
    sig=linear_stress(lm,mu)(sym_grad(V.interpolate(d))).mean(axis=-1)
    vm=np.sqrt(1.5*np.sum((sig-np.eye(3)[:,:,None]*np.trace(sig,axis1=0,axis2=1)[None,None,:]/3)**2,axis=(0,1)))
    vv=abs(np.linalg.det(pn[m.t.T][:,1:,:]-pn[m.t.T][:,:1,:]))/6
    vratio=sum(vv)/q.volume()
    order=np.argsort(vm);p999=vm[order[np.searchsorted(np.cumsum(vv[order]),sum(vv)*.999)]]
    hot=pn[m.t.T[np.argmax(vm)]];quality=float(np.linalg.cond(hot[1:]-hot[:1]))
    assert abs(vratio-1)<1e-5 and max(abs(r[F]))<1e-6
    return dict(mat=mat,E_MPa=E,nu=nu,linear_tets=len(tt),nodes=len(pn),volume_ratio=vratio,volume_target=step,cap=cap,
       max_vm_MPa=float(max(vm)),volume_p999_vm_MPa=float(p999),hot_tet_edge_matrix_condition=quality,hotspot_xyz_mm=pn[m.t.T[np.argmax(vm)]].mean(axis=0).tolist(),free_residual_N=float(max(abs(r[F]))),
       global_force_balance_N=(r[V.nodal_dofs].sum(axis=1)+rhs[V.nodal_dofs].sum(axis=1)).tolist(),patches=patch)
