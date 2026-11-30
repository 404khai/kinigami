from audit import *
from scipy.spatial import ConvexHull
from scipy.optimize import minimize,linprog
from math import degrees,atan2
def verts(q):
    a=np.array(q.to_mesh64().vert_properties[:,:3]);return a[ConvexHull(a).vertices]
h={n:verts(q) for n,(q,_,_) in v.items()}
def hull(a):return a[ConvexHull(a).vertices]
by={k:hull(np.concatenate([h[n] for n in names if v[n][2]==k])) for k in set(grp)}
axes={'cam':(0,[0,0,0],0,90),'worm':(1,[-6.41,0,WZ],0,360),'coupler':(0,[0,10.1,WZ],0,360),'yawMotor':(2,[*YM,0],-180,180),'idler':(2,[*ID,0],-60,60),'yaw':(2,[AX,0,0],-15,15)}
def extreme(c):
    # closed-form maximum squared distance on the full allowed circular arc
    far=[];tags=[]
    for k in sorted(by):
        a=by[k]
        if k not in axes:
            p=poses(90,0)[k][:3,3]
            candidates=[a,a+p]
        else:
            i,o,lo,hi=axes[k];o=np.array(o);j=(i+1)%3;l=(i+2)%3
            t=a-o; u=c-o
            A=t[:,j]*u[j]+t[:,l]*u[l];B=t[:,j]*u[l]-t[:,l]*u[j]
            opt=(np.degrees(np.arctan2(B,A))+180-lo)%360+lo
            candidates=[]
            for b in [lo,hi,np.minimum(hi,opt)]:
                cc=np.cos(np.radians(b));ss=np.sin(np.radians(b));w=t.copy()
                w[:,j]=t[:,j]*cc-t[:,l]*ss;w[:,l]=t[:,j]*ss+t[:,l]*cc
                candidates.append(w+o)
        w=np.vstack(candidates);far.append(w[np.linalg.norm(w-c,axis=1).argmax()]);tags.append(k)
    return np.array(far),tags
def ball(fn):
    c=np.zeros(3);s=fn(c)[0];r=35
    for _ in range(100):
        def con(x):return x[3]-np.einsum('ij,ij->i',s-x[:3],s-x[:3])
        def jac(x):return np.c_[2*(s-x[:3]),np.ones(len(s))]
        res=minimize(lambda x:x[3],np.r_[c,r*r],jac=lambda x:np.array([0,0,0,1.]),constraints=[dict(type='ineq',fun=con,jac=jac)],method='SLSQP',options={'ftol':1e-10,'maxiter':120})
        c=res.x[:3];r=np.sqrt(max(np.linalg.norm(s-c,axis=1)**2))
        w,tags=fn(c);rr=np.linalg.norm(w-c,axis=1).max()
        if rr-r<5e-10:break
        s=np.vstack([s,w[np.linalg.norm(w-c,axis=1)>r+2e-10]])
    # Feasible dual: barycentric weights near tight support; weighted variance gives LB even with rounded center.
    d=np.linalg.norm(s-c,axis=1);active=s[d>d.max()-1.e-5]
    z=linprog(np.zeros(len(active)),A_eq=np.vstack([active.T,np.ones(len(active))]),b_eq=np.r_[c,1.],bounds=(0,None),method='highs')
    if z.success:w=np.maximum(z.x,0);w/=w.sum()
    else:
        from scipy.optimize import nnls
        w=nnls(np.vstack([(active-c).T,np.ones(len(active))]),[0,0,0,1])[0];w/=w.sum()
    lb=sqrt(np.sum(w*np.linalg.norm(active-w@active,axis=1)**2))
    return dict(center=c.tolist(),upper_diameter=2*rr,lower_diameter=2*lb,support=[[float(b),p.tolist()] for b,p in zip(w,active) if b>0])
def measure():
    rho=dict(steel=.00780,bronze=.00745,al=.00281,fr4=.00185,pa=.00115,ic=.00230,wire=.00320)
    mass={n:dict(material=m,volume=q.volume(),components=len([z for z in q.decompose() if z.volume()>1e-8]),grams=(2.5 if m=='motor' else 6.5 if m=='cell' else q.volume()*rho[m])) for n,(q,m,_) in v.items()}
    allball=ball(extreme);by_pose=[]
    for t,y in product((0,15,30,45,67.5,90),(-15,-7.5,0,7.5,15)):
        pp=poses(t,y)
        a=hull(np.concatenate([vs@pp[k][:3,:3].T+pp[k][:3,3] for k,vs in by.items()]))
        def far(c):
            scores=np.linalg.norm(a-c,axis=1);return a[np.argsort(-scores)[:12]],[]
        by_pose.append([t,y,ball(far)])
    save('package',mass=mass,mass_g=sum(e['grams'] for e in mass.values()),rho_g_mm3=rho,continuous_single_sphere=allball,posed_spheres=by_pose,method='All hull vertices; circular arc endpoints or stationary farthest point, linear endpoints. Lower bound via feasible weighted variance; upper radius directly covers all allowed independent motion.')
if __name__=='__main__':measure()
