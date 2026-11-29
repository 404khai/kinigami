"""Optional deterministic cross-section search for finite transverse reducer axes."""
from survey86 import *
from scipy.spatial.distance import cdist
def main():
 b=book();m=pose(b,'LOCK',0,0)
 # Sample cross-sections of installed obstacles, pad the tested candidate radii. Rank for exact checking.
 avoid={k:v for k,v in m.items() if not (k.startswith(('eject ','clamshell','pcb cassette','cell cassette','draw wrap','sleeve index pin')) or 'reserve' in k)}
 for a in np.arange(-15,16,3):
  for k,q in pose(b,'LOCK',0,a).items():
   if b[k][1]=='yaw':avoid[k+str(a)]=q
 def disks(x):
  z=[]
  for k,v in avoid.items():
   if not bb(v)[0]-.001<x<bb(v)[3]+.001:continue
   cs=v.rotate([0,-90,0]).slice(-x) if False else v.rotate([0,-90,0]).slice(x)
   for ring in cs.to_polygons():
    for i in range(len(ring)):
     e=ring[(i+1)%len(ring)]-ring[i];nn=max(1,int(ceil(np.linalg.norm(e)/.4)))
     z.extend((ring[i]+np.arange(nn)[:,None]/nn*e)[:,[1,0]]*np.array([1,-1]))
  return np.array(z)
 from scipy.spatial import cKDTree
 xx=np.arange(-39.0,1,.60);trees=[cKDTree(v) if len(v:=disks(x)) else None for x in xx]
 rows=[]
 for theta in np.arange(78,156,1.0):
  p=EC+yz(9.60,theta)
  for ang in np.arange(30,183,2):
   c=p+yz(.12*(30+16),ang);ds=[]
   for x,tr in zip(xx,trees):
    if not tr:continue
    for center,rad in [(p, 3.84 if -37.25<x<-35.8 else 4.8 if -32.1<x<-30.8 else 2.38 if -38.57<x<-29.4 else 0),
                       (c,3.4 if -34.15<x<-32.85 or -6.5<x<-5.2 else 3. if -34.45<x<-1.65 else 2.38 if -38.57<x<-34.45 else .83 if -1.65<x<-.74 else 0)]:
     if not rad:continue
     if x< -38.5:continue
     ds.append(tr.query(center)[0]-rad)
     ds.append(29.76-sqrt((x+20.99)**2+(np.linalg.norm(center)+rad)**2))
   rows.append((min(ds),sum(min(0,z) for z in ds),theta,ang))
 rows.sort(reverse=True);print(rows[:10]);dump('eject-search86.json',dict(label='exploratory',legacy_candidate_axis_ranking=[list(map(float,r)) for r in rows[:100]],note='Intermediate reducer concept. Sampled unsigned distances to section boundaries, not signed clearances or a certificate. Not used to set final geometry.'))
if __name__=='__main__':main()
