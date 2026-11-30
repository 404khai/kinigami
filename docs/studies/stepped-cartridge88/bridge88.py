"""Finite translation and complete motion enclosures on the selector transmission."""
from servicepath88 import sweep
from survey88 import *
def main():
 b=book();n='stop return fork';s=sweep(b[n][0],[2.62,0,0]);rows=[]
 for k,(q,g,mt,kind) in b.items():
  if g=='guest' or k==n:continue
  if g=='cam':
   a=CAMANG-43.;C=np.array([-12.55,14.12,0.]);v=mesh(loc(q,-a).translate(-C));r=max(np.linalg.norm(v[:,:2],axis=1))/cos(pi/N)
   # Filled cylinder conservative; air holes removed, never mistaken for material.
   q=loc(zpin(0,0,(min(v[:,2]),max(v[:,2])),r).translate(C),a)
  elif g=='nut':
   v=mesh(q);r=np.linalg.norm(v[:,1:],axis=1);q=ring((min(v[:,0]),max(v[:,0])),max(.001,min(r)*cos(pi/N)),max(r)/cos(pi/N))
  elif g not in ['fixed','stop']:continue
  mo=b[n][0] if g=='stop' else s
  z=mo.min_gap(q,.45);over=max(0.,(mo^q).volume()) if z==0 else 0.
  rows.append(dict(other=k,gap_lower_or_capped_mm=z,envelope_common_mm3=over,kind='co-moving' if g=='stop' else 'whole rotation superset' if g in ['cam','nut'] else 'fixed stock'))
 # For every zero-gap rotating superset or yaw candidate use actual poses:
 # a positive common material ball proves physical stock interference, not contact with a reserve.
 bad=[]
 for yaw in [-15.,0.,15.]:
  for th in [0.,16.,59.,89.,117.,146.,176.]:
   q=pose(b,'LOCK',0,yaw,selector=th)
   for nn in ['stop return fork','stop closed cam','stop slider shoe','draw rear tension stem']:
    kk=[k for k in q if k.startswith(('yaw 114T sector','yaw main steel knuckle'))]
    for vv,_,k in contacts({nn:q[nn]},{k:q[k] for k in kk}):
     bad.append([vv,nn,k,yaw,th])
 bad.sort(reverse=True)
 # Limit intersection to the inboard radial web, not nominal tooth tips.
 from scipy.optimize import linprog
 n='stop closed cam';k='yaw 114T sector 1';y=-15.;t=0.;q=pose(b,'LOCK',0,y,selector=t)
 z=q[n]^q[k];vv=z.volume();zz=z^zpin(PIV[0],PIV[1],(15.5,18),15.7)
 # Pick candidate centers from connected components, then independently
 # measure each center's distance to every triangle on the two boundaries.
 # Certify membership by CSG; triangle distance is for a true sphere.
 def surface_dist(f,p):
  mm=f.to_mesh64();tri=mm.vert_properties[mm.tri_verts,:3]
  a,bb,c=tri.transpose(1,0,2);u,v=bb-a,c-a
  N=np.cross(u,v);den=np.einsum('ij,ij->i',N,N)
  mask=den>1e-24;N=N[mask];a=a[mask];bb=bb[mask];c=c[mask];den=den[mask]
  signed=np.einsum('ij,ij->i',p-a,N);proj=p-N*(signed/den)[:,None]
  ins=np.ones(len(N),bool);ds=[]
  for i,j in [(a,bb),(bb,c),(c,a)]:
   e=j-i;ins&=np.einsum('ij,ij->i',np.cross(e,proj-i),N)>=0.
   t=np.clip(np.einsum('ij,ij->i',p-i,e)/np.einsum('ij,ij->i',e,e),0.,1.)
   ds.append(np.min(np.linalg.norm(i+t[:,None]*e-p,axis=1)))
  if any(ins):ds.append(min(abs(signed[ins])/np.sqrt(den[ins])))
  return min(ds)
 sols=[]
 for comp in zz.decompose():
  verts=mesh(comp)
  if len(verts)<4:continue
  eq=ConvexHull(verts).equations
  lp=linprog([0.,0.,0.,-1.],A_ub=np.c_[eq[:,:3],np.linalg.norm(eq[:,:3],axis=1)],b_ub=-eq[:,3],bounds=[(None,None)]*3+[(0,None)])
  for pt in (lp.x[:3],verts.mean(axis=0)):
   gap=[];inside=True
   for f in [q[n],q[k]]:
    gap.append(surface_dist(f,pt))
    dot=M.sphere(.0001,12).translate(pt)
    if (dot-f).volume()>1.e-15:inside=False
   if inside:sols.append((min(gap),pt,gap))
 r,pt,ds=max(sols,key=lambda v:v[0]);R=floor((r-1e-7)*1000)/1000
 ball=M.sphere(R,64).translate(pt);diff=[max(0.,(ball-q[j]).volume()) for j in [n,k]]
 dump('bridge88.json',dict(label='exploratory',bridge_rows=rows,nonworking_check_note='Full stop stroke is an exact polyhedral translation; independent angular envelope rows may be conservative. Tooth envelopes are not involutes. A separated case says nothing about all other stock.',sample_yaw_collisions=bad,internal_witness=dict(parts=[n,k],selector_angle=t,yaw=y,volume_mm3=vv,center=pt.tolist(),radius_mm=R,center_to_mesh_triangles_mm=ds,polyhedron_ball_minus_part_mm3=diff)))
if __name__=='__main__':main()
