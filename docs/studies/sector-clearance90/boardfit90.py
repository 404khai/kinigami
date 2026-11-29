from survey90 import *
def main():
 b=book();group=['controller board incl LDO SWD','BMD antenna air reserve','bus connector','yaw H-bridge'];npos={}
 cases=[group[:2],group[2:3],group[3:]]
 for ns in cases:
  q=union(b[n][0] for n in ns);q=loc(q,-PCB);targets=[(n,loc(v,-PCB)) for n,(v,g,*_) in b.items() if n not in ns and n not in ['pcb lid','pcb cassette','clamshell 0','clamshell 1'] and g!='guest'];base=bb(q);targets=[(n,z,bb(z)) for n,z in targets];res=[]
  for dy,dz,dx in product(np.arange(-.75,2.76,.25),np.arange(-3,2.51,.25),np.arange(-1.50,1.51,.25)):
   d=np.array([dx,dy,dz]);z=base+np.tile(d,2)
   if z[0]<-37.49 or z[3]>-15.11 or z[1]<16.13 or max(abs(z[[2,5]]))>8.24 or z[4]>(26.3 if len(ns)==2 else 22.85):continue
   m=q.translate(d);pen=0.;mg=.13
   for n,k,ab in targets:
    if max(np.maximum(z[:3]-ab[3:],ab[:3]-z[3:]))>.14:continue
    v=m.min_gap(k,.14);mg=min(v,mg);pen+=max(.12-v,0.)**2
    if v<1e-8:pen+=max((m^k).volume(),0)**.7
   res.append((pen+np.linalg.norm(d)*.00012,dx,dy,dz,mg))
  if not res:print(ns,'no options');continue
  r=min(res);print(ns,r,flush=True);d=r[1:4]
  for n in ns:
   q,g,mt,k=b[n];b[n]=(loc(loc(q,-PCB).translate(d),PCB),g,mt,k)
if __name__=='__main__':main()
