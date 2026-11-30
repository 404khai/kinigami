from lib98 import *
def main():
 b=book();m=pose(b,'PARK',0,0,True);p=ik.pivot[1:]
 for y,z in [(-3.4,13.8),(-3.2,14.9),(-2.9,15.5),(1.7,15.8),(5.7,13.),(5.5,14.7),(3.4,15.8),(4.6,10.9),(0.1,11.2)]:
  end=np.array([y,z]);a=np.array(at(5.82,60))
  q=blade((-16.90,-16.61),a,end,.46)
  H=hits(q,m);S=hits(linear_sweep(q,8.1),m)
  bridge=blade((-15.979,-15.45),p,end,.56);wheel=cyl((-16.85,-15.5),.67,*end)+bridge
  print([y,z], 'park blade',list(H),'sweep',list(S),'dog extension',list(hits(wheel,m)),flush=True)
if __name__=='__main__':main()
