from core import *
def first(test,hi,threshold=1e-11):
    lo=0.;assert test(hi)>threshold
    for _ in range(31):
        mid=(lo+hi)/2
        if test(mid)>threshold:hi=mid
        else:lo=mid
    return hi
def main():
    v=book();cam=v['blind track plate'][0];dog=v['dog and axial pin 0'][0];guest=tx(v['tail with three V keys'][0],reg(0,0));guide=v['funnel and three dog guides'][0]
    rows=[];tip=5.5
    for a in [0,120,240]:
        c=rx(cam,-a);d=rx(v['dog and axial pin '+str(a)][0],-a)
        # Crop stock near this one pin; full closed slot remains in original part.
        for ph in [0.,.17,.49,.82,7.25,14.5,14.99,15.]:
            def stroke(phi,sg):
                side=rx(c,phi)^B(-11.80,-9.42,-1.6,1.6,7.5,11.)
                return first(lambda h:(d.translate([0,0,sg*h])^side).volume(),.40)
            for sg in [-1,1]:
                s=stroke(ph,sg); slope=(stroke(ph+.002,sg)-stroke(ph-.002,sg))/radians(.004)
                rows.append(dict(dog_deg=a,cam_deg=ph,sign=sg,first_wall_radial_travel_mm=s,
                    effective_signed_lever_mm_per_unit_outward_dog_N=sg*slope))
    # Is there a connected driven path on the nominal centred branch and an outward stop under fixed ring?
    radat=lambda t:5.50+1.9*np.clip((t-15)/30,0,1)
    path=[dict(theta=t,pin_cam_overlap=max(0.,(dog.translate([0,0,radat(t)-tip])^rx(cam,t)).volume())) for t in np.arange(0,90.01,.5)]
    p,n=normals(guest);mask=(n[:,0]<-.99)&(p[:,:,0].min(1)>-12.11)&(p[:,:,0].max(1)<-12.00);projections=[]
    for a in (0,120,240):
        dr=np.array([0,-sin(radians(a)),cos(radians(a))]);et=np.cross([1,0,0],dr)
        z=p@dr;y=p@et
        ix=mask&(z.max(1)>5.5)&(y.min(1)<1.90)&(y.max(1)>-1.90)
        # Worst rotation of an arbitrary unit normal through 1 degree towards radial.
        for ni in n[ix]:
            k=ni@dr;kp=k*cos(radians(1))+sqrt(1-k*k)*sin(radians(1))
            projections.append(dict(dog_deg=a,radial_sine=k,tilted_radial_sine=kp,tilted_elevation_deg=degrees(asin(kp))))
    free=first(lambda u:(guest.translate([-u,0,0])^dog).volume(),.2)
    slide=[]
    for dd in list(np.linspace(0,1.27,32))+[1.285,1.295,1.299,1.30,1.40,1.90]:
        d=dog.translate([0,0,dd]);out=lambda x:(guest.translate([-x,0,0])^d).volume()
        seated=max(0.,out(0.));ss=first(out,.2) if out(.2)>1e-11 else None
        slide.append(dict(dog_radial_stroke_mm=dd,seated_overlap_mm3=seated,pull_to_load_shoulder_mm=ss,
                     inward_reseat_from_first_contact_mm=free-ss if ss is not None else None))
    assert max(r['seated_overlap_mm3'] for r in slide)<1e-9
    # Ground ring: finite initial dog tilt (about through-pin tangential axis, no artificial radial pin shift).
    tilt=[]
    for ang in [-1.,0.,1.]:
        d=tx(dog,R('y',ang,[-11.78,0,9.30]))
        tilt.append(dict(deg=ang,guide_overlap=max(0.,(d^guide).volume()),parked_cam_overlap=max(0.,(d^cam).volume()),
                         toe_tip_z=xyz(d)[:,2].min(),first_radial_wall_mm=first(lambda u:(d.translate([0,0,u])^cam).volume(),.40)))
    emit('retention102',concentric_smooth_guest_torque_Nmm=0.,nominal_shoulder_pull_before_contact_mm=free,
         loaded_release_geometry=slide,fixed_ring=rows,undercut_facets=projections,tilt_trials=tilt,centered_open_path=path,
         nominal_wall_limit_mm=max(r['first_wall_radial_travel_mm'] for r in rows),max_facet_lever_mm=max(abs(r['effective_signed_lever_mm_per_unit_outward_dog_N']) for r in rows),
         residual_support_mm_at_1deg=min(6.8*cos(pi/64)-r['toe_tip_z']-r['first_radial_wall_mm'] for r in tilt))
if __name__=='__main__':main()
