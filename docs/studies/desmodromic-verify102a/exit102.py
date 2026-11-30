from core import *
from scipy.optimize import linprog
def support(m,verts,mu):
    bx=boxes(m);lat=hypot(*bx[2:4]);tw=bx[4];radii=np.linalg.norm(verts[:,1:],axis=1);R=max(radii);rows=[]
    # Exact polyhedral normal support from the vertices, inscribed / circumscribed friction discs.
    for side in [1.,1/cos(pi/16)]:
        U=np.arange(16)*pi/8;f=np.c_[-np.ones(16),mu*side*np.cos(U),mu*side*np.sin(U)]
        A=np.vstack([np.c_[f,np.cross(p,f)] for p in verts]).T
        fractions=[]
        for sig in product((-1.,1.),repeat=5):
            w=np.array(bx[2:])*sig;ae=np.c_[A,np.r_[0.,w]];c=np.zeros(ae.shape[1]);c[-1]=-1
            lp=linprog(c,A_eq=ae,b_eq=[-20,0,0,0,0,0],method='highs');assert lp.success
            fractions.append(lp.x[-1])
        rows.append(min(fractions))
    return dict(mass_g=m,mu=mu,normal_only_weight_N=bx[1],box=bx,lateral_N=lat,pusher_plane_roll_Nmm=tw,
                lateral_deficit_N=lat-20*mu,roll_deficit_Nmm=max(0,tw-20*mu*R),
                five_component_fraction_at_20N=rows,required_flat_table_mu_if_weight_alone=(lat-20*mu)/bx[1],
                max_table_horizontal_friction_if_mu023_and_weight_alone_N=.23*bx[1])
def main():
    v=book();m=stock_mass(v);g=tx(v['tail with three V keys'][0],reg(0,0));bar=v['funnel and three dog guides'][0]
    dog=sum((tx(v['dog and axial pin '+str(a)][0],poses(45,0)['dog'+str(a)]) for a in [120,240]),tx(v['dog and axial pin 0'][0],poses(45,0)['dog0']))
    pusher=v['ejector fork and pins'][0];pv=xyz(pusher);x0=pv[:,0].min();verts=np.unique(pv[abs(pv[:,0]-x0)<1e-6]-[x0,0,0],axis=0)
    head=g^B(-14.49999,-10.79999,-7,7,-7,7);ctr=np.array([-11.85,0,0]);encl=max(np.linalg.norm(xyz(head)-ctr,axis=1))
    aper=7.30*cos(pi/64);beta=asin(encl/aper)+pi/64
    p,n=normals(bar);cone=(p[:,:,0].min(1)<-14.55)&(n[:,0]<-.6)&(n[:,0]>-.8)
    cone_deg=np.degrees(np.arcsin(abs(n[cone,0])));assert len(cone_deg)>10
    rows=[]
    for s in [0.,.05,.25,1.,1.9,2.5,3.399,3.4,3.699,3.7,4.,4.9,5.199,5.20,5.45]:
        q=g.translate([-s,0,0]);assert (q^bar).volume()<1e-8 and (q^dog).volume()<1e-8
        vals=[]
        for dy in [0.,.25]:
            def intvol(a):return (tx(g,R('z',a,ctr)).translate([-s,dy,0])^(bar+dog)).volume()
            hi=next((float(a) for a in range(0,36) if intvol(a)>1e-8),None)
            if hi is not None:
                lo=max(hi-1,0)
                for _ in range(17):
                    mid=(lo+hi)/2
                    if intvol(mid)>1e-8:hi=mid
                    else:lo=mid
            vals.append(dict(y_mm=dy,first_positive_deg=hi,scope='one plane to 35 deg; 1e-8 mm3 volume threshold'))
        rows.append(dict(s_mm=s,centered_barrel_gap_mm=q.min_gap(bar,8),centered_open_dog_gap_mm=q.min_gap(dog,8),
            tip_beyond_mouth_mm=-16.-q.bounding_box()[3],tilt=vals))
    # Exact PL translational sweep: every newly occupied point is on a forward
    # face at some intermediate time. Extrude each such triangle, union with start.
    import manifold3d as mf
    tri,n=normals(g);dv=np.array([-5.45,0.,0.]);front=tri[n@dv>1e-10]
    swept=mf.Manifold.batch_boolean([g]+[mf.Manifold.hull_points(np.vstack([t,t+dv])) for t in front],mf.OpType.Add)
    sweep=dict(forward_triangles=len(front),volume_mm3=swept.volume(),barrel_overlap_mm3=max(0.,(swept^bar).volume()),dog_overlap_mm3=max(0.,(swept^dog).volume()))
    assert sweep['barrel_overlap_mm3']<1e-8 and sweep['dog_overlap_mm3']<1e-8 and swept.volume()>=g.volume()
    emit('exit102',continuous_centered_guest_sweep=sweep,zero_velocity_credit=True,head_sphere_R_mm=encl,bore_apothem_mm=aper,diametral_spare_mm=2*(aper-encl),
         bore_normal_cone_deg=degrees(beta),frictionless_radial_margin=cos(beta),
         dry_radial_force_margin=cos(beta)-.23*sin(beta),funnel_face_deg=[min(cone_deg),max(cone_deg)],
         friction_angle_dry_deg=degrees(atan(.23)),axial_out_per_normal_on_sliding_cone=sin(radians(min(cone_deg)))-.23*cos(radians(min(cone_deg))),
         stroke_stations=rows,pusher_face_R_mm=max(np.linalg.norm(verts[:,1:],axis=1)),
         limits=[support(mass,verts,mu) for mass in [60.,m,70.] for mu in [0.,.23]])
if __name__=='__main__':main()
