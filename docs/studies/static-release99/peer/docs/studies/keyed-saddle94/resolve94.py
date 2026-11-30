"""Adjudicate raw internal candidates without globally exempting same-motion stock."""
from survey94 import *
from servicepath94 import sweep
from collections import Counter
from itertools import product
def main():
 b=book()
 def read(n):return json.load(open(n+'94.json'))
 h=read('allstock');yaw={(r['tail'],r['drive']):r for r in read('yaw')['rows']};led=[]
 def tight(n,k):
  print('angular refinement',n,'|',k,flush=True)
  # Rotate the ACTUAL polygonal stock, not a filled disk. Bounding each
  # vertex's travel from the midpoint also bounds every point in each face.
  f,g,*_=b[n];z,h,*_=b[k]
  if h=='sleeve':z=sweep(z,[-4.60,0,0])
  # Explicit pre-subtraction component envelopes: circumradius/cos(pi/N)
  # encloses every rotated faceted outer wall; inner radius*cos(pi/N)
  # excludes at most the intersection of all the rotated polygonal bores.
  def band(x,ri,ro):return ring(x,ri*cos(pi/N)-1e-7,ro/cos(pi/N)+1e-7)
  spans=None
  if n.startswith('nut service clip '):spans=[((-20.02,-19.83),9.09,hypot(11.50,.24)),((-20.02,-17.82),11.50-.55,11.50+.55)]
  if n=='indexed journal hub':spans=[((-25.72,-17.90),9.65,9.965),((-20.40,-19.89),9.82,11.45),((-19.90,-17.90),9.82,14.925)]
  if spans:
   sup=union(band((x[0],x[1]+(4.60 if h=='sleeve' else 0)),i,o) for x,i,o in spans);d=sup.min_gap(b[k][0],.20)
   if d>1e-7:return dict(method='union of individual complete rotational annuli',lower_mm=d)
   if n=='indexed journal hub' and k=='cross roller CRBT205A':
    return dict(method='axial shoulder coincides with race end; journal separate from seating face',lower_mm=None)

  if g=='cam':
   f=loc(f,-SCLOCK).translate(-SCENTER);z=loc(z,-SCLOCK).translate(-SCENTER);axis=2
  else:axis=0
  R=max(np.linalg.norm(np.delete(mesh(f),axis,axis=1),axis=1));cells=0;lower=1e9;fail=[]
  def it(l,u,dep=0):
   nonlocal cells,lower
   if fail:return
   m=(l+u)/2;a=[0.,0.,0.];a[axis]=m;q=f.rotate(a);d=2*R*sin(radians((u-l)/4))+1e-9;gap=q.min_gap(z,d+.060)
   if gap>d:lower=min(lower,gap-d);cells+=1;return
   vol=(q^z).volume()
   if vol>1e-8 or dep>=14:fail.append([l,u,m,gap,d,max(0.,vol)]);return
   it(l,m,dep+1);it(m,u,dep+1)
  # Symmetry-independent radial slice bound: preserve every axial station.
  # In each slab bound the outer radius from *both faces* and the inner
  # radius by distance to a thin axial probe segment. Only the true target
  # intersecting the same axial slab can limit this pair.
  fz=f if axis==2 else f.rotate([0,-90,0]);zz=z if axis==2 else z.rotate([0,-90,0])
  v=mesh(fz);lo,hi=bb(zz)[[2,5]];he=np.unique(np.r_[v[:,2].min()-1e-8,v[:,2].round(7),v[:,2].max()+1e-8])
  if len(he)>300:he=np.unique(np.r_[he[::int(np.ceil(len(he)/250))],he[-1]])
  touch=False;mm=.06
  for l,u in zip(he,he[1:]):
   if u<lo-.06 or l>hi+.06 or u<=l:continue
   q=fz.trim_by_plane([0,0,1],l-3e-7).trim_by_plane([0,0,-1],-u-3e-7)
   if q.is_empty():continue
   ro=max(np.linalg.norm(mesh(q)[:,:2],axis=1))/cos(pi/N)+1e-7
   dist=q.min_gap(zpin(0,0,(l-.10,u+.10),.001),ro)
   cap=zpin(0,0,(l-2e-7,u+2e-7),ro)
   if dist>1e-6:cap-=zpin(0,0,(l-.02,u+.02),dist-1e-6)
   gap=zz.min_gap(cap,.06);mm=min(mm,gap)
   if gap<1e-7:touch=True;break
  if not touch:return dict(method='axially sliced extremal annuli',lower_mm=mm)
  it(-73.,176.) if g=='cam' else it(0.,360.)
  return dict(method='angle/finite-solid subdivision',lower_mm=lower if not fail else None,first_unclosed=fail,closed_cells=cells)
 def bounds(n,k):
  g,h=b[n][1],b[k][1]
  if {n,k}=={'dpin return fork','clamshell 1'}:return dict(method='convex endpoint hull vs fixed shell',lower_mm=(b[n][0]+b[n][0].translate([2.62,0,0])).hull().min_gap(b[k][0],2.))
  if (n,k) in yaw or (k,n) in yaw:
   r=yaw.get((n,k),yaw.get((k,n)));return dict(method='yaw94 row',lower_mm=r['lower_gap_mm'])
  if g in ('cam','nut') and h in ('fixed','sleeve') or h in ('cam','nut') and g in ('fixed','sleeve'):
   a,d=(n,k) if g in ('cam','nut') else (k,n);o=b[d][1]
   if d in ['selector motor key','selector sun torque sleeve','cross roller CRBT205A','cross roller front seat','sleeve lock bushing 0','sleeve lock bushing 0 seat','stop bushing 0','stop bushing 0 seat'] or a.startswith('nut service clip') and o=='sleeve':return tight(a,d)
  return None
 def ident(n,k):
  ns={n,k};s=n+' | '+k
  if ('teeth' in n and 'teeth' in k) or 'yaw pinion | yaw 114T sector' in s:return 'working gear envelopes'
  if ns=={'rotating hollow nut','slotted sleeve and skirt'}:return 'working M18 thread envelopes'
  if (n.startswith('slotted sleeve') and k.startswith('roller ')) or (n.startswith('roller ') and k=='rail-free cage'):return 'roller track or trunnion working contact'
  if n.endswith('closed cam') and k.endswith('follower'):return 'cam/follower working pair; sampled stroke only'
  if n=='indexed journal hub' and k in ['stop pilot','sleeve index pin'] or ns=={'draw index pin','draw index disc'}:return 'phase-dependent index engagement; not independent free motion'
  if 'series spring' in s or 'cage reset abutment' in s or ns=={'cage return bell','return shoulder'} or 'draw input stop' in s:return 'designated spring/stop; endpoint or coupled trajectory'
  if ns=={'stop depth datum','pilot seat indication flag'}:return 'pilot hard-stop datum'
  if 'support' in s or 'bearing' in s or 'bush' in s or 'seat' in s or 'L415' in s or 'F3-8M' in s or 'CRBT' in s:return 'bearing/structural interface candidate; not air-gap proof'
  return None
 for row in h['contact_or_unresolved']:
  n,k=row['parts'];why=ident(n,k);extra=bounds(n,k)
  if extra and extra['lower_mm'] is not None and extra['lower_mm']>0:verdict='positive in narrower enclosure'
  elif why:verdict=why
  elif row['same_rigid_motion']:verdict='rigid construction overlap' if row['sample_witness'] else 'rigid construction tangent/fit'
  else:verdict='unresolved motion-envelope contact'
  led.append(dict(parts=[n,k],category=verdict,refinement=extra,sample=row['sample_witness']))
 # True 3D swept lid; do not assume a prism or uniform screw-tab thickness.
 lids={};m=pose(b,'LOCK',0,0)
 for tag,ang in [('cell',CELL),('pcb',PCB)]:
  n=tag+' lid';dr=[0,*yz(12,ang)];q=sweep(m[n],dr);crit=[]
  for k,f in m.items():
   if k==n or k.startswith(tag+' M2 screw'):continue
   if np.any(np.maximum(bb(f)[:3]-bb(q)[3:],bb(q)[:3]-bb(f)[3:])>.10):continue
   gap=q.min_gap(f,.10);vol=max(0.,(q^f).volume());crit.append([k,gap,vol])
  lids[tag]=crit
 dump('resolve94.json',dict(label='exploratory',counts=dict(sorted(Counter(r['category'] for r in led).items())),rows=led,lid_exact_sweeps=lids,scope='Every remaining internal broad-sweep pair has a row. Rigid construction includes integral unions, seats and stock/fastener reserves: co-motion alone does not prove a manufacturable joint. Candidate groups are not exemptions; clutch/teeth/thread and contact-contingent handoff require actual state, working geometry and load. Rotation enclosures with a zero lower gap are not material collision witnesses.'))
if __name__=='__main__':main()
