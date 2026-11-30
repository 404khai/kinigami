from common101 import *
import manifold3d as m
def main():
    b=t.build_host_barrel();g=t.build_guest_stud();ring=t.build_cam_ring(0);d=t.build_dogs(0)[0]
    w,mt=t.build_worm_and_miter()
    rows=[]
    for angle,dog in zip(t.DOG_ANGLES,t.build_dogs(0)):
        out=np.array([0,-sin(radians(angle)),cos(radians(angle))])*1.35
        s=m.Manifold.batch_hull([dog,dog.translate(out.tolist())])
        # Convex superset of the entire continuous straight sweep, not just stations
        row={n:s.min_gap(q,4) for n,q in [('barrel',b),('ring',ring),('guest',g)]}
        assert min(row.values())>.039
        rows.append(dict(clock_deg=angle,sweep_min_gap_mm=row,end_tip_radius_mm=6.85))
    # Shoulder is the largest retaining radius inside the dog band along outward removal;
    # front cone initially lies entirely ahead of all dogs and moves away.
    # Smooth or polygonal ring? Face lever for a unit normal through point on facet.
    ang=2.;ya=.02;r=12.55;mid=radians(ang-3.75)
    # closest polygon facet for near +Z face at positive Y (rotX sign convention).
    # get exact facet coefficients; choose outward escape contact reached by tilted/shifted dog
    poly=t.build_cam_ring(ang).to_mesh64()
    pts=np.asarray(poly.vert_properties)[:,:3][poly.tri_verts]
    normals=np.cross(pts[:,1]-pts[:,0],pts[:,2]-pts[:,0])
    normals/=np.linalg.norm(normals,axis=1)[:,None]
    inner=(np.max(np.abs(np.linalg.norm(pts[:,:,1:],axis=2)-r),axis=1)<1e-6)&(abs(normals[:,0])<1e-7)
    loc=np.asarray(d.to_mesh64().vert_properties)[:,:3];loc=loc+[0,ya,0]
    best=None
    for tri,nn in zip(pts[inner],normals[inner]):
        u=-nn
        if u[2]<.3:continue
        c=tri[0]@u
        dis=(c-loc@u)/u[2]
        i=np.argmin(dis)
        if best is None or dis[i]<best[0]:
            p=loc[i]+[0,0,dis[i]]
            best=(float(dis[i]),float(np.cross(p,u)[0]),p.tolist(),u.tolist())
    assert best[0]>1.35
    # Fixed-tilt admissible escape branch: support contact approaches the tilted dog face
    # at the head outer corner; virtual work F_x dx = Q_r dr. Not a trajectory prediction.
    p=np.array([-13.525,0.,8.4]);q=d.translate(-p).rotate([0,1,0]).translate(p)
    sweep=m.Manifold.batch_hull([q,q.translate([0,0,1.40])]);touch=[]
    for rad in [0,0.5,1.,1.2]:
        v=q.translate([0,0,rad]);lo,hi=0.,.15
        for _ in range(38):
            mid=(lo+hi)/2
            if (v^g.translate([-mid,0,0])).volume()>1e-13:hi=mid
            else:lo=mid
        touch.append([rad,hi])
    tilt=dict(tilt_deg=1,contact_guest_extraction_vs_radial_mm=touch,ring_min_gap_for_1p4mm_sweep=sweep.min_gap(ring,1),barrel_min_gap_for_sweep=sweep.min_gap(b,1),
              measured_outward_dog_force_per_axial_N=(touch[-1][1]-touch[0][1])/1.2,theoretical=tan(radians(1)))
    assert abs(tilt['measured_outward_dog_force_per_axial_N']-tilt['theoretical'])<1e-5
    pinplay=degrees(atan2(.04,10.60))
    L=degrees(atan(1/12));worms=[]
    for mu in [0,.12,.15,.18,.20,.23]:
        worms.append(dict(mu=mu,friction_angle_deg=degrees(atan(mu)),reverse_resisting_torque_per_tangential_wheel_force_Nmm=1.5*tan(atan(mu)-atan(1/12)),self_lock=mu>1/12))
    emit('retention101',tilted_unsupported_dog=tilt,continuous_sweeps=rows,ring_angle_fixed_deg=0.,dog_release_stroke_mm=1.35,
         ideal_dwell_torque_per_unit_force_Nmm=0.,positive_engagement_lost_mm=1.30,
         facet_contact_at_2deg_y_shift_002_mm=best,
         actual_rim_facets=48,ideal_chord_normal_lever_limit_mm=r*sin(pi/48),
         pin_tangential_play_example_mm=.04,effective_phase_error_deg=pinplay,guarded_interval_deg=[pinplay,15-pinplay],
         ramp_dr_dtheta_mm_per_rad=1.9/radians(30),lead_angle_deg=L,threshold_mu=1/12,worm_cases=worms,
         smooth_worm_ring_gap_mm=w.min_gap(ring,1),motor_miter_gap_mm=t.build_chassis_and_internals()['motor_coupler'].min_gap(mt,15),
         ejector_ring_gap_mm=t.build_ejector(0).min_gap(ring,12),barrel_chassis_gap_mm=b.min_gap(t.build_chassis_and_internals()['chassis_7075'],1),
         installed_retention=False)
if __name__=='__main__':main()
