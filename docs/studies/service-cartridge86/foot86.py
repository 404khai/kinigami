from survey86 import *
b=book();m=pose(b,'LOCK',0,0);foot=m['foot 1'];rr=[]
for x in [-30,-29,-28,-27,-26.5,-26,-25,-24]:
 for y in [1,1.4,1.8,2.2,2.6,3.0,3.4,3.8,4.2,4.6,5.0,6.,7.]:
  q=foot.translate([x+28.7,y-4.1,0]);obs={n:v for n,v in m.items() if n not in ['foot 1','clamshell 0','clamshell 1']};h=contacts({'f':q},obs);ds=max(np.linalg.norm(mesh(q)-[-20.97,0,0],axis=1));rr.append((sum(r[0] for r in h),ds,x,y,h[:1]))
print(sorted(rr)[:12])
