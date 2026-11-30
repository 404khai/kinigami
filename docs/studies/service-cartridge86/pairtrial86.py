from survey86 import *
b=book()
for yaw in [-15,0,15]:
 m=pose(b,'PARK',0,yaw);q={n:v for n,v in m.items() if n.startswith('eject ') and n not in ('eject crosshead','eject boss')}
 for pref in [('yaw ','own ','turn fork','tail fair','draw driver','draw wrap','slotted sleeve'),('eject 0615','clamshell','eject F3')]:
  print(yaw,contacts(q,{n:v for n,v in m.items() if n.startswith(pref)})[:10])
