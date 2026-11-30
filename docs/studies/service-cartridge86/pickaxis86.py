from survey86 import *
from scipy.spatial import cKDTree
b=book();q=pose(b,'PARK',0,0)
obs={k:m for k,m in q.items() if not k.startswith(('eject ','clamshell','pcb cassette','cell cassette')) and b[k][1]!='yaw'}
for a in np.arange(-15,16,3):
 for n,m in pose(b,'PARK',0,a).items():
  if b[n][1]=='yaw':obs[n+str(a)]=m
obs=[(bb(m),m.rotate([0,-90,0])) for m in obs.values()]
angles=np.arange(65,171,1.);mangs=np.arange(-30,235,2.);z=np.array(list(product(angles,mangs)));F=-34.45
p=EC+np.stack([np.cos(np.deg2rad(z[:,0])),np.sin(np.deg2rad(z[:,0]))],1)*8.64
mot=p+np.stack([np.cos(np.deg2rad(z[:,1])),np.sin(np.deg2rad(z[:,1]))],1)*8.28
score=np.full(len(z),100.)
for x in np.arange(-38.72,-.7,.30):
 pts=[]
 for bd,q in obs:
  if bd[0]<x<bd[3]:
   for poly in q.slice(x).to_polygons():
    for a,c in zip(poly,np.roll(poly,1,axis=0)):
     ds=c-a;ns=max(1,ceil(np.linalg.norm(ds)/.36));pts.extend((a+np.arange(ns)[:,None]/ns*ds)[:,[1,0]]*np.array([1,-1]))
 tree=cKDTree(pts) if pts else None
 for centers,r in [(p,4.32 if F-1.23<=x<=F-.13 else 5.04 if -32.80<=x<=-31.35 else 2.38 if F-4.16<=x<=F-1.51 or -30.69<=x<=-29.49 else .75 if x< -29.45 else 0),(mot,4.44 if F-1.23<=x<=F-.13 else 2.38 if F-4.16<=x<=F-1.51 else 3.4 if F+.28<=x<=F+1.38 or F+28.05<=x<=F+29.15 else 3. if F<=x<=F+32.8 else .83 if x>F+32.8 else .75)]:
  if r and tree:
   score=np.minimum(score,tree.query(centers)[0]-r)
   score=np.minimum(score,29.82-np.hypot(x+20.97,np.linalg.norm(centers,axis=1)+r))
print([(z[i].tolist(),score[i]) for i in np.argsort(-score)[:14]])
