from common101 import *
import manifold3d as m
from scipy.optimize import linprog

def crown():
    # Revolved 16-chord approximation to spherical band; preserves flat shoulder.
    xx=np.linspace(-12.60,-11.10,17);rr=np.sqrt(6.8**2-(xx+11.85)**2)
    band=m.Manifold.batch_boolean([t.frustum_x(x,y,r,s) for x,y,r,s in zip(xx,xx[1:],rr,rr[1:])],m.OpType.Add)
    return t.frustum_x(-16,-14.5,8.95,7.45)+t.cyl_x(-14.5,-12.6,5.4)+band+t.frustum_x(-11.10,-10.8,rr[-1],6.5)
def short():
    # Explicit alternate stand-alone nose coupon, origin at inner funnel throat.
    wall=t.cyl_x(-1,0,11)-t.frustum_x(-1.01,.01,8.31,7.29)
    dogs=[];closed=[]
    for a in t.DOG_ANGLES:
        wall=wall-t.rot_x(t.box_c(-.98,-.72,-1.94,1.94,6.5,11.1),a)
        closed.append(t.rot_x(t.box_c(-.95,-.75,-1.9,1.9,5.5,10.5),a))
        dogs.append(t.rot_x(t.box_c(-.95,-.75,-1.9,1.9,8.35,13.35),a))
    guest=t.cyl_x(-2.2,-.7,5.4)+t.cyl_x(-.7,-.15,6.8)+t.frustum_x(-.15,0,6.8,6.65)
    return wall,guest,sum(dogs[1:],dogs[0]),sum(closed[1:],closed[0])
def side_cases(s,g,b,ds,center,diskx):
    # Off-axis tilt about flange midplane, plate at nominal touching face.
    rows=[]
    for deg,off in [(0,0),(0,.49),(2,0),(5,.25),(10,0),(15,.49),(-10,-.49)]:
        q=t.rot_z(g,deg,(center,0,0)).translate([-s,off,0]);disk=t.cyl_x(diskx-s,diskx+1-s,5)
        rows.append(dict(tilt_deg=deg,offset_mm=off,barrel_overlap_mm3=max(0.,(q^b).volume()),
            dog_overlap_mm3=max(0.,(q^ds).volume()),pusher_overlap_at_flat_nominal_mm3=max(0.,(q^disk).volume()),
            barrel_gap_mm=q.min_gap(b,15),dog_gap_mm=q.min_gap(ds,15)))
    return rows
def disc_lp(m,outer):
    # Entire face is genuinely available on the centered member; use registered face
    # center as moment datum. Circumscribed friction polygon gives an upper bound.
    n=16;direc=np.arange(n)*2*pi/n;mu=MU/(cos(pi/n) if outer else 1.)
    f=np.column_stack((-np.ones(n),mu*np.cos(direc),mu*np.sin(direc)))
    rh=t.cyl_x(0,1,5).to_mesh64().vert_properties
    points=np.unique(np.array(rh)[np.array(rh)[:,0]<.01,1:3],axis=0)
    A=np.concatenate([np.c_[f,np.cross([0,y,z],f)] for y,z in points],axis=0).T
    _,W,*rest=box(m);count={};frac=1e9;worst=None
    for comp in [20.,0.,-W]:
        ok=0
        for sign in product([-1,1],repeat=5):
            wr=np.array(rest)*sign;rhs=np.r_[-comp, -wr]
            r=linprog(np.zeros(A.shape[1]),A_eq=A,b_eq=rhs,method='highs')
            ok+=int(r.success)
            if comp==20.:
                eq=np.c_[A,np.r_[0,wr]];c=np.zeros(eq.shape[1]);c[-1]=-1
                h=linprog(c,A_eq=eq,b_eq=np.r_[-20.,np.zeros(5)],method='highs');assert h.success
                if h.x[-1]<frac:frac=float(h.x[-1]);worst=sign
        count[str(comp)]=ok
    return dict(friction_polygon='outer' if outer else 'inner',all_signs_satisfiable_of_32_by_compression_N=count,
        worst_5D_box_fraction_at_20N=frac,limiting_signs=worst)
def main():
    b=t.build_host_barrel();ds=t.build_dogs(45);ds=sum(ds[1:],ds[0]);g=t.build_guest_stud();c=crown()
    wb,sg,sd,sc=short();variants={}
    for name,guest,bar,dogs,center,diskx,ss in [('baseline',g,b,ds,-11.85,-10.8,[0,.25,1.,1.9,2.5,3.4,3.7,4.9,5.2,5.45,5.5]),('crown',c,b,ds,-11.85,-10.8,[0,1.9,3.4,3.7,5.2,5.45]),('direct_short_funnel',sg,wb,sd,-.425,0.,[0,.25,.5,.99,1.,1.05,1.5])]:
        rows={str(s):side_cases(s,guest,bar,dogs,center,diskx) for s in ss}
        assert all(row[0]['barrel_overlap_mm3']<1e-9 and row[0]['dog_overlap_mm3']<1e-9 for row in rows.values())
        variants[name]=rows
    # Enclosing sphere for head, neck and lead-in, NOT wider seating cone or guest body
    # Each section radius/axial offset has maximal norm at an endpoint (convex).
    r=max(hypot(y,x+11.85) for x,y in [(-14.5,5.4),(-12.6,6.8),(-11.1,6.8),(-10.8,6.5)])
    bore=7.30*cos(pi/48);beta=asin(r/bore)+pi/48
    rows=[]
    for mass in MASSES:
        bx=box(mass);lat=hypot(*bx[2:4]);tc,k,e=drive(MU)
        rows.append(dict(mass_g=mass,table_box=bx,F_lateral_N=lat,M_bend_resultant_Nmm=hypot(*bx[5:]),ideal_ejector_N=tc/e,
            hypothetical_external_fixture=dict(radial_plane_spacing_mm=10.,max_plane_radial_N=hypot(bx[2]/2+bx[6]/10,bx[3]/2+bx[5]/10),opposed_roll_pad_5mm_radius_force_each_N=bx[4]/10,net_axial_range_N=list(bx[:2])),single_side_bore_drag_only_total_axial_N=20+MU*lat,pusher_terminal_dry_deficit_N=lat-20*MU,
            terminal_roll_dry_bound_Nmm=20*MU*5,terminal_roll_required_Nmm=bx[4],
            dry_45deg_max_transverse_at_20N=20/tan(pi/4-atan(MU)),faceted_dry_funnel_max_transverse_at_20N=20/tan(atan(cos(pi/48))-atan(MU)),dry_45deg_lateral_minus_bound=lat-20/tan(pi/4-atan(MU)),
            zero_compression_max_cone_normal_N=0.,pusher_only_cone=[disc_lp(mass,o) for o in (False,True)]))
    emit('separation101',cases=rows,variant_pose_tests=variants,zero_velocity_credit=True,datum_for_disc_lp='pusher face center; pure-force deficit independent of moment datum',
        head_bounding_sphere_radius_mm=r,minimum_bore_apothem_mm=bore,opposite_flat_bore_diametral_spare_mm=2*(bore-r),
        one_side_normals_cone_half_angle_deg=degrees(beta),one_side_dry_no_selfstress_slack=cos(beta)-MU*sin(beta)-MU**2,
        bore_full_radius_trailing_edge_exit_mm=3.4,tip_final_bore_exit_mm=3.7,tip_final_mouth_exit_mm=5.2,
        nominal_disk_to_tip_gap_mm=.05,max_centered_guest_travel_from_5p5_pusher_mm=5.45,
        open_gap_at_end_mm=.25,short_funnel=dict(length_mm=1.,closed_dog_vs_guest_gap_mm=sc.min_gap(sg,.1),
        open_dog_vs_stock_overlap_mm3=max(0.,(sd^wb).volume()),retract_mm=2.85,root_axial_thickness_mm=.20,section_modulus_ratio=(.20/1.75)**2,
        crown_equatorial_R_mm=6.8,crown_edge_R_mm=sqrt(6.8**2-.75**2)),
        single_side_bore_quasistatic_full_box=False,full_box_escape=False)
if __name__=='__main__':main()
