"""Refine internal hull candidates with true 3D rigid solids and continuous relative translations."""
from survey94 import *
from collections import Counter
from functools import lru_cache
def main():
 b=book();h=json.load(open('allstock94.json'));R=json.load(open('resolve94.json'))['rows'];led=[]
 travel={'fixed':(0,0),'spin':(0,2.62),'dpin':(0,2.62),'stop':(0,2.62),'cage':(0,.245),'draw':(0,1.29),'sleeve':(-4.60,0),'eject':(0,8.10)}
 def cap(x,ri,ro):
  z=cyl(x,ro/cos(pi/N)+1e-7)
  return z-cyl((x[0]-.1,x[1]+.1),ri*cos(pi/N)-1e-7) if ri>1e-6 else z
 @lru_cache(None)
 def rotor(n):
  q,g,*_=b[n];v=mesh(q);bbx=bb(q)[[0,3]]
  if g=='cam':
   v=mesh(loc(q,-SCLOCK).translate(-SCENTER));rr=max(np.linalg.norm(v[:,:2],axis=1));return loc(zpin(0,0,(v[:,2].min(),v[:,2].max()),rr/cos(pi/N)+1e-7).translate(SCENTER),SCLOCK)
  if n=='indexed journal hub':ss=[((-25.72,-17.90),9.65,9.965),((-20.40,-19.89),9.82,11.45),((-19.90,-17.90),9.82,14.925)]
  elif n.startswith('nut service clip '):ss=[((-20.02,-19.83),9.09,hypot(11.50,.24)),((-20.02,-17.82),10.95,12.05)]
  else:
   ctr=yz(17.70,DANG) if g=='drot' else np.zeros(2);f=q.translate([0,*(-ctr)]);V=mesh(f);rr=max(np.linalg.norm(V[:,1:],axis=1));ri=f.min_gap(cyl((bbx[0]-.1,bbx[1]+.1),.001),rr)
   return cap(bbx,ri,rr).translate([0,*ctr])
  return union(cap(x,i,o) for x,i,o in ss)
 def audit(n,k):
  q,g,*_=b[n];f,j,*_=b[k]
  rot=[];A=travel.get(g);B=travel.get(j)
  if g in ('nut','cam','drot'):q=rotor(n);A=(0,0);rot.append(n)
  if j in ('nut','cam','drot'):f=rotor(k);B=(0,0);rot.append(k)
  if g=='yaw' or j=='yaw': # let f orbit and q translate
   if g=='yaw':n,k=k,n;q,f=f,q;g,j=j,g;A,B=B,A
   B=(0,0);ang=15.;rho=max(np.linalg.norm((mesh(f)-PIV)[:,:2],axis=1))
  else:ang=rho=0.
  if A is None or B is None:return None
  low=.50;cells=0;bad=[];tested=0;ba=bb(q)
  @lru_cache(None)
  def yaw(a):
   z=f.translate(-PIV).rotate([0,0,a]).translate(PIV) if ang else f
   return z,bb(z)
  def chk(l,h,a,z,dep):
   nonlocal low,cells,tested
   if bad:return
   x=(l+h)/2;m=(a+z)/2;tx=(h-l)/2;dy=2*rho*sin(radians((z-a)/4));D=tx+dy+1e-9;u=q.translate([x,0,0]);v,bv=yaw(m)
   aa=ba+np.r_[[x,0,0],[x,0,0]]
   ab=np.linalg.norm(np.maximum(0.,np.maximum(aa[:3]-bv[3:],bv[:3]-aa[3:])))
   gap=ab if ab>D else u.min_gap(v,D+.05);tested+=1
   if gap>D+1e-8:cells+=1;low=min(low,gap-D);return
   if gap<1e-8 or tested>=3500 or dep>=18:
    bad.append(dict(dx=x,guest_yaw=m,midpoint_gap=gap,debit=D,signed_midpoint_volume=(u^v).volume() if gap<1e-8 else None));return
   if dy>tx:chk(l,h,a,m,dep+1);chk(l,h,m,z,dep+1)
   else:chk(l,x,a,z,dep+1);chk(x,h,a,z,dep+1)
  chk(A[0]-B[1],A[1]-B[0],-ang,ang,0)
  return dict(order=[n,k],lower_mm=low if not bad else None,first_unclosed=bad,nodes=tested,rotor_enclosures=rot)
 for raw,r in zip(h['contact_or_unresolved'],R):
  assert raw['parts']==r['parts'];n,k=r['parts']
  if raw['same_rigid_motion']:continue
  if r['category']=='positive in narrower enclosure':led.append(dict(parts=[n,k],lower_mm=r['refinement']['lower_mm'],source='resolve94'));continue
  if r['category'] in ('working gear envelopes','working M18 thread envelopes','phase-dependent index engagement; not independent free motion','pilot hard-stop datum','cam/follower working pair; sampled stroke only','roller track or trunnion working contact'):
   led.append(dict(parts=[n,k],status=r['category']));continue
  v=audit(n,k)
  if v and v['lower_mm'] is not None:led.append(dict(parts=[n,k],**v));continue
  led.append(dict(parts=[n,k],status='not separated',detail=v,review=r['category']))
 dump('narrow94.json',dict(label='exploratory',counts=dict(Counter(r.get('status','strict positive') for r in led)),rows=led,note='Complete internal moving-pair residual ledger. All same-group stock stays in resolve94. Independent axial travel of both stocks is the entire relative interval, bounded by midpoint separation less travel debit. Full nut/draw/cam rotation uses construction annuli; yaw uses independent angle/translation cells. Zero in an enclosure or in the independent Cartesian product is NOT evidence of a legal co-phased collision. Boundary contacts and sub-resolution cases remain explicit.'))
if __name__=='__main__':main()
