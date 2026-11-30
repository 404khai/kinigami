"""Loaded side-contact release branch: 6D equilibrium with sliding bore friction, no velocity."""
from common101 import *
from scipy.optimize import linprog
def branch(m,s,mu):
    # Choose an actual un-slotted facet with normal near +Y (or reflected).
    # Side-shift flange to coincide with a bore face (same phase, 48-sided polygons).
    # First project an applied load onto the contacting side. Use a fixed +Y facet
    # and individual full-box signs; failures are only for this side/pose.
    a=pi/48;v=np.array([0,cos(a),sin(a)]);et=np.array([0,-sin(a),cos(a)])
    off=(7.3-6.8)*cos(a)*v
    xx=(max(-12.60-s,-14.5),min(-11.10-s,-9))
    if xx[0]>=xx[1]-1e-8:return None
    shifted=t.build_guest_stud(s).translate(off);bar=t.build_host_barrel()
    if (bar^shifted).volume()>1e-8:return None
    dogs=t.build_dogs(45)
    if any((z^shifted).volume()>1e-8 for z in dogs):return None
    # Entire pusher face still backed by translated guest tip; local outward -x,
    # bore slides axially and friction on guest points +x (stationary host).
    ctr=np.array([-10.8-s,0,0]);cols=[];pusher=[]
    def col(p,f,push):
        cols.append(np.r_[f,np.cross(p-ctr,f)]);pusher.append(float(push))
    for phi in np.arange(48)*2*pi/48:
        p=ctr+5*np.array([0,cos(phi),sin(phi)])
        for q in np.arange(16)*2*pi/16:
            col(p,np.array([-1.,mu*cos(q),mu*sin(q)]),1)
    for x,h in product(xx,[-1,1]):
        p=np.array([x,0.,0.])+v*(7.3*cos(a))+et*h*6.8*sin(a)
        col(p,-v+[mu,0,0],0)
    A=np.array(cols).T;bx=box(m);count=0;reduced=[]
    for f in bx[:2]:
        for sn in product([-1,1],repeat=5):
            wr=np.r_[-f,np.array(bx[2:])*sn];r=linprog(pusher,A_eq=A,b_eq=-wr,method='highs')
            count+=int(r.success)
    # Lateral load directly along the wall normal, no imposed bend/roll, plus 20N axial compression.
    lat=min(bx[2]/v[1],bx[3]/v[2])
    for moment in [0.,bx[4],-bx[4]]:
        wr=np.r_[20.,(lat*v)[1:],moment,0.,0.]
        rr=linprog(pusher,A_eq=A,b_eq=-wr,method='highs')
        reduced.append(dict(lateral_N=lat,roll_Nmm=moment,feasible=rr.success,min_disk_force_N=rr.fun if rr.success else None))
    return dict(guest_displacement_mm=s,radial_offset_mm=float(np.linalg.norm(off)),bore_interval_x_mm=xx,
       mass_g=m,mu=mu,full_box_corners_feasible_of_64=count,selected_witnesses=reduced)
if __name__=='__main__':
    rows=[branch(m,s,mu) for m,s,mu in product(MASSES,[1.,1.9,2.5,3.0], [0.,.23])]
    emit('bore101',side_contact=[r for r in rows if r],moment_datum='moving pusher face center',
        limited_to='aligned guest, one real unslotted +Y bore facet, unrotated sliding, sticking disk; no claim every alternate cocked configuration jams')
