from common101 import *
from shapely.geometry import Polygon,box as rect
from scipy.optimize import minimize_scalar
def hertz(fn,L,R,nu=.33):
    E=1/((1-.30**2)/197000+(1-nu**2)/110000)
    p=sqrt(fn*E/(pi*L*R));h=sqrt(4*fn*R/(pi*L*E))
    def vm(z):
        s1=-1/sqrt(1+z*z);s2=-((1+2*z*z)/sqrt(1+z*z)-2*z);s3=nu*(s1+s2)
        return sqrt(((s1-s2)**2+(s2-s3)**2+(s3-s1)**2)/2)
    a=minimize_scalar(lambda z:-vm(z),bounds=(0,4),method='bounded')
    return dict(force_N=fn,contact_length_mm=L,effective_R_mm=R,p0_MPa=p,half_width_mm=h,
        subsurface_centerline_vm_MPa=-a.fun*p,vm_depth_mm=h*a.x,
        L_times_R_for_centerline_VM_below_110p5_mm2=L*R*(-a.fun*p/110.5)**2)
def calc(m,origin):
    bx=box(m);tor,k,e=drive(MU);R=6.15
    pts=R*np.array([[-sin(radians(a)),cos(radians(a))] for a in t.DOG_ANGLES])
    mat=np.array([np.ones(3),pts[:,1],-pts[:,0]])
    allcases=[]
    for fx in bx[:2]:
        for sign in product((-1,1),repeat=5):
            fy,fz,mx,my,mz=np.array(bx[2:])*sign
            # CAD +x inwards; declared axial pull fx is positive outwards.
            # balance in the axial +/-x reaction pair represented at the same dog radius.
            my-=origin*fz;mz+=origin*fy
            a=np.linalg.solve(mat,np.array([fx,my,mz]));pos=np.maximum(0.,a)
            # Slot tilt under overhung axial nose load: high/low end opposing normals.
            n_hi=pos*(7.30-R)/(9.5-7.3);n_lo=pos+n_hi
            radial=MU*(pos+n_hi+n_lo)/(1-MU*k)
            hot=max(pos)
            allcases.append(dict(external=[-fx,fy,fz,mx,-my-origin*fz,-mz+origin*fy],signed_axial_N=a.tolist(),
                                  retained_side_loads_N=pos.tolist(),slot_high_N=n_hi.tolist(),slot_low_N=n_lo.tolist(),retract_radial_N=radial.tolist(),
                                  ring_torque_Nmm=sum(radial)*k*11.25,peak_shoulder_N=hot))
    worst=max(allcases,key=lambda q:q['ring_torque_Nmm'])
    high=max(allcases,key=lambda q:q['peak_shoulder_N'])
    F=high['peak_shoulder_N'];fr=max(high['retract_radial_N']);fn=fr/(cos(atan(1.9/(11.25*radians(30))))-MU*sin(atan(1.9/(11.25*radians(30)))))
    # Additional stipulated adverse direct radial load and guide side force.
    # A load-sharing sensitivity, NOT an upper bound on contact forces.
    ext=hypot(bx[2],bx[3]);extra=(ext+MU*(ext+bx[4]/R))/(1-MU*k)
    pnts=t.cyl_x(0,1,6.8).to_mesh64().vert_properties
    from scipy.spatial import ConvexHull
    yz=np.unique(np.array(pnts)[:,1:3],axis=0);poly=Polygon(yz[ConvexHull(yz).vertices])
    ps=[]
    for tip in [5.5,6.7,6.78,6.795,6.799]:
        area=poly.intersection(rect(-1.9,tip,1.9,10)).area
        ps.append(dict(tip_mm=tip,area_mm2=area,holding_witness_load_fixed_nominal_MPa=F/area,pure_axial_tension_uniform_thirds_MPa=bx[1]/3/area))
    def tooth(tq):
        ft=tq/13.5
        return dict(torque_Nmm=tq,tangential_N=ft,lewis_nominal_MPa=ft/(4*.25*.45),lewis_3p5mm_width_MPa=ft/(3.5*.25*.45),
                    hertz_provisional=hertz(ft/cos(radians(20))/cos(atan(1/12)),4.,1.5))
    return dict(mass_g=m,external_moment_shift_mm=origin,corner_count=len(allcases),peak_torque=worst,largest_local_load=high,
        full_motor_torque_Nmm=tor,friction_angle_pressure_sensitivity_with_direct_lateral_Nmm=worst['ring_torque_Nmm']+extra*k*11.25,
        ideal_torque_ratio=tor/worst['ring_torque_Nmm'],shoulder_and_dog_projected_contact=ps,
        slot_nominal_minimax_pressure_N_over_full_projected_MPa=max(high['slot_low_N'])/(3.8*2.2),
        dog_nominal_root_bending_MPa=6*F*(7.3-R)/(3.8*1.75**2),bronze_cam_axial_follower_line_screen=hertz(fn,1.1,.7),
        conditional_worm_teeth={'retract':tooth(worst['ring_torque_Nmm']),'simple_bore':tooth(e*(20+MU*ext)),'rated_motor':tooth(tor)})
def main():
    emit('stress101',yield_MPa=dict(H1025=1000,C95400=221,Al7075T6=503),
         cases=[calc(m,o) for m in MASSES for o in [0,3.4]],installed_2x=False)
if __name__=='__main__':main()
