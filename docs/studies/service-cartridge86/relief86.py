"""Local comparator on identical Take 86 data, not a physical trajectory."""
from survey86 import *
def main():
 out={}
 for taper in [False,True]:
  b=Book();local(b,taper=taper);d=phase('PARK',0);rows=[]
  for az,travel,theta in [(0.,1.75,8.),(degrees(atan2(2.90,4.25)),.90,7.),(degrees(atan2(2.90,4.25)),1.75,8.)]:
   azr=radians(az);v=radians(theta);Q=np.array([[1,0,0],[0,cos(azr),-sin(azr)],[0,sin(azr),cos(azr)]])
   R=Q@np.array([[cos(v),sin(v),0],[-sin(v),cos(v),0],[0,0,1]])@Q.T
   C=np.array([travel+.70+6.32*tan(v),0,0]);tail=b['guest tri-flat pin'][0].transform(np.column_stack((R,C-.70*R[:,0])))
   checks={}
   for n in ['rail-free cage','pilot','V plate','slotted sleeve and skirt','roller 0','roller 120','roller 240']:
    solid=b[n][0].translate(d[b[n][1]]);checks[n]=dict(min_gap_mm=tail.min_gap(solid,.81),positive_common_volume_mm3=max(0.,(tail^solid).volume()))
   rows.append(dict(azimuth_deg=az,tilt_deg=theta,after_takeup_mm=travel,head_against=checks))
  out['installed tapered and relieved' if taper else 'plain six flats']=rows
 dump('relief86.json',dict(label='exploratory',variant_rows=out,source='Take 85 rocking transform about an ideal rim. These are three finite-solid comparison poses, not an angular sweep of the complete Kin. Slot ligament, loaded three-contact path, pilot and wear remain open.'))
if __name__=='__main__':main()
