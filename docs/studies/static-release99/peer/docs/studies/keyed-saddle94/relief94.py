"""Local comparator on identical Take 86 data, not a physical trajectory."""
from survey94 import *
def main():
 out={};b=book();raw=Book();original_local(raw,False);d=phase('PARK',0)
 for taper in [False,True]:
  rows=[];static=(b if taper else raw)['guest tri-flat pin'][0]
  for az,travel,theta in [(0.,1.75,8.),(degrees(atan2(2.90,4.25)),.90,7.),(degrees(atan2(2.90,4.25)),1.75,8.)]:
   azr=radians(az);v=radians(theta);Q=np.array([[1,0,0],[0,cos(azr),-sin(azr)],[0,sin(azr),cos(azr)]])
   R=Q@np.array([[cos(v),sin(v),0],[-sin(v),cos(v),0],[0,0,1]])@Q.T
   C=np.array([travel+.70+6.32*tan(v),0,0]);tail=static.transform(np.column_stack((R,C-.70*R[:,0])))
   checks={}
   for n in ['rail-free cage','pilot','V plate','slotted sleeve and skirt','roller 0','roller 120','roller 240']:
    solid=b[n][0].translate(d[b[n][1]])
    # Use equivalent coordinates in the unrotated guest frame for the
    # non-axis-aligned sleeve/guest Boolean and proximity calls.
    dx=C-.70*R[:,0];back=np.column_stack((R.T,-R.T@dx))
    other=solid.transform(back)
    if n=='slotted sleeve and skirt':
     # Some nearly tangent facets crash the legacy proximity routine. Each
     # sleeve triangle outside a supporting plane of the convex guest hull
     # has at least that much clearance from every guest point. The guest
     # has points ahead of all sleeve stock, ruling out its containment.
     v=mesh(tail);assert v[:,0].max()>bb(solid)[3]
     eq=np.unique(ConvexHull(v).equations,axis=0);m=solid.to_mesh64()
     verts=np.asarray(m.vert_properties)[:,:3];tris=np.asarray(m.tri_verts)
     lower=.81
     for start in range(0,len(tris),128):
      t=verts[tris[start:start+128]];sep=(t@eq[:,:3].T+eq[:,3]).min(axis=1).max(axis=1)
      lower=min(lower,float(min(sep))-1e-8)
     checks[n]=dict(support_plane_lower_mm=lower if lower>0 else None,unresolved=lower<=0);continue
    vol=max(0.,(other^static).volume())
    checks[n]=dict(min_gap_mm=0. if vol>1e-12 else other.min_gap(static,.81),positive_common_volume_mm3=vol)
   rows.append(dict(azimuth_deg=az,tilt_deg=theta,after_takeup_mm=travel,head_against=checks))
  out['installed tapered and relieved' if taper else 'plain guest flats, same rebuilt cage']=rows
 dump('relief94.json',dict(label='exploratory',variant_rows=out,source='Take 85 rocking transform about an ideal rim. These are three finite-solid comparison poses, not an angular sweep of the complete Kin. Slot ligament, loaded three-contact path, pilot and wear remain open.'))
if __name__=='__main__':main()
