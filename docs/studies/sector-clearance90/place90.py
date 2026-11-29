"""Screen axial translations of stack and guides against yaw web. Exploratory search only."""
from survey90 import *
def main():
 b=book();n='stop closed cam';a=CAMANG-43.;C=np.array([-12.55,14.12,0.]);m=pose(b,'LOCK',0,0)
 def shell(n):
  q=b[n][0];v=mesh(loc(q,-a).translate(-C));r=max(np.linalg.norm(v[:,:2],axis=1))/cos(pi/N)
  return loc(zpin(0,0,(min(v[:,2]),max(v[:,2])),r).translate(C),a)
 names=[k for k in b if 'yaw 114T sector' in k];yaws={k:[] for k in names}
 for ang in range(-15,16,5):
  for k in names:yaws[k].append(b[k][0].translate(-PIV).rotate([0,0,ang]).translate(PIV))
 parts=['stop closed cam','sleeve closed cam','draw closed cam','selector ring case','selector 0615/06-1','stop slider shoe','stop cam follower guide 1','spin slider shoe','dpin slider shoe']
 for d in np.arange(1.,7.01,.5):
  row=[]
  for n in parts:
   q=(shell(n) if 'closed cam' in n else b[n][0]).translate([d,0,0])
   gap=min(q.min_gap(v,.5) for k in names for v in yaws[k])
   row.append(round(gap,3))
  print('dx',d,row)
 for n in ['clamshell 0','cell cassette','draw runner way 0','draw input stop 0','draw M3 screw']:
  o=m[n];p=b['draw wrap yoke'][0]
  for t in [0,1.29]:
   s=p.translate([t,0,0])^o
   if s.volume()>.00001:print('yoke',t,n,s.volume(),np.round(bb(s),2))
if __name__=='__main__':main()
