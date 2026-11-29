from steer86 import b,q,ns,p,yz,np,mesh,contacts,SANG
ss=[k for k in b if k.startswith(('sleeve 0615','sleeve wire','sleeve motor band','sleeve gearhead','sleeve floating','sleeve coupling','sleeve pinion','sleeve transfer root 0','sleeve transfer teeth 0'))]
obs={n:v for n,v in q.items() if n not in ns+ss and not n.startswith(('clamshell','eject train teeth 0','sleeve transfer teeth 1'))}
ls=[]
for ea in [86,88,90]:
 ed=np.r_[0,yz(8.28,ea)-yz(8.28,98)];e={n:q[n].translate(ed) for n in ns}
 for sa in range(39,70,2):
  d=np.r_[0,yz(5.76,SANG+sa)-yz(5.76,SANG+69)];s={n:q[n].translate(d) for n in ss}
  h=contacts(s,obs)+contacts(e,obs)+contacts(s,e)
  rho=max(np.linalg.norm(mesh(v)-[-20.97,0,0],axis=1).max() for v in list(e.values())+list(s.values()))
  ls.append((sum(x[0] for x in h)+max(0,rho-29.79)*10,ea,sa,rho,h[:2]))
print(sorted(ls)[:8])
