from survey86 import *
b=book()
def assess(ang):
 a=CAMANG-43;C=np.array([-12.55,14.12,0.])
 motor=[k for k in b if k.startswith(('selector 0615','selector motor','selector pinion','selector reducer pinion'))]
 shift=yz(6.40,ang)-yz(6.40,180);shift=np.array([shift[0],shift[1]*cos(radians(a)),shift[1]*sin(radians(a))])
 s={n:b[n][0].translate(shift) for n in motor};h=[];rho=max(max(np.linalg.norm(mesh(q)-[-20.97,0,0],axis=1)) for q in s.values())
 for t in [-15,0,15]:
  m=pose(b,'LOCK',0,t)
  h+=contacts(s,{k:v for k,v in m.items() if k not in motor and not k.startswith(('clamshell','selector reducer wheel teeth','pcb cassette'))})
 return max([0]+[v for v,n,k in h]),round(rho,2),ang,h[:2]
for a in range(185,350,5):print(assess(a))
