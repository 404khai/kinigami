"""Audit each new fixed eject wheel, idler support and lug across internal stock motions."""
from survey94 import *
def main():
 b=book();src=[n for n in b if n.startswith(('eject train','eject thrust mesh','eject pinion L415','eject pinion flanged driver','eject relay NSK692','eject relay housing brace','eject relay axle'))];lines=[];bad=[];near=[]
 from itertools import combinations
 sel=json.load(open('routes94.json'))
 def motion(q,g):
  if g=='guardrot':return ik.guardcap(q),0.
  if ik.motions(g):return hull(np.vstack([mesh(q)+d for d in ik.motions(g)])),0.
  if g=='cam':
   a=SCLOCK;C=SCENTER;v=mesh(loc(q,-a).translate(-C));r=max(np.linalg.norm(v[:,:2],axis=1));return loc(zpin(0,0,(min(v[:,2]),max(v[:,2])),r/cos(pi/N)).translate(C),a),0.
  if g in ('nut','drot'):
   vp=mesh(q);z=yz(17.7,DANG) if g=='drot' else [0,0]
   return cyl((min(vp[:,0]),max(vp[:,0])),max(np.linalg.norm(vp[:,1:]-z,axis=1))/cos(pi/N),*z),0.
  if g=='yaw':return q,max(np.linalg.norm((mesh(q)-PIV)[:,:2],axis=1))
  d={'sleeve':-4.60,'draw':1.29,'eject':8.1,'spin':2.62,'stop':2.62,'dpin':2.62,'coil':1.29,'cage':.245}.get(g,0.)
  if g.startswith('r') and g[1:].isdigit():
   return union(q.translate([x,*yz(y,int(g[1:]))]) for x,y in product([0,.22],[0,G1-G0])).hull(),0.
  return ((q+q.translate([d,0,0])).hull() if d else q),0.
 others={k:motion(q,g) for k,(q,g,_,_) in b.items() if g!='guest'}
 # Explicitly designate joint or meshing interfaces, never any cross-subsystem contact.
 joins=set()
 def join(a,b):joins.add(frozenset([a,b]))
 for st in ['eject train','eject thrust mesh']:
  for i in [0,1,2]:join(st+' root '+str(i),st+' teeth '+str(i))
  for i in [0,1]:
   join(st+' teeth '+str(i),st+' teeth 2');join(st+' idler pad '+str(i),st+' fixed idler pin');join(st+' idler pad '+str(i),st+' mount web '+str(i))
  join(st+' idler bush',st+' root 2')
 for i in [0,1]:join('eject pinion L415 '+str(i),'eject pinion L415 '+str(i)+' seat')
 join('eject pinion flanged driver','eject floating torque tube');join('eject pinion flanged driver','eject train root 1')
 for tag in ['aft','front']:
  name='eject relay NSK692 '+tag;join(name,name+' seat');join(name,'eject relay axle')
 for i,tag in enumerate(['aft','front']):
  join('eject relay housing brace '+str(i),'eject relay NSK692 '+tag+' seat');join('eject relay housing brace '+str(i),'eject F3-8M '+str(i)+' seat')
 for i,n in enumerate(['eject pinion L415 0 seat','eject motor band 0']):join('eject train mount web '+str(i),n)
 for i in [0,1]:join('eject thrust mesh mount web '+str(i),'eject F3-8M '+str(i)+' seat')
 for x in ['eject train root 0','eject thrust mesh root 1']:join(x,'eject relay axle')
 join('eject thrust mesh root 0','eject thrust flange')
 for n in src:
  q=b[n][0];a=bb(q)
  for k,(f,r) in others.items():
   if k==n or k in src and src.index(k)<src.index(n):continue
   z=bb(f);db=2*r*sin(radians(7.5))
   if np.linalg.norm(np.maximum(0.,np.maximum(a[:3]-z[3:],z[:3]-a[3:])))>db+.20:continue
   failed=[]
   def gap(l,u,lev):
    if failed:return 0.
    h=(l+u)/2;y=f.translate(-PIV).rotate([0,0,h]).translate(PIV) if r else f;bound=2*r*sin(radians((u-l)/4))
    d=q.min_gap(y,bound+.2)
    if d>bound+(.060001 if r and lev<12 else 1.e-8):return d-bound
    if (q^y).volume()>1e-9:failed.append(h);return 0.
    if r and lev<15:return min(gap(l,h,lev+1),gap(h,u,lev+1))
    return 0.
   ds=gap(-15,15,0);pair=frozenset([n,k])
   row=[n,k,ds]
   if pair in joins:lines.append(row)
   elif ds>0:near.append(row)
   else:bad.append([*row,(q^f).volume(),b[k][1]])
 # Journal fits are load-transmitting interfaces, not free clearance: keep their measured gaps.
 fits={frozenset(['eject pinion L415 '+str(i),'eject floating torque tube']) for i in [0,1]}|{frozenset([s+' idler bush',s+' fixed idler pin']) for s in ['eject train','eject thrust mesh']}
 fitrows=[r for r in near if frozenset(r[:2]) in fits]
 near=[r for r in near if frozenset(r[:2]) not in fits]
 dump('supports94.json',dict(label='exploratory',working_journal_fit_gaps=fitrows,designated_joints_and_tooth_working_envelopes=lines,nonworking_nearby=near,unresolved=bad,scope='Every changed eject wheel/root and idler pad/web/pin and motor L415 seat versus every non-guest stock. Translation hulls and circumscribed angular stock superset; continuous yaw with arc displacement debit. All tooth shapes are tooth-band reserves. Intended root fit, bearing interfaces, bolted/welded mounting lands and working tooth bands do not prove a realizable gear profile, life or strength.'))
if __name__=='__main__':main()
