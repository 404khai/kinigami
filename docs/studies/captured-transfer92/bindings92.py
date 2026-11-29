"""Check measured nominal sensing and transmission stations; no sensor or structural qualification."""
from survey92 import *
def main():
 b=book();Q=lambda n:b[n][0];meas=[]
 for i,(r,az) in enumerate([(12.2,206.),(12.2,208.8125),(12.34,229.),(12.34,233.5)]):
  a=Q('nut scale pickup '+str(i));y,z=yz(r,az);x0=bb(a)[0];ray=cyl((-17.8499,x0),.0125,y,z)
  close=[(n,(v^ray).volume()) for n,(v,g,*_) in b.items() if n not in ['nut angular scale','nut scale pickup '+str(i)] and cand(bb(v),bb(ray)) and (v^ray).volume()>1e-8]
  meas.append(dict(clock=az,radius_mm=r,head_OD=bb(a)[4]-bb(a)[1],gap=Q('nut angular scale').min_gap(a,.30),axial_optical_probe_mm=.025,obstructions_at_zero=close))
 group={}
 for name,g,t,sg,cl in [('primary','spin',14.65,1,93),('pilot','stop',14.18,-1,75)]:
  ctr=yz(13.50,cl)-(0 if g=='spin' else yz(.410,cl+90))
  pr=[yz(SCENTER[1],SCLOCK)+yz(t+sg*z,SCLOCK+90) for z in [.90,1.00]]
  def a(n):return bb(Q(n)).tolist()
  # Distal and proximal pad flanks at front guide station.
  collar=a(g+' thrust collar');front_edges=[SCENTER[0]-5.44+.40-.22,SCENTER[0]-5.44+.40+.22]
  row=dict(clock=cl,pressure_band=pr,pressure_lever_including_0p06=max(np.linalg.norm(pt-ctr) for pt in pr)+.06,actual_front_pad_edges_x=front_edges,actual_collar_x=[collar[0],collar[3]],nominal_overhang_outer_minus_inner_mm=collar[3]-front_edges[0],plus_0p025_axial_float_mm=collar[3]+.025-front_edges[0],gap_to_fork=Q(g+' thrust collar').min_gap(Q(g+' return fork'),.10),near_far=[])
  for th,det in [(0,'near' if g=='spin' else 'far'),(176,'far'),(59,'near')]:
   p=pose(b,'LOCK',0,0,selector=th);row['near_far'].append(dict(selector_deg=th,detector=det,gap_mm=p[name+' seat indication flag'].min_gap(p[name+' '+det+' pickup'],3.)))
  row['pressure_band']=[v.tolist() for v in pr];group[name]=row
 guides=[(n,bb(q)[[0,3]].tolist()) for n,(q,g,*_) in b.items() if n.startswith('eject bush')]
 out=dict(label='exploratory',four_heads=meas,pin_depth=group,guide_lands=guides,guide_rod_swept_tip_range_x=[-25.53+8.1,-.73],limits='Body geometry only; zero-pose optical path is not calibrated resolution, distal tip metrology, co-movement, lens/illumination/relay wiring, mounting stiffness, side force, power-off capture or duty. No self-stress, preload or elastic error bounded.')
 dump('bindings92.json',out)
if __name__=='__main__':main()
