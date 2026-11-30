"""Every internal body pair, continuous conservative swept material. No automatic joint exemptions."""
from survey94 import *
from servicepath94 import sweep
from itertools import combinations
def main():
 b=book();names=[n for n in b if b[n][1]!='guest']
 def envelope(n):
  q,g,*_=b[n];v=mesh(q)
  if g=='guardrot':return ik.guardcap(q)
  if ik.motions(g):return hull(np.vstack([v+d for d in ik.motions(g)]))
  if g=='fixed':return q
  if g=='yaw':
   # Hull of per-angle mesh hull vertices, plus axis-aligned arc sagitta pad.
   v=v[ConvexHull(v).vertices]-PIV;r=max(np.linalg.norm(v[:,:2],axis=1));s=r*(1-cos(radians(1.5)))+1e-8
   w=np.vstack([v@np.array([[cos(a),sin(a),0],[-sin(a),cos(a),0],[0,0,1]])+PIV for a in np.deg2rad(np.arange(-15,16,3))]);w=w[ConvexHull(w).vertices]
   return hull(np.vstack([w+p for p in product([-s,s],[-s,s],[0])]))
  if g in ('drot','nut','cam'):
   # Preserve the *axial* variation in bore, journal and clip radius. Partition
   # by real profile stations, enclose each slab using an axis probe through it.
   vertical=g=='cam'
   c=yz(17.70,DANG) if g=='drot' else np.zeros(2)
   z=loc(q,-SCLOCK).translate(-SCENTER) if vertical else q.translate([0,*(-c)]).rotate([0,-90,0])
   W=mesh(z);H=np.unique(W[:,2].round(8));H=np.unique(np.r_[W[:,2].min()-1.e-8,H[1:-1],W[:,2].max()+1.e-8])
   if len(H)>22:H=np.unique(np.r_[H[::int(np.ceil(len(H)/20))],H[-1]])
   slabs=[]
   for lo,hi in zip(H,H[1:]):
    if hi-lo<1.e-10:continue
    f=z.trim_by_plane([0,0,1],lo-1.e-8).trim_by_plane([0,0,-1],-hi-1.e-8)
    if f.is_empty():continue
    Z=mesh(f);R=max(np.linalg.norm(Z[:,:2],axis=1))/cos(pi/N)+1.e-8
    ri=max(0.,f.min_gap(zpin(0,0,(lo-.10,hi+.10),.001),R)-1.e-8)
    cap=zpin(0,0,(lo,hi),R)
    if ri>1.e-6:cap-=zpin(0,0,(lo-.1,hi+.1),ri)
    slabs.append(cap)
   a=union(slabs)
   return loc(a.translate(SCENTER),SCLOCK) if vertical else a.rotate([0,90,0]).translate([0,*c])
  def envelope_translate(d):
   w=v[ConvexHull(v).vertices];return hull(np.vstack([w,w+np.array([d,0.,0.])]))
  if g=='coil':return envelope_translate(1.29)
  if g.startswith('r') and g[1:].isdigit():return hull(np.vstack([v+[x,*yz(d,int(g[1:]))] for x,d in product([0,.22],[0,G1-G0])]))
  return envelope_translate({'cage':.245,'draw':1.29,'sleeve':-4.6,'spin':2.62,'stop':2.62,'dpin':2.62,'eject':8.10}[g])
 E={n:envelope(n) for n in names};B={n:bb(e) for n,e in E.items()};zero=[];positive=[];broad=0;raw=json.load(open('phase-pairs94.json'))['worst']
 for n,k in combinations(names,2):
  g,h=b[n][1],b[k][1];u,v=E[n],E[k];a,c=B[n],B[k]
  if np.any(np.maximum(a[:3]-c[3:],c[:3]-a[3:])>.000001):broad+=1;continue
  if g==h and g!='coil':u,v=b[n][0],b[k][0]
  gap=u.min_gap(v,.20)
  if gap>1e-7:positive.append([n,k,gap]);continue
  pair=n+' | '+k;zero.append(dict(parts=[n,k],motion=[g,h],enclosure_or_rigid_overlap_mm3=max(0.,(u^v).volume()),sample_witness=raw.get(pair,raw.get(k+' | '+n)),same_rigid_motion=(g==h and g!='coil')))
 dump('allstock94.json',dict(label='exploratory',part_count=len(names),pair_count=len(names)*(len(names)-1)//2,broad_separated=broad,solid_separated=positive,contact_or_unresolved=zero,scope='One Kin, every unordered modeled pair. Full -15..15 yaw, full -73..176 selector, draw/sleeve/cage/eject travel; nut, rotating draw disc and cam conservatively use complete circumscribed rotational envelopes (retain a proven central hole where present), planar arc sagitta added on yaw hull. All linear strokes use conservative convex endpoint hulls, not a prism Boolean. Working interfaces included. Same-group rigid components use true static relative solids. Separate raw pose and narrower interval reports are needed to discriminate real overlap, commanded registry, joints, tangencies, or conservative enclosure overlap; NO automatic exemption. Independent joint motions not included in the model (e.g., true tooth action) not covered.'))
if __name__=='__main__':main()
