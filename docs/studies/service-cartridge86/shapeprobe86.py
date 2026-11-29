from survey86 import *
b=book();m=pose(b,'LOCK',0,0)
for h,g in json.load(open('frontier86.json'))['exterior_referred_to_SAT']:
 for a in [-15,15]:
  gg=m[g].translate(-PIV).rotate([0,0,-a]).translate(PIV+[PITCH,0,0]);d=gg^m[h]
  if d.volume()>1e-9:print(h,g,a,d.volume(),bb(d),bb(d.translate(-PIV-[PITCH,0,0]).rotate([0,0,a]).translate(PIV)),flush=True)
