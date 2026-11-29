from survey86 import *
def trial():
 b=book(); base=pose(b,'LOCK',0,0)
 for a in [-15,0,15]:
  m=pose(b,'LOCK',0,a);print('tail',a,contacts({n:q for n,q in m.items() if n.startswith(('own flange','own eject','turn fork','tail fair'))},{n:q for n,q in m.items() if n.startswith('eject ')}))
 for i in range(1,20):
  a=CAMANG+18*i;c=yz(13.5,a)-yz(.41,a+90)
  checks={'stop bush':ring((-17.65,-16.05),.773,1.48,*c),'stop swept':cyl((-20.32,-11.94),.75,*c),'far':ring((-20.35,-19.95),.774,1.36,*c)}
  hit=contacts(checks,{n:q for n,q in base.items() if not n.startswith(('rotating hollow nut','cross roller support split'))})
  if not hit:print('clear secondary',i,a,c.round(3))
  elif i<4:print(i,hit[:3])
if __name__=='__main__':trial()
