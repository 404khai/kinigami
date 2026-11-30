"""Load screens on the revised stock. Assigned tractions, no fitted contact model."""
from audit import *
from nativefe import solve
from shapely.geometry import box as rect
from scipy.optimize import minimize_scalar
def line(F,L,R,E,nu):
    p=sqrt(F*E/(pi*L*R))
    def vm(u):
        a=-1/sqrt(1+u*u);b=-(1+2*u*u)/sqrt(1+u*u)+2*u;c=nu*(a+b)
        return sqrt(((a-b)**2+(a-c)**2+(b-c)**2)/2)*p
    z=minimize_scalar(lambda u:-vm(u),bounds=(0,4),method='bounded')
    return dict(N=F,length_mm=L,Rprime_mm=R,p0_MPa=p,centerline_vm_MPa=-z.fun)
def main():
    F=19.512322332148738 # frozen 101a mass=80 g, +3.4 mm adverse origin, not installed load
    # Same force and in-plane moment as shifted 101a coupon. Narrow rear lip loses central area to the enlarged pin port.
    A1=42.70552360029896*.76;A2=A1-F
    loads=[(-13.90,rect(-1.9,7.31,1.9,7.51),[-A1,0,0]),(-12.05,rect(-1.9,9.28,1.9,9.48),[A2,0,0])]
    q=v['funnel and three dog guides'][0]
    meshes=[solve(q,h,c,'H1025',lambda p:abs(p[:,0]+11.80)<1e-6,loads) for h,c in [(.65,2500),(.2925,5200),(.13,8500)]]
    # Pin diam 2.0, protruding into steel plate from x=-11.78 to -9.76.
    k=tan(atan(1.90/(11.25*radians(30)))+atan(.23))
    Fpin=(.23*(2*F*(1+(7.30-6.15)/(9.5-7.3)))/(1-.23*k))/(cos(atan(1.9/(11.25*radians(30))))-.23*sin(atan(1.9/(11.25*radians(30)))))
    pin=line(Fpin,2.02,1.,197000/(2*(1-.30**2)),.30)
    tor=23.96*108*.90*tan(atan(1/12))/tan(atan(1/12)+atan(.23))
    E=1/((1-.3**2)/197000+(1-.33**2)/110000)
    flank=line(tor/(13.5*cos(radians(20))*cos(atan(1/12))),6,1.5,E,.33)
    span=2*sqrt(1.75**2-(15.-13.75)**2)
    shorter=line(flank['N'],span,1.5,E,.33)
    # Inspect each actual outward guest shoulder facet overlapping clock-0 toe band.
    m=v['tail with three V keys'][0].to_mesh64();p=np.asarray(m.vert_properties[:,:3])[m.tri_verts]
    n=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]);ln=np.linalg.norm(n,axis=1);n/=np.maximum(ln,1e-100)[:,None]
    mask=(abs(n[:,0])>.99)&(n[:,0]<0)&(p[:,:,0].min(1)>26.39)&(p[:,:,0].max(1)<26.49)&(p[:,:,1].min(1)<1.91)&(p[:,:,1].max(1)>-1.91)&(p[:,:,2].max(1)>5.49)&(ln>1e-8)
    angles=np.degrees(np.arctan2(n[mask,2],-n[mask,0]))
    assert len(angles)>1
    save('mechanics',slot=meshes,slot_setup='Actual entire H1025 female head; fixed aft x=-11.80 face. Original 101a assigned 80 g witness, not installed barrel fit/load or mesh convergence. Enlarged pin passage removes center stock at rear patch.',undercut=dict(samples=len(angles),min_deg=min(angles),max_deg=max(angles),adverse_plus_one_degree=max(angles)+1),steel_pin=pin,steel_pin_yield_ratio=1000/pin['centerline_vm_MPa'],wheel=dict(material='C95400',physical_face_mm=6.,worm_OD_limited_projected_width_mm=span,conditional_if_L_equals_projected_span=shorter,optimistic_full_width_torque_at_110p5_Nmm=tor*(110.5/flank["centerline_vm_MPa"])**2,rated_torque_Nmm=tor,optimistic_full_face=flank,nominal_Lewis_MPa=tor/13.5/(6*.25*.45),LR_required_mm2=9*(flank['centerline_vm_MPa']/110.5)**2),limits='Hertz homogeneous centerline line-contact sensitivities only, assigned effective radius, length and force; no edge loading, Hertz surface tangential traction, true tooth patch, pressure fit, tilt, fatigue or shock. Negative normal projection is a local frictionless sign, not a six-DOF installed retention guarantee.')
if __name__=='__main__':main()
