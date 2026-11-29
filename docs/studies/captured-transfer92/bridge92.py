"""Continuous selector, moving yoke and own yaw clearance on finite material."""
from servicepath92 import sweep
from survey92 import *
def main():
 b=book();rows=[];yoke=b['draw wrap yoke'][0];Y=sweep(yoke,[1.29,0,0]);cam=['stop closed cam','draw closed cam','sleeve closed cam'];yawlist=[k for k in b if k.startswith('yaw 114T sector')]
 def rotor(q):
  v=mesh(loc(q,-SCLOCK).translate(-SCENTER));return loc(zpin(0,0,(v[:,2].min(),v[:,2].max()),max(np.linalg.norm(v[:,:2],axis=1))/cos(pi/N)).translate(SCENTER),SCLOCK)
 for n in cam+[k for k in b if k.startswith(('selector ring case','selector 0615/06-1')) or any(s in k for s in ['return fork','cam follower guide','slider shoe'])]:
  f,g,_,_=b[n];f=rotor(f) if n in cam else sweep(f,[2.62,0,0]) if g in ['dpin','spin','stop'] else f
  for k in yawlist:
   q=b[k][0];R=max(np.linalg.norm((mesh(q)-PIV)[:,:2],axis=1));lower=1e4;cells=0;bad=[]
   def test(l,u,dep):
    nonlocal lower,cells
    if bad:return
    a=(l+u)/2;d=2*R*sin(radians((u-l)/4));m=q.translate(-PIV).rotate([0,0,a]).translate(PIV);gap=f.min_gap(m,d+.50)
    if gap>d+.15001 or dep>=12 and gap>d:
     lower=min(lower,gap-d);cells+=1;return
    vol=(f^m).volume()
    if vol>1e-7 or dep>=12:bad.append([l,u,vol,gap]);return
    test(l,a,dep+1);test(a,u,dep+1)
   test(-15.,15.,0);rows.append(dict(stock=n,sector=k,gap_mm=None if bad else lower,cells=cells,enclosure_unresolved=bad))
 B=sweep(b['stop return fork'][0],[2.62,0,0])
 out=dict(label='exploratory',cam_sectors=rows,bridge_to_case_mm=B.min_gap(b['selector ring case'][0],2.),bridge_to_motor_mm=B.min_gap(b['selector 0615/06-1'][0],2.),yoke_full_draw_gap_mm={n:Y.min_gap(b[n][0],2.) for n in ['clamshell 0','clamshell 1','cell cassette','draw train teeth 0']},stroke=[-73.,176.],note='Filled circumscribed rotating disks include all selector angles. Exact Minkowski translation of triangular solid boundary for draw and follower strokes, independent of yaw. Interval midpoint gap minus full yaw chord (positive results are lower bounds). An unresolved swept envelope need not represent a physical overlap.')
 dump('bridge92.json',out)
if __name__=='__main__':main()
