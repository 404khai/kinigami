from trial86 import *
b=book();rows=[]
for ang in [0,33,59,88,117,148,176,-73]:
 m=pose(b,'LOCK',0,15,selector=ang)
 for g in ['spin','dpin','stop']:
  s={n:m[n] for n in m if b[n][1]==g}
  h=contacts(s,{n:q for n,q in m.items() if b[n][1]!=g})
  print(ang,g,h[:10])
 if ang==0:print('T',contacts({n:m[n] for n in m if b[n][1]=='yaw'},{n:q for n,q in m.items() if n.startswith('eject ')}))
