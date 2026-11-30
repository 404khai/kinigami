"""Nominal own tail/drive clearance using rigid yaw cell enclosures; no neutral-only proxy."""
from survey90 import *
def main():
 b=book();ys=[n for n in b if b[n][1]=='yaw' and n.startswith(('own ','turn fork','tail fair'))];es=[n for n in b if n.startswith(('eject ','pushrod ','annular ejector'))];out=[]
 for n in ys:
  q=b[n][0];rho=max(np.linalg.norm((mesh(q)-PIV)[:,:2],axis=1))
  for k in es:
   z=b[k][0];stroke=8.10 if b[k][1]=='eject' else 0.;lo=1e9;cells=0;bad=[]
   def audit(a,h,l,r,dep=0):
    nonlocal lo,cells
    if bad:return
    mid=(a+h)/2;t=(l+r)/2;m=q.translate(-PIV).rotate([0,0,mid]).translate(PIV);f=z.translate([t,0,0]);ma=bb(m);za=bb(f);yb=2*rho*sin(radians((h-a)/4));tb=(r-l)/2;d=yb+tb+1e-9
    sep=np.linalg.norm(np.maximum(0,np.maximum(ma[:3]-za[3:],za[:3]-ma[3:])))
    if sep<=d+.025:sep=m.min_gap(f,d+.35)
    if sep>d+(.26801 if n=="own flange" and k=="eject M3 screw" else .02) or (dep>=16 and sep>d):lo=min(lo,float(sep-d));cells+=1;return
    vv=max(0.,(m^f).volume()) if cand(ma,za) else 0.
    if vv>1e-9 or dep>=18:bad.append([mid,t,vv,sep,d]);return
    if yb>=tb:audit(a,mid,l,r,dep+1);audit(mid,h,l,r,dep+1)
    else:audit(a,h,l,t,dep+1);audit(a,h,t,r,dep+1)
   audit(-15.,15.,0.,stroke);out.append(dict(tail=n,drive=k,certified_cells=cells,lower_gap_mm=lo if not bad else None,unresolved=bad))
 dump('yaw90.json',dict(label='exploratory',rows=out,own_flange_screw_at_plus15_mm=b['own flange'][0].translate(-PIV).rotate([0,0,15]).translate(PIV).min_gap(b['eject M3 screw'][0],10.),method='AABB or 3D mesh distance at cell midpoint less maximum yaw chord displacement and half translation range. Pose independent of sleeve, draw and selector; eject translation conservatively independent of yaw. All lengths nominal, finite polyhedra, no tolerances.'))
if __name__=='__main__':main()
