from common101 import *
from scipy.optimize import linprog
def model(m,mu):
    # CAD +x points inward, shoulder face is x=0 here; CAD datum -16 => x=-3.4.
    # Registry relaxation: credit simultaneous unilateral contacts at all these points.
    cols=[]; points=[]; dirs=[]; group=[]
    def add(p,f,g):
        points.append(p);dirs.append(f);cols.append(np.r_[f,np.cross(p,f)]);group.append(g)
    for a in np.radians(t.DOG_ANGLES):
        v=np.array([0.,-sin(a),cos(a)])
        # action of the retracting dog on guest includes outward radial sliding friction.
        add(6.15*v,np.array([1.,0.,0.])+mu*v,'dog')
    for a in np.arange(24)*2*pi/24:
        v=np.array([0.,-sin(a),cos(a)]);et=np.array([0.,-cos(a),-sin(a)])
        x=np.array([1.,0.,0.])
        for R,ax,n,e,g in [(8.2,-2.65,(-x-v)/sqrt(2),(-x+v)/sqrt(2),'seat'),
                            (6.8,.75,-v,x,'bore')]:
            for f in np.arange(12)*2*pi/12:
                add(ax*x+R*v,n+mu*(et*cos(f)+e*sin(f)),g)
    A=np.array(cols).T;group=np.array(group);c=np.ones(len(cols))
    bx=box(m);tor,k,_=drive(mu)
    rows=[];failed=0
    for f in bx[:2]:
        for sign in product([-1,1],repeat=5):
            ext=np.r_[-f,np.array(bx[2:])*sign]
            rhs=-ext.copy();rhs[3:]-=np.cross([-3.4,0,0],ext[:3])
            side=np.array(points)[:,1:]@ext[1:3]; keep=(group!='bore') | (side >= 6.8*np.linalg.norm(ext[1:3])*cos(radians(15))); sol=linprog(c,A_eq=A,b_eq=rhs,bounds=[(0,None) if z else (0,0) for z in keep],method='highs')
            if not sol.success:
                assert sol.status==2;failed+=1;continue
            A3=sol.x[:3];ratio=(7.30-6.15)/(9.50-7.30)
            radial=mu*A3*(2+2*ratio)/(1-mu*k)
            rows.append(dict(wrench=ext.tolist(),dog_normals_N=A3.tolist(),bore_sum_N=sum(sol.x[group=='bore']),
                seat_sum_N=sum(sol.x[group=='seat']),drive_Nmm=k*11.25*sum(radial),
                residual=float(max(abs(A@sol.x-rhs)))))
    return dict(mass_g=m,mu=mu,feasible=len(rows),infeasible=failed,worst_torque=max(rows,key=lambda q:q['drive_Nmm']) if rows else None,
                worst_dog=max(rows,key=lambda q:max(q['dog_normals_N'])) if rows else None,available_Nmm=tor)
if __name__=='__main__':
    emit('unlock101',cases=[model(m,mu) for m in MASSES for mu in [0.,.12,.23]],installed=False)
