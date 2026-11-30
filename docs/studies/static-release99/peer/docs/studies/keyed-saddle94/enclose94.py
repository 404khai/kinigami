"""Independent continuous translation bounds for high-priority and service pairs."""
from survey94 import *
def slide(q,k,dr,cap=.50,depth=14):
 d=np.asarray(dr);lo=cap;nc=0;bad=[];B=bb(k);A=bb(q)
 def cell(l,h,dep):
  nonlocal lo,nc
  if bad:return
  m=(l+h)/2;v=d*m;de=np.linalg.norm(d)*(h-l)/2+1e-10
  ab=np.linalg.norm(np.maximum(0,np.maximum(A[:3]+v-B[3:],B[:3]-A[3:]-v)))
  z=q.translate(v)
  gap=ab if ab>de+cap else z.min_gap(k,de+cap)
  if gap>de+1e-8 and (gap-de>cap-.000001 or dep>=7):
   lo=min(lo,gap-de);nc+=1;return
  if dep>=depth:
   if gap>de+1e-8:lo=min(lo,gap-de);nc+=1
   else:bad.append([m,gap,de,(z^k).volume()])
   return
  cell(l,m,dep+1);cell(m,h,dep+1)
 cell(0.,1.,0);return dict(lower_mm=lo if not bad else None,first_unclosed=bad,closed_cells=nc)
def main():
 b=book();j=json.load(open('bridge94.json'));rows=[]
 for r in j['cam_sectors']:
  n,k=r['stock'],r['sector'];f,g,*_=b[n]
  if g not in ('dpin','spin','stop'):continue
  v=mesh(f);v=v[ConvexHull(v).vertices];cv=hull(np.vstack([v,v+[2.62,0,0]]));q=b[k][0];R=max(np.linalg.norm((mesh(q)-PIV)[:,:2],axis=1));low=4.;count=0;bad=[]
  def cell(l,u,t,z,dep=0):
   nonlocal low,count
   if bad:return
   m=(l+u)/2;a=(t+z)/2;w=q.translate(-PIV).rotate([0,0,m]).translate(PIV);dy=2*R*sin(radians((u-l)/4))+1e-9
   gap=cv.min_gap(w,dy+.50)
   if gap>dy+.150001:low=min(low,gap-dy);count+=1;return
   dd=(z-t)/2;D=dy+dd;fg=f.translate([a,0,0]);gap=fg.min_gap(w,D+.50)
   if gap>D+.150001 or dep>=20 and gap>D:low=min(low,gap-D);count+=1;return
   if dep>=20:bad.append([l,u,t,z,gap,D,(w^fg).volume()]);return
   if dy>=dd:cell(l,m,t,z,dep+1);cell(m,u,t,z,dep+1)
   else:cell(l,u,t,a,dep+1);cell(l,u,a,z,dep+1)
  cell(-15.,15.,0.,2.62);rows.append(dict(stock=n,sector=k,lower_mm=low if not bad else None,first_unclosed=bad,cells=count))
 pairs=[('stop return fork','selector ring case',2.62),('stop return fork','selector 0615/06-1',2.62),('dpin return fork','clamshell 1',2.62)]+[('draw wrap yoke',k,1.29) for k in ['clamshell 0','clamshell 1','cell cassette']]
 s=[{'parts':[n,k],**slide(b[n][0],b[k][0],[d,0,0])} for n,k,d in pairs]
 dump('enclose94.json',dict(label='exploratory',linear=s,linear_pair_yaw=rows,note='Independent positive spacing via convex endpoint hull or midpoint finite solids minus joint-displacement bounds. Prior face-prism Boolean sweeps can contain numerical slivers and should not be used alone at tangencies.'))
if __name__=='__main__':main()
