"""Exact static force transfer at three cage guide lands; dry dependent load enclosure."""
from math import *
from itertools import product
import json,numpy as np
def yz(a,r):
 a=radians(a);return r*np.array([cos(a),sin(a)])
def wrench(p,v):return np.r_[v,np.cross(p,v)]
def table():
 W=np.zeros(6)
 for d in json.load(open('wrench91.json'))['patches']:
  a=radians(d['j']*120)
  B=np.array([[1,0,0],[0,cos(a),-sin(a)],[0,sin(a),cos(a)]])
  W+=wrench(B@d['p'],B@d['F'])
 return W
def solve(W,xx,bshift,mu,spring_cop=(0,0)):
 pos=[np.r_[x,yz(0 if i<2 else 120,3.64+(bshift if i==2 else 0))] for i,x in enumerate(xx)]
 dirs=[np.eye(3)[1:],np.eye(3)[1:],[np.r_[0.,yz(210,1)]]]
 cols=[wrench(np.r_[-16.16,spring_cop],[1,0,0])]+[wrench(p,v) for p,vs in zip(pos,dirs) for v in vs]
 H=np.linalg.inv(np.array(cols).T);y=-H@W
 groups=[[1,2],[3,4],[5]]
 def norm(v):return np.array([np.linalg.norm(v[k]) for k in groups])
 # Unit axial friction acting at each pressure centroid, with up to .782
 # eccentricity from the normal centerline. The two transverse moments
 # are coupled by a disk; bound with its spectral norm (not two full radii).
 C=np.zeros((6,3));G=np.zeros((3,3))
 for j,p in enumerate(pos):
  r=H@wrench(p,[1,0,0]);C[:,j]=mu*(abs(r)+.782*np.linalg.norm(H[:,4:],axis=1))
  for i,k in enumerate(groups):G[i,j]=mu*(np.linalg.norm(r[k])+.782*np.linalg.norm(H[k,4:],ord=2))
 rho=max(abs(np.linalg.eigvals(G)));assert rho<1
 N=np.linalg.solve(np.eye(3)-G,norm(y));Y=abs(y)+C@N
 return y,Y,N,float(rho)
def audit(mu,box,half=.60):
 W=table();p=yz(0,0);C=np.zeros(6);N=np.zeros(3);rho=0.
 for ca,cb,cc,slot in product(*([[-1,1]]*4)):
  for dz in box:
   y,yy,n,r=solve(W,[-14.75+half*ca,-10.21+half*cb,-10.21+.18*cc],.28*slot,mu,dz)
   C=np.maximum(C,yy);N=np.maximum(N,n);rho=max(rho,r)
 return dict(component_abs=C.tolist(),normal=N.tolist(),feedback_rho=rho,mu=mu)
def ribs(row,xb,w0,w1,r0=4.20,r1=9.96,half=.60):
 F=row['component_abs'];N=row['normal'];mu=row['mu'];out=[]
 for j,(fy,fz) in enumerate([(F[1],F[2]),(F[3],F[4]),(0,F[5])]):
  fr=mu*N[j];rr=np.linspace(r0,r1,5001);w=w0+(w1-w0)*(rr-r0)/(r1-r0)
  # Section from boss tangent outward; lever to rod axis, axial drag can
  # lie .782 farther inward. End-band transverse pressure lever x +/- .18.
  L=rr-3.64+(.28 if j==2 else 0);edge=half if j<2 else .18;My=(L+.782)*fr+edge*fy;Mx=L*fz
  s=fy/(w*xb)+6*Mx/(xb*w*w)+6*My/(w*xb*xb)
  # Rectangular-section shear screen; include x offset of tangential load
  # and +/- .782 tangential offset of X drag in Saint-Venant torsion.
  shear=1.5*np.sqrt(fz*fz+fr*fr)/(xb*w)+(fr*.782+edge*fz)/(.208*np.maximum(w,xb)*np.minimum(w,xb)**2)
  vm=np.sqrt(s*s+3*shear**2);k=np.argmax(vm)
  out.append(dict(sigma_max=float(s.max()),nominal_vm_sampled=float(vm[k]),r=float(rr[k])))
 return out
def main():
 W=table();S=np.array([yz(a,2.27) for a in [60,180,300]])
 M=W[3:]-np.cross([-16.16,0,0],W[:3]);sp=np.linalg.solve(np.vstack([np.ones(3),S[:,1],-S[:,0]]),[W[0],*M[1:]])
 nom=solve(W,[-14.75,-10.21,-10.21],0.,0.)[0];rows={}
 for k,mu in [('free',0.),('dry',.23)]:
  rr=audit(mu,[(0.,0.)]);rows[k]=dict(bound=rr,original_rib_upper=ribs(rr,.36,.94,.94),flare_078_upper=ribs(rr,.78,1.60,3.40),flare_120_upper=ribs(rr,1.2,1.60,3.40))
 # Bound stress required at original root without linear-section assumption
 # M=int(t*sigma_r)dA, so max |sigma_r| >= M/(b*w^2/4).
 return dict(label='exploratory',W=W.tolist(),bell_force_moment=[*W[:3],*M],unguided_required_axial_spring_forces=sp.tolist(),nominal_guided=nom.tolist(),original_rib_necessary_MPa=[4*abs(f)*(9.6-3.64)/(.36*.94**2) for f in nom[[2,4,5]]],original_linear_MPa=[6*abs(f)*(9.6-3.64)/(.36*.94**2) for f in nom[[2,4,5]]],rows=rows,scope='Nominal guide normals through master axes, slave tangential ±.28 setting; endpoints enclose rational translations/lever changes with one variable fixed at a time. Spring reactions equal, no initial squeeze. Free = no axial guide traction, dry = independently reversible Coulomb <=.23 times resultant at sole contacts; not arbitrary preloaded ground. Holder strength excludes contact concentrations, fit, local fillets and shell fasteners; no measured load.')
if __name__=='__main__':print(json.dumps(main(),indent=2))
