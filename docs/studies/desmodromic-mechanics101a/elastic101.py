"""Native linear tetra elasticity with area-integrated assigned tractions; not contact FE."""
from common101 import *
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
def main():
    case=json.loads((ROOT/'stress101.json').read_text())['cases'][-1]['largest_local_load']
    high=case['peak_shoulder_N'];fr=[-high,0,-MU*high]
    yz=t.cyl_x(0,1,6.8).to_mesh64().vert_properties
    uv=np.unique(np.array(yz)[:,1:3],axis=0);head=Polygon(uv[ConvexHull(uv).vertices])
    p=head.intersection(rect(-1.9,5.5,1.9,7));cl=lambda x:lambda q:abs(q[:,0]-x)<1e-6
    lo=rect(-1.9,7.31,1.9,7.51);hi=rect(-1.9,9.28,1.9,9.48)
    # Match the assigned centroid moment, rather than inventing a shared load over both slot faces.
    z=p.centroid.y;fh=high*(7.41-z)/(9.38-7.41)
    # Worst isolated nose witness, clock 0 by symmetry. Other slots exist in actual barrel.
    parts=[
        ('dog',t.build_dogs(0)[0],'H1025',lambda q:(abs(q[:,0]+14.4)<1e-6)&(q[:,2]>=7.3),[(-12.65,p,fr)]),
        ('guest',t.build_guest_stud(),'H1025',cl(-16.),[(-12.60,p,(-np.array(fr)).tolist())]),
        ('barrel',t.build_host_barrel(),'H1025',cl(-7.85),[(-14.45,lo,[-high-fh,0,0]),(-12.60,hi,[fh,0,0])]),
        ('chassis',t.build_chassis_and_internals()['chassis_7075'],'7075-T6',cl(13.95),[(-7.8,p,[-high,0,0])])]
    # Slot-shift coupon: change only barrel cut locations, preserve exterior.
    raw=(t.cyl_x(-16,-14.5,12.2)-t.frustum_x(-16.05,-14.45,9.05,7.45))+t.tube_x(-14.5,-9.,7.30,9.80)+t.tube_x(-9.,-7.85,2.20,12.2)
    for a in t.DOG_ANGLES:raw=raw-t.rot_x(t.box_c(-13.90,-12.05,-1.94,1.94,6.8,10.2),a)
    parts.append(('shifted_barrel_coupon',raw,'H1025',cl(-7.85),[(-13.90,lo,[-high-fh,0,0]),(-12.05,hi,[fh,0,0])]))
    shifted=t.build_dogs(0)[0].translate([.55,0,0]);g=t.build_guest_stud()
    integration=dict(moved_dog_vs_unmodified_guest_mm3=(shifted^g).volume(),
                     moved_dog_vs_unmodified_cam_mm3=(shifted^t.build_cam_ring(0)).volume(),
                     moved_guest_vs_parked_ejector_mm3=(g.translate([.55,0,0])^t.build_ejector(0)).volume())
    rows=[]
    for fac,cap in [(1.,2500),(.45,5200),(.2,8500)]:
        for nm,q,mat,c,loads in parts:
            size=fac*{'dog':.04,'guest':.6,'barrel':.65,'chassis':2.8,'shifted_barrel_coupon':.65}[nm]
            row=dict(component=nm,**solve(q,size,cap,mat,c,loads));rows.append(row)
            print(nm,row['linear_tets'],row['max_vm_MPa'],flush=True)
    emit('elastic101',shift055_integration=integration,witness_dog_normal_N=high,meshes=rows,fixture_scope='assigned patch, separate ideal clamps, no contact solve or installed safety factors')
if __name__=='__main__':main()
