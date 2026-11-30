"""Full registered solid-pair broad phase; exact exposed solids, actual shared hinge transform."""
from survey92 import *
from functools import lru_cache
def main():
 b=book(); names=[k for k in b if b[k][1]!='guest'];m={k:v[0] for k,v in b.items()}
 # calculate real mesh coordinate extrema over the full interval with a uniform-angle
 # sample; the chord sag gives an elementwise bound on each intervening curve.
 def swept(q,angle):
  v=mesh(q);v=v[ConvexHull(v).vertices];w=v-PIV;r=np.max(np.linalg.norm(w[:,:2],axis=1))
  vs=np.vstack([w@np.array([[cos(a),sin(a),0],[-sin(a),cos(a),0],[0,0,1]])+PIV for a in np.deg2rad(np.arange(-15,15.1,3))]) if angle else v
  ep=np.array([1,1,0])*r*(1-cos(radians(1.5))) if angle else np.zeros(3)
  return np.r_[vs.min(axis=0)-ep,vs.max(axis=0)+ep]
 def travel(k):
  g=b[k][1]
  if ik.motions(g):return np.min(ik.motions(g),axis=0),np.max(ik.motions(g),axis=0)
  if g.startswith('r') and g[1:].isdigit():
   w=np.r_[.22,yz(G1-G0,int(g[1:]))];return np.minimum(0,w),np.maximum(0,w)
  lo,hi={'cage':(0,.245),'draw':(0,1.29),'sleeve':(-4.60,0),'eject':(0,8.10),'spin':(0,2.62),'stop':(0,2.62),'dpin':(0,2.62),'coil':(0,1.29)}.get(g,(0,0));return np.array([lo,0.,0.]),np.array([hi,0.,0.])
 def base(k):
  g=b[k][1];q=m[k]
  if g=='guardrot':q=ik.guardcap(q)
  if g in ('nut','drot'):
   c=yz(17.70,DANG) if g=='drot' else np.zeros(2);v=mesh(q);r=max(np.linalg.norm(v[:,1:]-c,axis=1))/cos(pi/N);q=cyl((min(v[:,0]),max(v[:,0])),r,*c)
  if g=='cam':
   a=SCLOCK;C=SCENTER;v=mesh(loc(q,-a).translate(-C));r=max(np.linalg.norm(v[:,:2],axis=1))/cos(pi/N);q=loc(zpin(0,0,(min(v[:,2]),max(v[:,2])),r).translate(C),a)
  return q
 bs={k:base(k) for k in names};hs={};gs={};dx=np.r_[[PITCH,0.,0.],[PITCH+7.50,0.,0.]]
 for k in names:
  g=b[k][1];lo,hi=travel(k);hs[k]=swept(bs[k],g=='yaw')+np.r_[lo,hi]
  gb=swept(bs[k],g!='yaw')
  if g=='yaw':gs[k]=gb+dx
  else:
   # independent guest component translations can rotate around its hinge.
   pads=np.array([max(abs(lo[j]),abs(hi[j])) for j in range(3)])
   pad=np.array([pads[0]+.259*pads[1],pads[1]+.259*pads[0],pads[2]])
   gs[k]=gb+dx+np.r_[-pad,pad]
 pairs=[(h,g) for h in names for g in names if cand(hs[h]+np.r_[[-1e-6]*3,[1e-6]*3],gs[g])]
 print(len(pairs),'candidates of',len(names)**2,[(g,b[g][1]) for g in sorted(set(g for h,g in pairs))],flush=True)
 # Local tail is registered, not yawed by its own hinge. Intentional coupling pairs
 # need their own signed contact audit; don't deplete intervals chasing zero-gap contacts.
 targets=[]; regs=[];known=[];rows=[]
 coupled=['guest '+x for x in ['tri-flat pin','eject boss','flange','ball and stem 60','ball and stem 180','ball and stem 300']]
 ext=lambda n:n.startswith(('clamshell','cell lid','pcb lid','cell cassette','pcb cassette','cell M2','pcb M2','cell screw lug','pcb screw lug','foot'))
 for h,g in pairs:
  if ext(h) and ext(g):known.append([h,g]);continue
  if b[g][1]=='yaw' and 'guest '+g.removeprefix('own ') in coupled:regs.append([h,g]);continue
  targets.append([h,g])
 print('targets',len(targets),'registered',len(regs),'ext',len(known),flush=True)
 for h,g in targets:
  gf=b[g][1];hf=b[h][1];row={'host':h,'guest':g};cells=0;low=100.;bad=[]
  if hf=='yaw' or gf not in ('yaw','fixed','drot','draw','eject','dpin','spin','stop'):
   rows.append({**row,'unresolved':'moving guest or host yaw not excluded by whole-stroke broad phase'});continue
  # Host displacement relative to the advancing guest: monotone per branch.
  # All candidates with rotating host should have been excluded by global broad phase.
  if hf in ('nut','drot','cam','coil','spin','dpin','stop'):
   rows.append({**row,'unresolved':'nontranslating host not excluded by whole-stroke broad phase'});continue
  hq=m[h];gq=bs[g] if gf=='drot' else m[g];rho=max(np.linalg.norm((mesh(gq)-PIV)[:,:2],axis=1))
  @lru_cache(None)
  def rot(a,ux):return gq.translate(np.array([ux,0,0])-PIV).rotate([0,0,-a]).translate(PIV+[PITCH,0,0]) if gf!='yaw' else gq.translate([PITCH,0,0])
  intervals=[('DRAW',0.,1.),('UNLOCK',0.,1/3),('UNLOCK',1/3,1.),('EJECT',0.,.60/8.1),('EJECT',.60/8.1,1.)]
  for ph,tl,tr in intervals:
   def vec(t):
    p=phase(ph,t);return np.asarray(p[hf])-p['guest']
   def audit(l,r,a,z,u,w,dep=0):
    nonlocal low,cells
    if bad:return
    t=(l+r)/2;aa=(a+z)/2;v=vec(t);gd=2*rho*sin(radians((z-a)/4)) if gf!='yaw' else 0.;td=float(np.linalg.norm(np.maximum(abs(vec(l)-v),abs(vec(r)-v))))
    uc=(u+w)/2;ud=(w-u)/2;gd+=max(abs(u),abs(w))*2*sin(radians((z-a)/4));d=td+gd+ud+1e-8;ga=rot(aa,uc);hm=hq.translate(v);qb=bb(hm);rb=bb(ga);ab=np.linalg.norm(np.maximum(np.maximum(qb[:3]-rb[3:],rb[:3]-qb[3:]),0))
    sep=float(ab) if ab>d else hm.min_gap(ga,d+.05)
    if sep>d:cells+=1;low=min(low,sep-d);return
    vol=(hm^ga).volume() if cand(qb,rb) else 0.
    if vol>1e-8 or dep>=19 or d<1e-7:
     bad.append([ph,t,aa,vol,sep,d]);return
    if ud>max(td,gd):audit(l,r,a,z,u,uc,dep+1);audit(l,r,a,z,uc,w,dep+1)
    elif gd>=td:audit(l,r,a,aa,u,w,dep+1);audit(l,r,aa,z,u,w,dep+1)
    else:audit(l,t,a,z,u,w,dep+1);audit(t,r,a,z,u,w,dep+1)
   ugl,ugh=travel(g);audit(tl,tr,-15,15,ugl[0],ugh[0])
  rows.append({**row,'certified_cells':cells,'minimum_gap_lower_mm':low if not bad else None,'first_unresolved':bad})
 dump('frontier92.json',dict(label='exploratory',cartesian_pairs=len(names)**2,whole_stroke_AABB_candidates=len(pairs),exterior_referred_to_SAT=known,registered_interface=regs,remaining=rows,note='Independent own yaw and guest yaw. Global bounds include continuously rotating stock and independent internal guest motions. Rear yawing tail becomes stationary relative to the host receiver under registration. Strict interval gaps on listed non-interface pairs; registered guest pin/ball/boss/flange pairs need the separate local coupling audit, and registered contact is intentional. No result about off-axis approach or load.'))
if __name__=='__main__':main()
