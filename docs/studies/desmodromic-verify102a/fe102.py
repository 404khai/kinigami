from core import *
from nativefe import solve as axial
from nativefe import tet,MeshTet,Basis,ElementVector,ElementTetP1,asm,lame_parameters,linear_elasticity,linear_stress,sym_grad,spsolve,rect
def body(q,step,cap,mat,clamp,pick,force):
    E,nu={'H1025':(197000,.30),'7075-T6':(71700,.33),'C95400':(110000,.33)}[mat]
    m=q.to_mesh64();vp,iv=np.unique(np.round(np.asarray(m.vert_properties)[:,:3],8),axis=0,return_inverse=True);tr=iv[m.tri_verts];t=vp[tr]
    a=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)
    mi=tet.MeshInfo();mi.set_points(vp);mi.set_facets(tr[a>1e-10].tolist());gm=tet.build(mi,options=tet.Options(f'pq2.2a{step}S{cap}Q'))
    tt=np.asarray(gm.elements);ids,ind=np.unique(tt,return_inverse=True);p=np.asarray(gm.points)[ids];tetmesh=MeshTet(p.T,ind.reshape(tt.shape).T,sort_t=False)
    V=Basis(tetmesh,ElementVector(ElementTetP1()));lm,mu=lame_parameters(E,nu);K=asm(linear_elasticity(lm,mu),V)
    fs=tetmesh.facets[:,tetmesh.boundary_facets()].T;tri=p[fs];ns=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);area=np.linalg.norm(ns,axis=1)*.5;unit=ns/(2*area[:,None])
    # outward normals from the unique adjacent tet center
    adj=tetmesh.f2t[0,tetmesh.boundary_facets()];oc=tri.mean(1)-p[tetmesh.t.T[adj]].mean(1);unit*=np.where((oc*unit).sum(1)>0,1.,-1.)[:,None]
    w=pick(tri.mean(1),unit)*area;assert w.sum()>1e-7,(mat,w.sum());wa=w.sum();w/=wa
    rhs=np.zeros(V.N);force=np.asarray(force)
    for j in range(3):
        for k in range(3):np.add.at(rhs,V.nodal_dofs[k,fs[:,j]],force[k]*w/3)
    co=(w[:,None]*tri.mean(1)).sum(0);D=V.nodal_dofs[:,clamp(p)].ravel();assert len(D)>8
    free=np.setdiff1d(np.arange(V.N),D);disp=np.zeros(V.N);disp[free]=spsolve(K[free,:][:,free],rhs[free]);re=K@disp-rhs
    sig=linear_stress(lm,mu)(sym_grad(V.interpolate(disp))).mean(axis=-1)
    vm=np.sqrt(1.5*np.sum((sig-np.eye(3)[:,:,None]*np.trace(sig,axis1=0,axis2=1)[None,None,:]/3)**2,axis=(0,1)))
    verts=p[tetmesh.t.T];vol=abs(np.linalg.det(verts[:,1:]-verts[:,:1]))/6;vr=vol.sum()/q.volume();err=max(abs(re[free]));assert abs(vr-1)<2e-5 and err<1e-6,(vr,err)
    return dict(material=mat,tets=len(vm),target_tet_mm3=step,steiner_cap=cap,volume_ratio=vr,area_mm2=wa,
        resultant_N=force.tolist(),applied_centroid_mm=co.tolist(),vm_peak_MPa=vm.max(),hotspot_mm=verts[vm.argmax()].mean(0).tolist(),
        free_residual_N=err,force_balance_N=(re[V.nodal_dofs]+rhs[V.nodal_dofs]).sum(1).tolist())
def main():
    v=book();G=lambda n:v[n][0];F=19.512322332148738;A=42.70552360029896*.76;should=tan(radians(3)+atan(.23))*F
    # Reuse 80g axial witness as independent fixed-force mesh benchmark, NOT the new case.
    barrel=G('funnel and three dog guides');dog=G('dog and axial pin 0');guest=tx(G('tail with three V keys'),reg(0,0))
    lp=json.loads((ROOT/'unlock102.json').read_text())['supported_sensitivities'][5]['solutions']['signed_tripod_with_other_side_reaction']['maxima'];assert lp
    fp=lp['peak_pin_normal_no_extra_N'];w=drive(.23)/(13.5*cos(radians(20))*cos(atan(1/12)))
    guide_load=[(-13.90,rect(-1.9,7.31,1.9,7.51),[-A,0,0]),(-12.05,rect(-1.9,9.28,1.9,9.48),[A-F,0,0])]
    cam=G('blind track plate') ^ B(-11.80,-9.42,-3.4,3.4,7.30,13.1)
    # Include entire axial face width of a real cut tooth and material under it.
    wq=rx(G('wheel 108'),.03818)^B(-9.42,-3.40,-1.24,-.55,12.90,13.81)
    cc=G('head upper casting')^B(-15.80,-9.58,-4.5,4.5,10,15.)
    # A band on the actual tooth around the phase-zero nose witness; assigned load, not calculated patch.
    loadf=lambda z,n:(abs(z[:,0]+6.70)<.42)&(abs(z[:,1]+.893)<.16)&(abs(z[:,2]-13.64)<.15)&(n[:,1]<-.5)
    sets=[
        ('dog_toe',dog,'H1025',lambda p:(abs(p[:,0]+13.85)<1e-6)&(p[:,2]>7.30),lambda z,n:(n[:,0]>.98)&(z[:,2]>=5.5)&(z[:,2]<6.68)&(z[:,0]<-12.),[-F,0,-should],.035),
        ('shoulder',guest,'H1025',lambda p:abs(p[:,0]+16.45)<1e-6,lambda z,n:(n[:,0]<-.99)&(z[:,0]>-12.11)&(z[:,0]<-12.01)&(abs(z[:,1])<1.9)&(z[:,2]>5.50),[F,0,should],.35),
        ('pin',dog,'H1025',lambda p:p[:,0]<-12.4,lambda z,n:(z[:,0]>-11.78)&(n[:,2]>.8),[0,0,-fp],.025),
        ('track',cam,'H1025',lambda p:(abs(p[:,1])>3.3999)|(p[:,0]>-9.425),lambda z,n:(n[:,2]<-.80)&(z[:,2]>10)&(z[:,2]<10.40)&(abs(z[:,1])<.5)&(z[:,0]<-9.76),[0,0,fp],.05),
        ('wheel',wq,'C95400',lambda p:p[:,2]<12.901,loadf,[0,w*cos(radians(20)),-w*sin(radians(20))],.005),
        ('frame_sector',cc,'7075-T6',lambda p:p[:,0]>-9.585,lambda z,n:(z[:,0]<-15.77)&(n[:,0]<-.99)&(abs(z[:,1])<1.9),[-F,0,-should],.08)]
    rows={k:[] for k,*_ in sets};rows['slot']=[]
    for fac,cap in [(1.,2000),(.45,4200),(.2,6500)]:
        rows['slot'].append(axial(barrel,.65*fac,cap,'H1025',lambda p:abs(p[:,0]+11.80)<1e-6,guide_load))
        for nm,q,mat,cl,pa,force,step in sets:
            res=body(q,step*fac,cap,mat,cl,pa,force);rows[nm].append(res);print(nm,res['vm_peak_MPa'],flush=True)
    emit('fe102',meshes=rows,allowable_MPa={'H1025':500,'C95400':110.5,'7075-T6':251.5},installed=False)
if __name__=='__main__':main()
