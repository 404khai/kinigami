from core import *
from scipy.optimize import linprog
X=np.array([1.,0.,0.]);ORIGIN=-16.;RS=6.15;SX=26.48-38.5-(RS-5.4)*tan(radians(3));DIRS=[np.array([0,-sin(i),cos(i)]) for i in np.radians([0,120,240])]
def corners(m):
    b=boxes(m)
    for pull in b[:2]:
        for sign in product((-1.,1.),repeat=5):
            w=np.r_[-pull,np.array(b[2:])*sign];at=w.copy();at[3:]+=np.cross((ORIGIN-SX)*X,w[:3]);yield w,at
def cam(mu,r):
    slope=1.90/radians(30);return tan(atan(slope/r)+atan(mu))
def tooth(mu):return tan(radians(3)+atan(mu))
def allocate(A,mu,r,lat=0,roll=0):
    # Adverse added force assigned to same dog for local contact sensitivity.
    # Assume no extra fit/preload self-stress. No friction credit subtracting guide force.
    k=cam(mu,r);Q=tooth(mu)+mu*(1+2*(7.30-RS)/(9.50-7.30))
    fr=A*Q/(1-mu*k); fr[np.argmax(A)]+=(lat+mu*(lat+abs(roll)/RS))/(1-mu*k)
    return dict(torque_Nmm=sum(fr)*r*k,radial_N=fr.tolist(),largest_pin_normal_N=max(fr)/(cos(atan(1.9/radians(30)/r))-mu*sin(atan(1.9/radians(30)/r))),radius_mm=r)
def demand(A,mu,lat=0,roll=0):
    rr=[allocate(A,mu,r,lat,roll) for r in [9.3,10.6,11.2]]
    return max(rr,key=lambda q:q['torque_Nmm'])
def assess(m,mu):
    cols=[];g=[];loc=[]
    def add(p,f,name):
        g.append(name);cols.append(np.r_[f,np.cross(p,f)]);loc.append(p)
    for v in DIRS:add(RS*v,X+tooth(mu)*v,'dog')
    for i in np.arange(24)*2*pi/24:
        v=np.array([0,-sin(i),cos(i)]);et=np.cross(X,v)
        for rr,ax,n,sl,name in [(8.2,-15.25,(-X-v)/sqrt(2),(-X+v)/sqrt(2),'seat'),(6.8,-11.90,-v,X,'bore')]:
            for a in np.arange(12)*2*pi/12:add((ax-SX)*X+rr*v,n+mu*(et*cos(a)+sl*sin(a)),name)
    g=np.asarray(g);mat=np.array(cols).T;loc=np.asarray(loc);res={}
    for selector in ['all_sides_relaxed','loaded_side_within_15deg','signed_tripod_with_other_side_reaction']:
        hits=[];local=[]
        for w,eq in corners(m):
            if selector.startswith('signed'):
                yz=np.array(DIRS)*RS
                A=np.maximum(0.,np.linalg.solve(np.array([np.ones(3),yz[:,2],-yz[:,1]]),-eq[[0,4,5]]))
                rr=0.
            else:
                keep=(g!='bore')|(loc[:,1:]@w[1:3]>=6.8*np.linalg.norm(w[1:3])*cos(radians(15))-1e-10)
                bounds=[(0,None) if z or selector.startswith('all') else (0,0) for z in keep]
                lp=linprog(np.ones(mat.shape[1]),A_eq=mat,b_eq=-eq,bounds=bounds,method='highs')
                if not lp.success:
                    assert lp.status==2;continue
                rr=max(abs(mat@lp.x+eq));A=lp.x[:3]
            dry=demand(A,mu);ad=demand(A,mu,hypot(*w[1:3]),w[3])
            hits.append(dict(wrench_at_datum=w.tolist(),axial_dog_reactions_N=A.tolist(),residual_N_or_Nmm=rr,dog=dry,superposed_direct_side=ad))
            local.append(dict(peak_axial_N=max(A),peak_pin_normal_no_extra_N=max(allocate(A,mu,r)['largest_pin_normal_N'] for r in [9.3,10.6,11.2]),
                  peak_pin_normal_if_side_on_single_pin_N=max(allocate(A,mu,r,hypot(*w[1:3]),w[3])['largest_pin_normal_N'] for r in [9.3,10.6,11.2])))
        res[selector]=dict(feasible=len(hits),maxima={k:max(z[k] for z in local) for k in local[0]} if hits else None,
            worst_assignment=max(hits,key=lambda q:q['dog']['torque_Nmm']) if hits else None,
            worst_superposition=max(hits,key=lambda q:q['superposed_direct_side']['torque_Nmm']) if hits else None)
    return dict(mass_g=m,mu=mu,available_Nmm=drive(mu),solutions=res)
if __name__=='__main__':
    m=stock_mass(book());emit('unlock102',datum_x_mm=ORIGIN,shoulder_x_mm=SX,undercut_deg=3.,supported_sensitivities=[assess(mm,mu) for mm in [60.,m,70.] for mu in [0.,.12,.23]])
