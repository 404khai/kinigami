"""Unilateral admissible surface tractions; lower/feasible pressure, not VM."""
from survey94 import *
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
F=np.array([0.,-32.53086866545892,14.810106739564297])
origin=np.array([-10.21,3.64,0.])
def triangles(q):
 m=q.to_mesh64();p=np.array(m.vert_properties)[:,:3];t=p[m.tri_verts];A=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);keep=np.linalg.norm(A,axis=1)>1e-10;return t[keep]
def wren(p,n):return np.concatenate([n,np.cross(p-origin,n)],axis=-1)
def pressure(t,div,constant):
 for _ in range(div):
  A,B,C=t.transpose(1,0,2);ab=(A+B)/2;bc=(B+C)/2;ca=(C+A)/2
  t=np.concatenate([np.stack(v,axis=1) for v in [(A,ab,ca),(ab,B,bc),(ca,bc,C),(ab,bc,ca)]])
 A=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);a=np.linalg.norm(A,axis=1)/2
 n=-A/(2*a[:,None]);p=t.mean(axis=1)[:,None,:] if constant else t
 k=p.shape[1];u=np.repeat(n[:,None,:],k,axis=1)
 E=wren(p,u).reshape(-1,6).T;E=np.column_stack([E,np.zeros(6)])
 count=len(a);N=k*count
 U=coo_matrix((np.r_[np.ones(N),-a],(np.r_[np.repeat(np.arange(count),k),np.arange(count)],np.r_[np.arange(N),np.full(count,N)])),shape=(count,N+1))
 rhs=np.r_[-F,[0.,0.,0.]];r=linprog(np.r_[np.zeros(N),1.],A_eq=E,b_eq=rhs,A_ub=U,b_ub=np.zeros(count),bounds=(0,None),method='highs');assert r.success
 f=(r.x[:-1].reshape(count,k).sum(axis=1))[:,None]*n
 return dict(div=div,cells=count,MPa=r.fun,max_residual=float(max(abs(E@r.x-rhs)))),(p.mean(axis=1),f)
def inner(b):
 seat=b['cage ground station 1'][0]^ring((-11.4,-9.0),9.70,10.90);t=triangles(seat)
 nr=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);nr/=np.linalg.norm(nr,axis=1)[:,None];R=t.mean(axis=1)
 return t[~((np.sum(nr[:,1:]*R[:,1:],axis=1)<-9.5)&(np.linalg.norm(t[:,:,1:],axis=2).max(axis=1)<9.701))]
def outer():
 # Actual internal flats of four tenons. Choose rectangles away from the
 # central axial drill; all corners have backing. No fictitious OD pressure.
 p=[];n=[];a=[];cl=[]
 for clock in (45,135,225,315):
  R=np.r_[0,at(1,clock)];T=np.r_[0,at(1,clock+90)]
  for face in ('floor','roof','left','right'):
   for x in [-8.05,-7.35,-6.65,-5.95]:
    for off in [-.99,.99] if face in ('floor','roof') else [-.12,.12]:
     rad,z,norm,width={'floor':(9.89,off,R,1.50),'roof':(10.47,off,-R,1.50),'left':(10.18+off,-1.92,T,.20),'right':(10.18+off,1.92,-T,.20)}[face]
     p.append([x,*(rad*R+z*T)[1:]]);n.append(norm);a.append(.70*width);cl.append(clock)
 p=np.array(p);n=np.array(n);a=np.array(a);E=wren(p,n).T;rhs=np.r_[-F,[0,0,0]]
 u=linprog(np.r_[np.zeros(len(a)),1.],A_eq=np.c_[E,np.zeros(6)],b_eq=rhs,A_ub=np.c_[np.eye(len(a)),-a],b_ub=np.zeros(len(a)),bounds=(0,None),method='highs');assert u.success
 f=n*u.x[:-1,None];return dict(peak_uniform_patch_MPa=u.fun,max_equilibrium_residual=float(max(abs(E@u.x[:-1]-rhs))),nonzero_patches=int(np.sum(u.x[:-1]>1e-6)),total_patches=len(p)),(p,f)
def main():
 b=book();t=inner(b);L=[];U=[]
 for d in range(4):
  l,_=pressure(t,d,False);u,_=pressure(t,d,True);L.append(l);U.append(u)
 out,_=outer()
 V=mesh(b['cage ground station 1'][0]);m=np.linalg.norm(V[:,1:],axis=1).max()
 dump('joint94.json',dict(label='exploratory',radial_tangential_load_N=F.tolist(),reference_xyz_mm=origin.tolist(),joint='Station 1: B width only near barrel OD, curved top; four axially inserted tenons and screw envelopes. Original 93 flat-top numeric ratios do not apply.',max_radius_mm=m,minimum_wall_normal_lower_mm=(10.90-10.55)*cos(pi/N),steel_bronze_relaxed_lower_MPa=L,steel_bronze_feasible_uniform_pressure_MPa=U,aluminum_tenon_feasible_uniform_pressure=out,limit='An equilibrated pressure distribution is possible; equal geometry does not ensure it develops. Yield/contact peak, imposed fit, assembly, six-axis loading, fatigue and installed 2x margin are not proved.'))
if __name__=='__main__':main()
