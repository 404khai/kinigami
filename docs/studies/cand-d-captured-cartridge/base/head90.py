"""Take 83 interface in local x/radial/tangential coordinates; all dimensions mm."""
from head82 import *
from manifold3d import CrossSection
import head82
from scipy.optimize import brentq
PITCH=42.72; VP84=EP; U0=-3.93; G0=4.93066017178; G1=7.04
PIV=np.array([-30.,3.05,0])
def law(lo=0.):
 # Offset points are normal offsets of center path, NOT vertical clearance.
 a=pi/4; X=U0; Y=G0; out=[(-32,Y+lo),(X,Y+lo)]
 for b in np.linspace(0,a,65)[1:]:
  out.append((X+(4.50-lo)*sin(b),Y+4.50-(4.50-lo)*cos(b)))
 X+=4.50*sin(a);Y+=4.50*(1-cos(a));d=G1-G0-5.40*(1-cos(a))
 X+=d;Y+=d;out.append((X-lo*sin(a),Y+lo*cos(a)))
 for b in np.linspace(a,0,65)[1:]:
  out.append((X+0.90*sin(a)-(.90+lo)*sin(b),Y-.90*cos(a)+(.90+lo)*cos(b)))
 out.append((4,G1+lo));return np.array(out)
def shape(poly,t):
 p=np.asarray(poly)
 if np.sum(p[:,0]*np.roll(p[:,1],-1)-p[:,1]*np.roll(p[:,0],-1))<0:p=p[::-1]
 return CrossSection([p]).extrude(t[1]-t[0]).translate([0,0,t[0]])
def subprofile(off,t,base):return shape([*law(off),(4,base),(-32,base)],t)
def zpin(x,y,t,r):return M.cylinder(t[1]-t[0],r,r,N).translate([x,y,t[0]])
def crownroller():
 t=np.linspace(-1.5,1.5,129);rr=1.5+.00014*np.log(1-(t/1.501)**2)-np.maximum(abs(t)-1.36,0)**2/12
 return CrossSection([[(0,-1.5),*zip(rr,t),(0,1.5)]]).revolve(N)
def trim(z,mask):return z^mask
def local(b,taper=True):
 put=b.put;put('barrel',ring((-16.10,-.02),9.70,10.90),'fixed','7075')
 for i,x in enumerate([(-14.9,-13.7),(-7.45,-6.25)]):put('sleeve band '+str(i),ring(x,9.65,9.70),'fixed','bronze')
 face=ring((-2.21,0),6.37,9.74)
 for a in PH:face-=loc(box((-2.4,.2),(2.6,10.1),(-4.46,4.46)),a)
 for a in VP84:
  v=box((-4,.2),(6.38,10.06),(-2.70,2.70))
  for s in (-1,1):v=v.trim_by_plane((cos(radians(65)),0,s*sin(radians(65))),-1.50)
  face-=loc(v,a)
 put('V plate',face);put('pilot',ring((-2,0),5.10,5.34))
 # Front sector ground and 3 disconnected seat islands have bolted barrel backing.
 cylout=cyl((-15.15,1.48),9.60);core=cylout-cyl((-15.3,1.55),6.33)
 nose=union(loc(box((-2.31,1.49),(3.25,10),(-4.25,4.25)),a) for a in PH)
 body=core^(nose+box((-15.16,-2.30),(-11,11),(-11,11)))
 cutter=subprofile(1.5,(-1.4801,1.4801),0)
 for a in PH:
  body-=loc(cutter,a)
  for side in [-1,1]:
   def T(i,j):return sorted([side*i,side*j])
   # Only beside (not inside) the working roller generator.
   body-=loc(box((-6.20,1.51),(7.99,8.66),T(1.48,1.78)),a)
   body-=loc(box((-6.20,1.51),(1,8.05),T(1.48,4.40)),a)
   pr=law(-.56);xs=np.unique(np.r_[[-5.65,1.26],pr[(pr[:,0]>-5.65)&(pr[:,0]<1.26),0]])
   ys=np.interp(xs,pr[:,0],pr[:,1])
   blade=shape(list(zip(xs,ys))+list(zip(xs[::-1],np.maximum(3.80,ys-.48)[::-1])),T(3.48,3.72))
   bridge=box((1.255,1.48),(G1-.56-.48,9.6),T(3.48,3.72))^cylout
   body+=loc(blade+bridge,a)
 for a in EP:body-=cyl((-16,1.1),.80,*at(5.82,a))
 # Sleeve tail skirt engages ring nut: pitch cylinder & two 60° flank reserves.
 skirt=ring((-22.65,-14.98),7.53,8.99)
 body-=cyl((-15.33,-11.53),7.55)
 body-=cyl((-15.34,-9.05),1.63,-4.95,2.23)
 put('slotted sleeve and skirt',body+skirt,'sleeve','steel','thread')
 # Ground antirotation spline lies between working sectors; stops tangential sleeve rotation.
 for a in (30,150,270):
  groove=loc(box((-24.98,-10.4),(8.59,11),(-.43,.43)),a)
  n='slotted sleeve and skirt';m,g,mt,k=b[n];b[n]=(m-groove,g,mt,k)
  put('spline '+str(a),loc(box((-15.83,-15.45),(8.64,9.77),(-.39,.39)),a))
 cage=ring((-9.10,-8.45),1.24,6.24)
 for a in EP:cage-=cyl((-9.2,-8.4),.80,*at(5.82,a))
 for a in PH:
  for s in [-1,1]:
   cage-=loc(box((-9.2,-8.4),(3.52,7),sorted([s*3.40,s*3.86])),a)
   t=sorted([2.90*s,3.28*s])
   q=box((-5.145,-3.345),(4.25,7.84),t)
   sl=union(zpin(-4.245,r,(t[0]-.1,t[1]+.1),.525) for r in (4.89,7.10)).hull()
   # cheek support at inner corner extends to the aft crossplate.
   arm=box((-8.76,-4.97),(4.25,4.48),t)
   wall=box((-5.095,-3.395),(4.40,7.82),sorted([3.90*s,4.15*s]))
   cross=box((-5.185,-4.965),(7.72,7.91),sorted([3.13*s,4.04*s]))
   beam=(q-sl)+arm
   if taper:beam=beam.trim_by_plane((0,cos(radians(40)),s*sin(radians(40))),5.25)
   cage+=loc(beam+wall+cross,a)
  pin=zpin(-4.220,G0,(-3.84,3.84),.50)+crownroller().translate([-4.220,G0,0])
  put('roller '+str(a),loc(pin,a),'r'+str(a))
 put('rail-free cage',cage,'cage')
 for a in EP:
  y,z=at(5.82,a)
  if a==180:
   # Two distinct self-aligning guide reserves with a deep-relief through tube.
   for i,x in enumerate([(-1.94,-1.58),(-16.30,-15.94)]):
    mid=(x[0]+x[1])/2;ball=M.sphere(.638,64).translate([mid,y,z])^cyl(x,.65,y,z)
    put('eject bush '+str((a,i)),ball-cyl((x[0]-.02,x[1]+.02),.474,y,z),'fixed','bronze')
   tube=ring((-16.30,-1.50),.605,.72,y,z)
   for mid in [-1.76,-16.12]:tube-=M.sphere(.644,64).translate([mid,y,z])
   put('bush spine '+str(a),tube)
  elif a==60:
   # Only tangential pads on B touch in the guide idealization. The racetrack
   # leaves +/- .26 free radial motion, not an extra circular supporting bore.
   slot=union(cyl((-2.04,-1.48),.477,*(np.array([y,z])+sg*.26*np.array(at(1.,a)))) for sg in [-1,1]).hull()
   put('eject bush '+str((a,0)),ring((-1.94,-1.58),.471,.79,y,z)-slot,'fixed','bronze')
  put('cage reset abutment '+str(a),loc(box((-8.205,-7.83),(4.65,6.15),(-.50,.50)),a)-cyl((-8.26,-7.75),.742 if a==180 else .64,y,z))
  pb=loc(box((-1.58,-1.18),(5.8,7.27),(-.36,.36)),a)-cyl((-1.68,-1.1),.626,y,z)
  if a==60:pb-=slot
  put('bush bridge '+str(a),pb)
  put('pilot web '+str(a),loc(box((-1.45,-1.17),(5.25,6.95),(-.29,.29)),a+16))
  put('pushrod '+str(a),cyl((-25.53,-.73),.45,y,z),'eject')
 # Clearance pockets for floating inserts; stock around (not in) the socket
 # carries reactions. B is a fixed insert, not another supporting round bore.
 for n in ['V plate','pilot']:
  q,g,mt,k=b[n]
  y,z=at(5.82,180);q-=M.sphere(.741,64).translate([-1.76,y,z])
  y,z=at(5.82,60);q-=cyl((-1.96,-1.55),.795,y,z);b[n]=(q,g,mt,k)
 # Six rear OD scallops clear the discrete roller-generator blades. Keep
 # the front force face and working rod triangle continuous.
 ej=ring((-.85,.10),5.4,6.32)
 for a in PH:
  for side in [-1,1]:
   ej-=loc(box((-.88,-.38),(3.6,7.22),sorted([side*3.40,side*3.80])),a)
 put('annular ejector',ej,'eject')
 ec=(-4.95,2.23);q=ring((-25.70,-25.0),4.05,6.48)
 q+=cyl((-26.24,-24.46),1.94,*ec);q-=cyl((-26.34,-24.36),1.503,*ec)
 put('eject crosshead',q,'eject','bronze','thread')
 # Centered draw cartridge. Rear cage flange moves with cage; three compression
 # elements do not push the sleeve. Front disk follows a positive input shaft.
 collar=ring((-16.75,-16.16),1.24,3.72)
 for a in PH:collar+=cyl((-16.50,-8.85),.34,*at(3.64,a))
 collar-=cyl((-16.95,-8.42),2.00,-4.95,2.23)
 put('cage return bell',collar,'cage')
 disc=cyl((-11.53,-10.96),3.48)
 for a in PH:disc-=cyl((-11.60,-10.88),.425,*at(3.64,a))
 put('draw driver',disc+cyl((-34.52,-18.06),1.12)+cyl((-18.14,-11.42),.929),'draw')
 put('return shoulder',ring((-18.28,-17.795),1.08,1.78),'draw')
 for a in EP:put('series spring '+str(a),ring((-16.16,-11.53),.870,1.270,*at(2.27,a)),'coil','spring','reserve')
 head82.VP=VP84
 tail(b,'own','yaw',-PITCH);tail(b,'guest','guest')
 for n,xx in [('own tri-flat pin',-PITCH),('guest tri-flat pin',0)]:
  pin,g,m,k=b[n]
  for a in [c+u for c in PH for u in (-40,40)]:pin-=loc(box((xx-7.,xx+.9),(4.30,9.),(-8,8)),a)
  if taper:
   for a in [c+u for c in PH for u in (-40,40)]:
    # trim_by_plane keeps unit-normal dot p >= distance.
    normal=np.array([.15,-cos(radians(a)),-sin(radians(a))]);L=np.linalg.norm(normal)
    pin=pin.trim_by_plane(normal/L,(.15*xx-4.30-.15*5.60)/L)
  b[n]=(pin,g,m,k)
def phase(p,t):
 # c=0 at DRAW, .245 at reset; d=0 at DRAW, 1.29 at powered reset.
 c=.245;d=1.29;s=e=0.
 if p=='DRAW':c*=1-t;d*=1-t
 if p=='UNLOCK':c*=min(1,3*t);d*=min(1,3*t);s=-4.60*max(0,(3*t-1)/2)
 if p in ('PARK','EJECT'):s=-4.60;e=8.10*t if p=='EJECT' else 0
 l=law();r=np.interp(-4.220+c*(.220/.245)-s,l[:,0],l[:,1]);dr=r-G0
 v={'fixed':[0,0,0],'yaw':[0,0,0],'sleeve':[s,0,0],'draw':[d,0,0],'cage':[c,0,0],'eject':[e,0,0],'guest':[max(0,e-.60),0,0],'coil':[c,0,0]}
 for a in PH:v['r'+str(a)]=[c*(.220/.245),*at(dr,a)]
 return v
