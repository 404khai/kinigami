"""Four external meshes, one signed transverse reaction vector per mesh, N and mm."""
from itertools import product
from math import *
import json
import numpy as np
from scipy.optimize import brentq
MU=.23; ETA=.84; PA=radians(20)
def vec(a):return np.array([cos(radians(a)),sin(radians(a))])
screw=np.array([-4.95,2.23]);relay=screw+8.64*vec(143)
C=np.array([relay+8.28*vec(90),[-14.823500,12.915769],relay,[-10.479660,3.842595],screw])
rd=np.array([16,18,16,16])*.12;rg=np.array([18,34,16,32])*.12
G=[(-35.68,-34.58)]*2+[(-32.80,-31.35)]*2
B=[[(-38.61,-37.41),(-37.16,-35.96)],None,[(-34.41,-33.21),(-30.69,-29.49)],None,
   [(-36.95,-36.69),(-27.56,-26.33)]]
names=['motor tube','idler18','relay','idler16','screw']
def layout(new):
 if not new:return C,rd,rg
 d=np.array([18,27,18,24])*.08;g=np.array([27,51,24,48])*.08
 axes=C.copy()
 for j in (0,2):
  v=axes[j]-axes[j+2];L=np.linalg.norm(v);v/=L
  A=d[j+1]+g[j+1];B=d[j]+g[j];xx=(A*A-B*B+L*L)/(2*L)
  axes[j+1]=axes[j+2]+xx*v+sqrt(A*A-xx*xx)*v[::-1]*[-1,1]
 return axes,d,g
def coeffs(i,edges,aftdelta):
 # Opposed equivalent idler bush contact bands at each end of >=80% face width,
 # distinct from the two fixed support lugs (no friction between pin and lug).
 geo=B[i]
 if i==0:geo=[tuple(x+aftdelta for x in geo[0]),geo[1]]
 if geo is None:
  l,r=G[i];w=r-l
  geo=[(l,l+.10*w),(r-.10*w,r)]
 bands=geo if edges else [[sum(x)/2] for x in geo]
 meshes=list(range(max(0,i-1),min(4,i+1)))
 X=[G[m] if edges else [sum(G[m])/2] for m in meshes]
 return [(np.array([(b-x)/(b-a) for x in xs]),np.array([(x-a)/(b-a) for x in xs]),[a,b,*xs])
         for a,b,*xs in product(*bands,*X)]
def run(R=2.,F=35.,sg=1,edges=True,eta=.84,muroll=.023,new=False,aftdelta=0.):
 C,rd,rg=layout(new)
 d=3-.6495190528*.35;thr=F*d/2*tan(atan(.35/(pi*d))+atan(MU/cos(pi/6)))
 col=F*MU*R
 u=np.diff(C,axis=0);dist=np.linalg.norm(u,axis=1);u/=dist[:,None]
 dirs=u*tan(PA)+sg*np.array([1,-1,1,-1])[:,None]*u[:,::-1]*[-1,1]
 ft=np.zeros(4);out={}
 for i in reversed(range(5)):
  co=coeffs(i,edges,aftdelta)
  # Reaction sum separately convex in each load station and in either inverse
  # support separation with opposite support fixed: endpoints suffice.
  vecs=np.array(([dirs[i-1]] if i else [])+([-dirs[i]] if i<4 else []))
  mu=[muroll,MU,muroll,MU,MU][i];r=[.750,.375,globals().get("RELAY_R",.749),.375,1.50][i]
  def loss(f):
   forces=vecs*np.array(([f] if i else [])+([ft[i]] if i<4 else []))[:,None]
   return max(((np.linalg.norm(a@forces)+np.linalg.norm(b@forces),np.linalg.norm(a@forces),np.linalg.norm(b@forces),x)
              for a,b,x in co),key=lambda z:z[0])
  need=(thr+col) if i==4 else ft[i]*rd[i]
  slope=max((abs(a[0])+abs(b[0])) for a,b,x in co)*mu*r/cos(PA) if i else 0
  if i<4:
   q=max((abs(a[-1])+abs(b[-1])) for a,b,x in co)*mu*r/cos(PA)
   # Upstream requirement is monotone in the downstream upper demand even
   # if that mesh force partially cancels another vector on the same shaft.
   assert rd[i]>q
  if i:
   assert slope<eta*rg[i-1]
   f=brentq(lambda f:f*eta*rg[i-1]-mu*r*loss(f)[0]-need,0,1000)
   ft[i-1]=f
  else:f=0
  n,a,b,x=loss(f);drag=mu*r*n
  out[names[i]]=dict(reaction_sum_N=n,support_N=[a,b],support_and_force_x=x,loss_Nmm=drag,
   incoming_balance_Nmm=need+drag,model_mu=mu,journal_r_mm=r)
 return dict(screw_thrust_N=F,collar_effective_r=R,thread_Nmm=thr,collar_Nmm=col,
  common_mesh_tangentials_N=ft.tolist(),normal_N=(ft/cos(PA)).tolist(),shaft=out,
  gearhead_Nmm=out['motor tube']['incoming_balance_Nmm']+.30,independent_input_drag=.30,
  # All coefficients refer to the tightening direction of the particular thread;
  # both mirror force directions checked, not an assertion they both raise one RH screw.
  axes_YZ=C.tolist(),new_train=new,aftdelta=aftdelta,sign=sg,extreme_stations=edges,mesh_efficiency=eta,mesh_center_errors_mm=(dist-rd-rg).tolist())
def both(**kwargs):return max((run(sg=s,**kwargs) for s in [-1,1]),key=lambda z:z['gearhead_Nmm'])
def main():
 worst=lambda r:both(R=r)['gearhead_Nmm']
 return dict(label='exploratory',axes_YZ=C.tolist(),teeth=[[16,18,34],[16,16,32]],module=.24,ratio=4.25,
    upgraded_ratio=(51/18)*(48/18),
    final_if_aft_moved=dict(max_screw_thrust_at_20=35*(20-.3)/(both(new=True,aftdelta=-.78,R=3.125)['gearhead_Nmm']-.3),
      min_eta_mesh_at_20=brentq(lambda e:both(new=True,aftdelta=-.78,R=3.125,eta=e)['gearhead_Nmm']-20,.70,1),
      max_effective_rolling_mu_at_20=brentq(lambda m:both(new=True,aftdelta=-.78,R=3.125,muroll=m)['gearhead_Nmm']-20,.023,.2)),
    upgraded_teeth=[[18,27,51],[18,24,48]],upgraded_module=.16,
    upgraded_rows=[run(R=r,sg=s,edges=e,new=True,aftdelta=z) for r,s,e,z in product([2.,3.125],[-1,1],[False,True],[0.,-.78])],
    base_ratio_86=(34/35)*(32/40),base_gearhead_86=json.load(open('base/drives86.json'))['eject_35N']['gearhead_Nmm'],
    pitch=.35,basic_pitch_diameter=3-.6495190528*.35,rows=[run(R=r,edges=e,sg=s) for r,e,s in product([2.,3.125],[False,True],[-1,1])],
    max_effective_collar_r_at_20_Nmm=brentq(lambda r:worst(r)-20,0,5),
    motor_output_Nmm=23.9616, min_eta_mesh_at_r2=brentq(lambda v:both(R=2.,eta=v)['gearhead_Nmm']-20,.65,1),
    max_thrust_N_at_20_for_r2=35*(20-.3)/(worst(2)-.3),
    max_thrust_N_at_20_for_r3p125=35*(20-.3)/(worst(3.125)-.3))
if __name__=='__main__':print(json.dumps(main(),indent=2,allow_nan=False))
