"""Candidate stationary mounting comb and actual-pin readout brackets."""
from survey90 import *
def candidates(b):
 def pt(az,r):return [-16.64,*yz(r,az)]
 def st(u,v,r=.12):return strut(u,v,r)
 A=[206.,208.8125,229.,233.50];R=[12.20,12.20,12.34,12.34];arc=[204.,*A[:2],214.,219.,224.,*A[2:],235.]
 q=union(st(pt(a,12.92),pt(z,12.92),.15) for a,z in zip(arc,arc[1:]))
 for a,r in zip(A,R):q+=st(pt(a,r+.274),pt(a,12.92),.095)
 for a in [204.,214.]:q+=st(pt(a,12.92),pt(a,13.89/cos(radians(a-CELL))),.17)
 for i in range(4):
  y,z=yz(R[i],A[i]);q-=cyl((-17,-16),.246,y,z)
 yield 'scale stationary mounting comb',q
 for n,clk,root in [('primary',93,1.68),('pilot',75,1.37)]:
  yc=yz(13.5,clk)-(yz(.41,clk+90) if n=='pilot' else 0);d=yz(1,clk+90);v=yc+1.55*d
  a=np.r_[-16.16,yc+root*d];w=np.r_[-16.0,v+.27*d];z=np.r_[-13.27,v+.27*d]
  q=st(a,w,.10)+st(w,z,.13)
  for x in [-15.88,-13.26]:
   q+=st([x,*(v+.27*d)],[x,*(v+.186*d)],.095)
   q+=ring((x-.095,x+.095),.171,.213,*v)-cyl((x-.1,x+.1),.175,*(v-.11*d))
  for x in [-15.88,-13.26]:q-=cyl((x-.18,x+.18),.171,*v)
  yield n+' readhead rail',q
def main():
 b=book();m=pose(b,'LOCK',0,0);q=dict(candidates(b))
 for n,v in q.items():
  print(n,'pieces',len(v.decompose()),contacts({n:v},m),flush=True)
  print('full translated',[(k,round((v^z).volume(),4)) for k,(f,g,*_) in b.items() if g in ['dpin','stop','spin','draw'] and cand(bb(v),bb(z:=(f+f.translate([1.29 if g=='draw' else 2.62,0,0])).hull())) and (v^z).volume()>1e-7],flush=True)
if __name__=='__main__':main()
