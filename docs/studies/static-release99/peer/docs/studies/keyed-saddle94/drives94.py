"""Audit staggered four-mesh alternative using the original signed reaction model."""
from survey94 import *
import eject87 as audit
def main():
 audit.RELAY_R=.999; b=book()
 original_layout=audit.layout
 def layout(new):
  axes,d,g=original_layout(new)
  if not new:return axes,d,g
  g[3]=SCREW_TEETH*.08;v=axes[2]-axes[4];L=np.linalg.norm(v);v/=L
  A=d[3]+g[3];B=d[2]+g[2];xx=(A*A-B*B+L*L)/(2*L)
  axes[3]=axes[4]+xx*v+sqrt(A*A-xx*xx)*v[::-1]*[-1,1]
  return axes,d,g
 audit.layout=layout
 axes=audit.layout(True)[0];parts=['eject train root 1','eject train root 2','eject train root 0','eject thrust mesh root 2','eject thrust mesh root 0']
 def bands(n):return bb(b[n][0])[[0,3]].tolist()
 for n,c in zip(parts,axes):assert np.linalg.norm(bb(b[n][0])[[1,2]]+bb(b[n][0])[[4,5]]-2*c)<1e-7
 audit.G[:2]=[bands(parts[0]),bands('eject train teeth 0')];audit.B[0]=[bands('eject pinion L415 '+str(i)) for i in range(2)]
 a,z=bands('eject train idler bush');audit.B[1]=[(a,a+.06),(z-.06,z)]
 audit.B[2]=[bands('eject relay NSK692 '+s) for s in ['aft','front']];B=audit.B;G=audit.G
 assert np.allclose(G,[[-37.42,-36.82],[-35.18,-34.58],[-32.8,-31.35],[-32.8,-31.35]])
 assert np.allclose(B[0],[[-38.81,-37.61],[-36.66,-35.46]])
 cases=[]
 for F,R,s in product([35.,39.1661,39.523,41.692,41.746,42.6824,42.692,53.482],[2.,3.125],[-1,1]):
  row=audit.run(F=F,R=R,sg=s,new=True,edges=True);N=row['common_mesh_tangentials_N']
  c,*_=audit.layout(True);u=np.diff(c,axis=0);u/=np.linalg.norm(u,axis=1)[:,None];vec=u*tan(audit.PA)+s*np.array([1,-1,1,-1])[:,None]*u[:,::-1]*[-1,1]
  for i in [0,2]:
   fs=np.array(([N[i-1]*vec[i-1]] if i else [])+[-N[i]*vec[i]])
   row['shaft'][audit.names[i]]['independent_max_each_N']=[max(np.linalg.norm(r[j]@fs) for r in audit.coeffs(i,True,0)) for j in range(2)]
  cases.append(row)
 j=json.load(open('selector87.json'))
 dump('drives94.json',dict(label='exploratory',eject_axes_YZ=axes.tolist(),mesh_faces=G,bearing_station_intervals=B,rows=cases,ratio=(51/18)*(SCREW_TEETH/18),selector_sun_ratio=j['ideal_ratio'],old_87_selector_reference_not_installed={p:v['pessimistic_all_power_two_mesh_Nmm'] for p,v in j['frozen_adverse'].items()},catalog_static_radial_L415_N=38.,note='Narrow (.60 mm) twin rims on a single extended idler. Full independent tooth and bearing station bounds at both senses; first-idler end bands .06 wide. 35N comparison only. 42.6824/42.692 bracket old-lands best allocation, NOT worst loaded separation. 53.482 N is a loose upper of the Take 89 level single-ring/single-pilot table family under ideal side isolation, not a witnessed stall or universal maximum. No guarantee of side isolation or a capacity rating.'))
if __name__=='__main__':main()
