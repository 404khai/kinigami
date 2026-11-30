from survey90 import *
b=book()
for dx in [-1.32,-1.20,-.67,.0]:
 for n in ['eject train teeth 0','eject train teeth 1','eject train teeth 2','eject train idler pad 0','eject train idler pad 1']:
  q=b[n][0].translate([dx,0,0]);hits=[]
  for k,(z,g,*_) in b.items():
   if k.startswith(('eject train','eject idle','eject pinion','eject relay','eject floating','eject gearhead','eject coupling','clamshell')) or g=='guest':continue
   rr=[z.translate(-PIV).rotate([0,0,a]).translate(PIV) for a in range(-15,16,3)] if g=='yaw' else [z]
   for r in rr:
    if cand(bb(q),bb(r)) and (v:=(q^r).volume())>1.e-6:hits.append((k,round(v,4)));break
  print(dx,n,hits)
# physically accessible aft station for clock 180: put guide around rod on
# inside of hollow skirt, in front of crosshead endpoint and clear of screw.
for x in [-17.3,-16.8,-16.6,-16.3,-16.05,-15.8]:
 q=ring((x,x+.65),.46,.72,*yz(5.82,180))
 coll={}
 for ph,t in [('LOCK',0),('DRAW',1),('UNLOCK',1),('EJECT',1)]:
  mm=pose(b,ph,t,0)
  for v,n,k in contacts({'aft ring':q},mm):
   coll[k]=max(coll.get(k,0),v)
 print('aftguide',x,coll)
