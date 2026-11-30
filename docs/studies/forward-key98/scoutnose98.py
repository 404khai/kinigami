from lib98 import *
b=book();m=pose(b,'PARK',0,0,True);p=ik.pivot[1:]
for ang in np.arange(0.,360.,15):
 end=p+np.array(at(.47,ang));tip=cyl((-16.835,-15.63),.125,*end)
 H=hits(tip,m);V=hits(linear_sweep(tip,8.10),m)
 arm=blade((-15.78,-15.50),np.array(at(5.82,60)),end,.38)
 H2=hits(arm,m);V2=hits(linear_sweep(arm,8.10),m)
 print(ang,'key',list(H),'swept',list(V),'arm',list(H2),'swept',list(V2),flush=True)
