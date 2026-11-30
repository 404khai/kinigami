from survey94 import *
def main():
 b=book();c=EC;p0=c+yz(8.64,143.);m0=p0+yz(8.28,MOTANG)
 def axes(p,m):
  cs=[p,m];out=[p]
  for u,v,nu,nv,ni in [(p,m,51,18,27),(c,p,50,18,24)]:
   e=v-u;L=np.linalg.norm(e);e/=L;R=.08*(nu+ni);S=.08*(nv+ni);t=(L*L+R*R-S*S)/(2*L)
   if R*R<t*t:return []
   out.append(u+t*e+sqrt(R*R-t*t)*np.array([-e[1],e[0]]))
  return out
 targets=[(n,m,g) for n,(m,g,*_) in b.items() if g not in ('guest',) and not n.startswith('eject ')]
 obs=[]
 for n,m,g in targets:
  if g=='yaw':
   for a in [-15.,-10.,0,10.,15.]:
    q=m.translate(-PIV).rotate([0,0,a]).translate(PIV);obs.append((n,bb(q),q))
  else:obs.append((n,bb(m),m))
 def check(ms):
  for n,m in ms:
   bbx=bb(m)
   for k,a,q in obs:
    if np.max(np.maximum(a[:3]-bbx[3:],bbx[:3]-a[3:]))>.08:continue
    if m.min_gap(q,.08)<.055 and k not in ['yaw shaft']:return n,k
  return None
 for d in [0,-3,3,-6,6,-9,9,-12,12,-15,15,-20,20,-25,25,-30,30,-40,40]:
  p=m0+yz(8.28,270+d);a=axes(p,m0)
  if not a:continue
  w,h=a[1:];ms=[('aft',cyl((-37.76,-35.30),3.38,*p)),('wheel',cyl((-35.18,-34.58),4.24,*p)),('front',cyl((-30.94,-28.48),3.38,*p)),('idle1',cyl((-37.42,-36.82),2.32,*w)+cyl((-35.18,-34.58),2.32,*w)),('idle2',cyl((-32.8,-31.35),2.08,*h))]
  print(d,p,check(ms),flush=True)
if __name__=='__main__':main()
