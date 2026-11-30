"""A connected key on the ejector rod, finite slot in the existing catch, and controls."""
from lib98 import *
def change(b,n,q):b[n]=(q,*b[n][1:])
def stock(b,modified_boss=False):
 p=ik.pivot[1:];end=p+[-.47,0];rod=np.array(at(5.82,60))
 def keybox(x,a,t):return box(x,(end[0]-a,end[0]+a),(end[1]-t,end[1]+t))
 tooth=keybox((-16.89,-15.62),.10,.095)
 arm=blade((-15.78,-15.49),rod,end,.32)
 key=M((tooth+arm).to_mesh64())
 # Piece bears on the clock-60 ejector rod, which terminates in the crosshead.
 # Union in the model; do not assign attachment strength from this construction.
 q=b['pushrod 60'][0]
 # partition merged into rod
 change(b,'pushrod 60',M((q+key).to_mesh64()))
 # Retain the inert Take 94 lug to keep the baseline mass and service partition.
 # New front head is attached to the original journal. Flank normals have
 # zero axial component, including at vanishing friction.
 wheel=(cyl((-16.08,-15.946),.66,*p)^box((-16.09,-15.94),(p[0]-.68,p[0]+.12),(p[1]-.19,p[1]+.19)))-keybox((-17,-15.4),.120,.110)
 olddog=b['transfer rotary catch'][0];change(b,'transfer rotary catch',M((olddog+wheel).to_mesh64()))
 # Local motion windows. Respect each body's own displacement, including
 # independent sleeve retraction. Keep the exact negative controls separately.
 cutter=blade((-15.827,-15.443),rod,end,.416)
 cuts=[]
 n='transfer guide block';q=b[n][0];cut=cyl((-16.10,-15.925),.685,*p);z=q-cut;cuts.append([n,q.volume()-z.volume(),len(z.decompose())]);change(b,n,z)
 for n in ['barrel','barrel mortise insert','slotted sleeve and skirt','sleeve band 0','sleeve band 1']:
  q=b[n][0];dx=12.70 if b[n][1]=='sleeve' else 8.1
  cut=union([cutter,sx(cutter,dx)]).hull()
  z=q-cut;cuts.append([n,q.volume()-z.volume(),len(z.decompose())]);change(b,n,z)
 # Optional compatibility-changing comparison, not an alteration to Take 94 guests.
 if modified_boss:
  for n,off in [('guest eject boss',0.),('own eject boss',-PITCH)]:
   q=b[n][0];change(b,n,q-ring((off+.68,off+1.39),5.22,6.40))
 return key,tooth,wheel,cuts
