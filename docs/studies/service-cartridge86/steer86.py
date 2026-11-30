from survey86 import *
b=book();p=EC+yz(8.64,143)
ns=[k for k in b if k.startswith(('eject 0615','eject wire','eject motor band','eject gearhead','eject floating','eject coupling','eject pinion','eject train root 1','eject train teeth 1'))]
q=pose(b,'LOCK',0,0);obs={n:v for n,v in q.items() if n not in ns and not n.startswith(('clamshell','eject train teeth 0'))}
for a in range(52,101,2):
 d=np.r_[0,yz(8.28,a)-yz(8.28,98)];m={n:q[n].translate(d) for n in ns}
 hits=contacts(m,obs);radius=max(np.linalg.norm(mesh(v)-[-20.97,0,0],axis=1).max() for v in m.values())
 print(a,round(radius,3),hits[:2])
