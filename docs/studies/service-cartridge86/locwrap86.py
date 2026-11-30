from survey86 import *
b=book();m=pose(b,'DRAW',.5,0);ha=m['barrel']
for ga in [14.6,15.]:
 for u in [0,.645,1.29]:
  ag=-ga;q=b['draw wrap yoke'][0].translate([u,0,0]).translate(-PIV).rotate([0,0,ag]).translate(PIV+[PITCH,0,0])
  z=q^ha
  if z.volume()>0:print(ga,u,z.volume(),bb(z.translate(-PIV-[PITCH,0,0]).rotate([0,0,ga]).translate(PIV-[u,0,0])))
