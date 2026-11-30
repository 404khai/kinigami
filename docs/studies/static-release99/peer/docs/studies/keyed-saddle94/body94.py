"""Concentric ring-nut, screw cartridges, pinned power-off selector, split enclosure."""
from head94 import *
import interlock94 as ik
import drive82 as old
from scipy.spatial import ConvexHull
SANG=91.55; DANG=246.; EANG=156.; CAMANG=57.; CELL=196.; PCB=303.8; GAMMA=148.
ECLK=125.85; EFACE=-34.45; SCLK=63.
MOTANG=90.;SCLOCK=30.0;SCENTER=np.array([-11.14,14.12,0.]);PRIMARY=CAMANG+36
SCREW_TEETH=50
EC=np.array([-4.95,2.23])
def yz(r,a):return np.asarray(at(r,a))
def shaft(b,n,x,r,yz0,gr='fixed'):b.put(n,cyl(x,r,*yz0),gr)
def sleeve_drive(b,slot_end=.218):
 put=b.put;bear=(-25.4,-20.4)
 put('cross roller CRBT205A',ring(bear,10.001,15.5),'fixed','bearing','envelope')
 sec=yz(13.5,CAMANG+18)-yz(.410,CAMANG+108)
 # Removable aft keeper; stepped shell stays fixed. Front shoulder accepts outer race.
 h=ring((-25.40,-19.99),15.67,16.09)+ring((-20.40,-19.99),13.55,15.81)
 for p in [yz(13.50,PRIMARY),sec]:h-=cyl((-20.45,-19.80),1.83,*p)
 put('cross roller front seat',h,'fixed','7075')
 put('cross roller removable rear cap',ring((-25.90,-25.40),13.55,16.10),'fixed','7075')
 put('cross roller split shim',ring((-25.40,-20.40),15.501,15.665),'fixed','bronze')
 nut=ring((-25.72,-17.90),9.65,9.965)
 nut+=ring((-20.40,-19.89),9.82,11.45)
 put('removable nut journal keeper',ring((-25.78,-25.40),9.965,11.45),'nut')
 flange=ring((-19.90,-17.90),9.82,14.925)
 for a in np.arange(20)*18+CAMANG:flange-=union(cyl((-20.0,-17.8),1.,*(yz(13.50,a)+yz(t,a+90))) for t in [-.16,slot_end]).hull()
 # Rotating hub carries the unchanged index flange/teeth and both journal
 # shoulders. Separately serviceable M18 threaded nut is monolithic; no
 # splitting the female thread or extracting the outer race.
 ins=ring((-22.85,-20.03),8.74,9.37)
 hub=nut+flange
 for az in [45,165,285]:
  key=loc(box((-22.80,-20.37),(9.33,9.80),(-.38,.38)),az)
  ins+=key
  hub-=loc(box((-22.88,-17.83),(9.30,9.85),(-.43,.43)),az)
 put('indexed journal hub',hub,'nut')
 put('rotating hollow nut',ins,'nut','steel','thread')
 # Rear shoulder bears against insert rear face; service keeper lugs on
 # three independent tabs release forward once sleeve/head have been removed.
 put('nut insert rear shoulder',ring((-23.15,-22.87),9.25,9.68),'nut')
 for i,az in enumerate([100,220,340]):
  # Captive T-shaped axial key and nose-accessible driver socket. Releasing
  # the head first leaves room to withdraw the threaded nut on its own.
  cp=yz(11.50,az);cl=loc(box((-20.02,-19.83),(9.09,11.50),(-.24,.24)),az)
  head=cyl((-20.02,-17.82),.55,*cp)
  slot=cyl((-18.37,-17.70),.31,*cp)
  # Hexagonal drive; a circular through hole would transmit no torque.
  slot=M.cylinder(.64,.34,.34,6).rotate([0,90,0]).translate([-18.37,*cp])
  clip=cl+head-slot
  # 90 degree swept recess for tongue; its round hub locates the rotating keeper.
  corners=mesh(cl)-[-20.,*cp];rad=max(np.linalg.norm(corners[:,1:],axis=1))
  cut=cyl((-20.045,-19.80),rad+.035,*cp)+cyl((-20.05,-17.78),.577,*cp)
  hh,g,mt,k=b['indexed journal hub'];b['indexed journal hub']=(hh-cut,g,mt,k)
  put('nut service clip '+str(i),clip,'nut')
  # Shaft step mechanically captures each tongue in its blind pocket.
  put('nut clip rear boss '+str(i),cyl((-20.13,-20.02),.45,*cp),'nut')
 put('102T teeth',ring((-19.90,-17.90),14.925,15.6),'nut','steel','teeth')
 # Remote motor, clearance tang in separately bearing-supported shaft, 1:1 rear transfer.
 relay=yz(17.40,SANG);mot=relay+yz(5.76,SANG+SCLK)
 motor(b,'sleeve',mot,-35.65)
 gears(b,'sleeve transfer',(-38.39,-37.04),[(mot,24,.24,.751),(relay,24,.24,.751)])
 shaft(b,'sleeve relay axle',(-39.84,-16.48),.749,relay)
 for i,x in enumerate([(-39.82,-38.62),(-36.90,-35.70),(-17.70,-16.50)]):bearing(b,'relay L415 '+str(i),x,relay,.751,2.0)
 gears(b,'sleeve reduction',(-19.90,-17.90),[(relay,14,.30,.751)])
 pin=yz(13.50,PRIMARY)
 for i,x in enumerate([(-20.35,-19.95),(-17.65,-16.05)]):
  bearing(b,'sleeve lock bushing '+str(i),x,pin,.825,1.40,1.80)
  if i==1:
   n='sleeve lock bushing 1 seat';q,g,mt,k=b[n];b[n]=(q-cyl((-17.74,-16.46),2.43,*relay),g,mt,k)
  if i==0:
   n='sleeve lock bushing 0 seat';q,g,mt,k=b[n]
   b[n]=(q-cyl((-20.23,-19.90),12.082),g,mt,k)
 for i,x in enumerate([(-20.35,-19.95),(-17.65,-16.05)]):
  bearing(b,'stop bushing '+str(i),x,sec,.772,1.12,1.36 if i==0 else 1.48)
 shaft(b,'stop pilot',(-20.32,-14.62),.75,sec,'stop')
 shaft(b,'sleeve index pin',(-20.32,-14.62),.80,pin,'spin')
 # Direct-reading fiducial ring and two independent fiber spots: no inference from motor angle.
 # Painted/etched encoder marks are surface features; annulus reserves their backing.
 scale=ring((-17.90,-17.85),11.15,12.46)
 for az in [100,220,340]:scale-=cyl((-17.94,-17.79),.58,*yz(11.50,az))
 put('nut angular scale',scale,'nut')
 for i,(r,az) in enumerate([(12.20,206.),(12.20,208.8125),(12.34,229.),(12.34,233.50)]):
  spot=yz(r,az);shaft(b,'nut scale pickup '+str(i),(-17.65,-16.35),.244,spot)
  # Reserve independent ferrule seats behind the head (fiber axially toward scale).
  put('scale ferrule seat '+str(i),ring((-16.88,-16.37),.245,.284,*spot),'fixed','7075')
 # Two directly observed end flags on the primary and secondary pilots.
 # Leave an insulating air line between pickup and flag at both extremes.
 for i,(name,gr,clk,yc) in enumerate([('primary','spin',PRIMARY,yz(13.50,PRIMARY)),('pilot','stop',75.,sec)]):
  # Separate fibers share no moving drive reference; optical line of sight
  # across the flag-tip gap, actual optics/wiring not resolved.
  d=yz(1.,clk+90);e=yz(1.,clk)
  v=yc+1.05*d
  f=cyl((-15.98,-15.78),.92,*yc)+union(cyl((-15.98,-15.78),.25,*u) for u in (yc,v)).hull()
  put(name+' seat indication flag',f,gr)
  for tag,travel in [('near',0.),('far',2.62)]:
   c=v+.50*d
   put(name+' '+tag+' pickup',cyl((-15.99+travel,-15.77+travel),.17,*c))
 # End flag attached to the actual pilot; hard back-face seat at full insertion.
 flag=loc(box((-16.02,-15.82),(13.90,15.31),(-.74,-.10)),75)
 f,gr,mat,kind=b['pilot seat indication flag'];b['pilot seat indication flag']=(f+flag+cyl((-16.02,-15.82),.95,*sec),gr,mat,kind)
 put('stop depth datum',loc(box((-16.28,-16.02),(14.82,15.51),(-.78,-.05)),75),'fixed','7075')
 # Two transverse distal nose probes behind the indexed flange, in the
 # replaceable rear guide and static front seat (never in the catalog race).
 for name,ax,phi,bush in [('primary',pin,PRIMARY,'sleeve lock bushing 0'),('pilot',sec,75.,'stop bushing 0')]:
  def radial(lo,hi,r):return M.cylinder(hi-lo,r,r,64).rotate([-90,0,0]).translate([-20.225,lo,0]).rotate([phi,0,0]).translate([0,*ax])
  for n in [bush,bush+' seat','cross roller front seat']:
   q,g,mt,k=b[n];b[n]=(q-radial(.52,3.05,.141),g,mt,k);assert b[n][0].volume()>0.
  put(name+' distal tip probe',radial(1.03,2.66,.105),'fixed','electronics','reserve')
 # The two actual-pilot fiber reserves above replace the legacy single-point read head.

def bearing(b,n,x,p,ri,ro,h=None):
 b.put(n,ring(x,ri,ro,*p),'fixed','bearing','envelope')
 b.put(n+' seat',ring(x,ro,ro+.38 if h is None else h,*p),'fixed','7075')
def motor(b,n,p,face):
 b.put(n+' 0615/06-1',cyl((face,face+32.8),3,*p),'fixed','catalog','envelope')
 b.put(n+' wire',cyl((face+32.8,face+33.7),.83,*p),'fixed','wire','reserve')
 for i,u in enumerate([2.26 if n=="sleeve" else .28,28.05]):b.put(n+' motor band '+str(i),ring((face+u,face+u+1.1),3.01,3.40,*p),'fixed','7075')
 shaft(b,n+' gearhead axle',(face-4.18,face),.50,p)
 q=ring((face-4.20,face-.06),.535,.750,*p)
 q-=box((face-2.56,face-2.14),(p[0]-.8,p[0]+.8),(p[1]-.22,p[1]+.22))
 b.put(n+' floating torque tube',q)
 b.put(n+' coupling key',box((face-2.53,face-2.17),(p[0]-.72,p[0]+.72),(p[1]-.185,p[1]+.185)))
 for i,x in enumerate([(face-4.09,face-2.89),(face-1.26,face-.06)]):bearing(b,n+' pinion L415 '+str(i),x,p,.752,2.)
def gears(b,n,x,centers):
 for i,(p,t,m,bore) in enumerate(centers):
  root=t*m/2-(1.40 if n.startswith('eject') else 1.25)*m;ro=t*m/2+m
  b.put(n+' root '+str(i),ring(x,bore,root,*p))
  b.put(n+' teeth '+str(i),ring(x,root,ro,*p),'fixed','steel','teeth')
def screws(b):
 for tag,center,ang in [('eject',EC,EANG),('draw',yz(17.70,DANG),DANG)]:
  ej=tag=='eject';c=center;p=c+yz(9.60 if ej else 7.92,ang if ej else ang+89)
  mot=p
  mf=EFACE if ej else -35.60;gx=(mf-2.75,mf-1.39)
  if ej:
   p=c+yz(8.64,143.);mot=p+yz(8.28,MOTANG);gx=(mf-1.23,mf-.13)
  motor(b,tag,mot,mf)
  if ej:
   n='eject coupling key';q,g,mt,k=b[n];b[n]=(q^cyl((mf-2.55,mf-2.14),.675,*mot),g,mt,k)
   for j,z in enumerate([(-4.36,-3.16),(-2.21,-1.01)]):
    for suffix in ['', ' seat']:del b['eject pinion L415 '+str(j)+suffix]
    bearing(b,'eject pinion L415 '+str(j),(mf+z[0],mf+z[1]),mot,.752,2.)
   # Extend only the separately journalled tube into the aft support.
   q,g,mat,k=b['eject floating torque tube']
   b['eject floating torque tube']=(q+ring((mf-4.43,mf-4.13),.535,.750,*mot),g,mat,k)
   for i,(u,v,nu,nv,ni,sg,x) in enumerate([(p,mot,51,18,27,1,gx),(c,p,SCREW_TEETH,18,24,1,(-32.80,-31.35))]):
    vec=v-u;L=np.linalg.norm(vec);e=vec/L;R=.08*(nu+ni);S=.08*(nv+ni)
    t=(L*L+R*R-S*S)/(2*L);h=sqrt(R*R-t*t);w=u+t*e+sg*h*np.array([-e[1],e[0]])
    pre='eject '+('train' if not i else 'thrust mesh')
    gears(b,pre,x,[(u,nu,.16,3.125 if i else .815),(v,nv,.16,.815),(w,ni,.16,.542)])
    shaft(b,pre+' fixed idler pin',(x[0]-.32,x[1]+.32),.375,w)
    bw=.10*(x[1]-x[0])
    bearing_stock=ring(x,.391,.545,*w)-cyl((x[0]+bw,x[1]-bw),.419,*w)
    b.put(pre+' idler bush',bearing_stock,'fixed','bronze')
    for j,y in enumerate([x[0]-.32,x[1]+.07]):
     pad=ring((y,y+.25),.371,.83,*w)
     if not i and j==1:pad-=cyl((mf-.10,mf+1.20),3.08,*mot)
     b.put(pre+' idler pad '+str(j),pad,'fixed','7075')
   for n in ['eject thrust mesh fixed idler pin','eject thrust mesh idler pad 0']:
    q,g,mt,k=b[n];b[n]=(q.trim_by_plane([1,0,0],-33.06),g,mt,k)
   # Stagger first contact aft of relay wheel; twin idler rims on one
   # continuous hub and bronze bush. Motor pinion now straddled without moving can.
   w=None
   v=p-mot;e=-v/np.linalg.norm(v);R=.08*(51+27);S=.08*(18+27);L=8.28
   t=(L*L+R*R-S*S)/(2*L);w=p+t*e+sqrt(R*R-t*t)*np.array([-e[1],e[0]])
   xp=(-37.42,-36.82);xr=(-35.18,-34.58);oldrim=(-35.18,-34.58)
   for i,x in [(0,xr),(1,xp),(2,xr)]:
    for typ in ['root','teeth']:
     n='eject train '+typ+' '+str(i);q,g,mt,k=b[n];q=q^box(oldrim,(-50,50),(-50,50))
     q=q.translate([x[0]-oldrim[0],0,0]);b[n]=(q,g,mt,k)
     if i==2:b[n]=(q+q.translate([xp[0]-xr[0],0,0]),g,mt,k)
   n='eject train root 2';q,g,mt,k=b[n];b[n]=(q+ring((xp[0],xr[1]),.542,.92,*w),g,mt,k)
   n='eject train idler bush';q,g,mt,k=b[n];b[n]=(ring((xp[0],xr[1]),.391,.545,*w)-cyl((xp[0]+.06,xr[1]-.06),.419,*w),g,mt,k)
   n='eject train fixed idler pin';q,g,mt,k=b[n];b[n]=(cyl((xp[0]-.32,xr[1]+.32),.375,*w),g,mt,k)
   n='eject train idler pad 0';q,g,mt,k=b[n];b[n]=(q.translate([xp[0]-gx[0],0,0]),g,mt,k)
   n='eject train idler pad 1';q,g,mt,k=b[n];b[n]=(q.translate([xr[1]-oldrim[1],0,0]),g,mt,k)
   bearing(b,'eject relay NSK692 front',(-30.94,-28.64),p,1.001,3.)
   shaft(b,'eject relay axle',(-35.77,-28.58),.999,p)
   bearing(b,'eject relay NSK692 aft',(-35.74,-33.44),p,1.001,3.)
   # Integral ideal square shaft shoulder and opposed outer-race housing shoulders.
   name='eject relay axle';q,g,mat,k=b[name]
   for x in [(-33.44,-33.38),(-31.09,-30.94)]:q+=cyl(x,1.615,*p)
   b[name]=(q,g,mat,k)
   for side,x in [('aft',(-35.85,-35.74)),('front',(-28.64,-28.48))]:
    n='eject relay NSK692 '+side+' seat';q,g,mat,k=b[n]
    b[n]=(q+ring(x,2.385,3.38,*p),g,mat,k)
   # Bell-shaped 51T: outboard rim at its original face, solid torque web ahead
   # of the 692, no sleeve material in the stationary outer race or carrier.
   n='eject train root 0';q,g,mat,k=b[n]
   q-=cyl((-36.,-34.0),3.49,*p)
   q+=ring((-34.65,-33.16),3.49,3.775,*p)+ring((-33.31,-33.13),1.064,3.775,*p)
   q+=ring((-33.31,-32.89),1.064,1.42,*p)
   b[n]=(q,g,mat,k)
   # One continuous machined blank includes the 51T bell and the 18T root.
   # Journal and wheel volumes meet on the entire coaxial interface; separately
   # named volume partitions retain the tooth and bearing audit stations.
   for n,span,bore in [('eject train root 0',(-33.31,-32.89),1.064),
                         ('eject thrust mesh root 1',(-32.80,-31.35),.815)]:
    q,g,mat,k=b[n];q=q-cyl((span[0]-.01,span[1]+.01),.999,*p)
    q+=ring(span,.980,max(1.015,bore+.008),*p)
    b[n]=(q,g,mat,k)
   # Stepped collar drives and axially registers the pinion: rear sleeve press/
   # bond on the torque tube; pilot/spigot and rear shoulder mate to the root.
   web=ring((xp[0]-.13,xp[0]-.055),.746,1.17,*mot)+ring((xp[0]-.065,xp[0]+.215),.808,.875,*mot)
   n='eject train root 1';q,g,mt,k=b[n];b[n]=(q-cyl((xp[0]-.02,xp[0]+.218),.873,*mot),g,mt,k)
   b.put('eject pinion flanged driver',web)
   # Opposed idler lugs have short webs into neighboring fixed bearing housings.
   # Relieve the web nose inside the housing wall, never the bearing envelope.
   def near(u,v,distance):return u+(v-u)/np.linalg.norm(v-u)*distance
   def xx(x,yz):return [x,*yz]
   axes=[]
   for i,(u,v,nu,nv,ni,sg,x) in enumerate([(p,mot,51,18,27,1,gx),(c,p,SCREW_TEETH,18,24,1,(-32.80,-31.35))]):
    vec=v-u;L=np.linalg.norm(vec);e=vec/L;R=.08*(nu+ni);S=.08*(nv+ni)
    t=(L*L+R*R-S*S)/(2*L);w=u+t*e+sg*sqrt(R*R-t*t)*np.array([-e[1],e[0]])
    axes.append(w)
   for ix,(n,start,end,target,r) in enumerate([
    ('train',xx(-37.615,near(axes[0],mot,.65)),xx(-37.72,near(mot,axes[0],2.26)),mot,2.),
    ('train',xx(-34.385,near(axes[0],mot,.54)),xx(-33.93,near(mot,axes[0],3.25)),mot,3.),
    ('thrust mesh',xx(-32.962,near(axes[1],c,.72)),xx(-32.99,near(c,axes[1],4.19)),c,4.),
    ('thrust mesh',xx(-31.155,near(axes[1],c,.72)),xx(-30.91,near(c,axes[1],4.19)),c,4.)]):
    web=union(cyl((v[0]-.10,v[0]+.10),.24,*v[1:]) for v in (start,end)).hull()
    web-=cyl((-40,-26),r+.070,*target)
    web-=cyl((-42,-26),.440,*axes[0 if n=='train' else 1])
    b.put('eject '+n+' mount web '+str(ix%2),web,'fixed','7075')
   for j,x in enumerate([-35.62,-29.91]):
    a=near(p,c,3.21);z=near(c,p,4.22)
    web=strut(xx(x,a),xx(x,z),.23)-cyl((x-.35,x+.35),3.07,*p)-cyl((x-.35,x+.35),4.07,*c)
    b.put('eject relay housing brace '+str(j),web,'fixed','7075')
  else:gears(b,'draw train',gx,[(c,56,.22,1.501),(p,16,.22,.751)])
  front=-13.9 if ej else -7.20
  shaft(b,tag+' M3 screw',((-36.96 if ej else gx[0]-3.18),front),1.496,c)
  if not ej:bearing(b,tag+' rear L730',(gx[0]-3.13,gx[0]-.13),c,1.5,3.5)
  for i,x in enumerate(([(-36.39,-32.89),(-31.07,-27.57)] if ej else [(-35.24,-31.74),(-31.04,-27.54)])):
   bearing(b,tag+' F3-8M '+str(i),x,c,1.50,4.0)
  if ej:
   b.put('eject thrust flange',ring((-32.89,-31.07),1.49,3.13,*c))
   bearing(b,'eject aft radial bush',(-36.95,-36.69),c,1.51,2.22)
  else:b.put(tag+' thrust flange',ring((-31.74,-31.04),1.49,3.13,*c))
  for i,x in enumerate(([(-36.68,-36.39),(-27.57,-27.30)] if ej else [(-35.60,-35.24),(-27.54,-27.18)])):
   b.put(tag+' thrust abutment '+str(i),ring(x,2.65,4.37,*c)-(cyl((-27.26,-27.0),10.0)-cyl((-27.29,-26.9),7.49)) if ej else ring(x,2.65,4.37,*c),'fixed','7075')
  if not ej:
   bearing(b,'draw nose L730',(-10.52,-7.52),c,1.50,3.50)
   b.put('draw nut',ring((-14.35,-11.85),1.503,2.54,*c),'draw','bronze','thread')
   # Load path from outboard nut around (not through) the rotating hollow skirt.
   runner=box((-33.38,-12.76),(17.14,18.16),(4.97,5.99))

   runner+=box((-13.44,-12.79),(17.14,18.16),(2.15,5.75))
   runner+=box((-14.15,-13.75),(17.90,19.15),(5.12,5.95))
   pts=json.load(open('routes94.json'))['draw'][:-2]+[[-33.1,-1.7,-2.4],[-27.2,-1.7,-2.4],[-25.3,0,0],[-24.6,0,0]];b.put('draw wrap yoke',loc(runner.mirror([0,0,1]),ang)+union(strut(p,q,.65) for p,q in zip(pts,pts[1:])), 'draw')
   for i,x in enumerate([(-29.6,-28.3),(-17.05,-15.75)]):
    w=box(x,(16.73,18.58),(4.57,6.39))-box((x[0]-.1,x[1]+.1),(17.10,18.20),(4.93,6.03))
    b.put('draw runner way '+str(i),loc(w.mirror([0,0,1]),ang),'fixed','bronze')
   for i,x in enumerate([(-14.55,-14.15),(-12.46,-12.06)]):b.put('draw input stop '+str(i),loc(box(x,(18.50,19.27),(-5.96,-5.13)),ang))
  else:
   # Front cantilever from thrust cartridge, added radial steady before last thread.
   for n in ['eject F3-8M 0 seat','eject F3-8M 1 seat','eject thrust abutment 0','eject thrust abutment 1']:
    q,g,mt,k=b[n];q-=cyl((-37,-26),1.25);q-=M.cylinder(4.45,3.84,3.84,N).translate(PIV+[0,0,-2.225])
    q-=cyl((gx[0]-.08,gx[1]+.08),4.40,*p)
    b[n]=(q,g,mt,k)
   b.put('eject nose bronze bush',ring((-27.56,-26.33),1.514,1.95,*c),'fixed','bronze')
def smooth(th,start,width=55):
 u=np.clip((th-start)/width,0.,1.);return float(u*u*(3.-2.*u))
def camstroke(th,g):
 # Unique reversible indexed lobe around entire disk; forward operating arc −73..176.
 th=(th+180)%360-180
 if g=='spin':return 2.62*smooth(th,61) if th>=0 else 2.62*(1-smooth(th,-175,91))
 if g=='stop':return 2.62*(1-smooth(th,3)+smooth(th,121,55))
 return 2.62*(smooth(-th,12)-smooth(-th,96,62))
def transfer(b):
 a=SCLOCK;C=SCENTER
 def wrap(m):return loc(m.translate(C),a)
 def put(n,m,g='fixed',mat='steel',kind='solid'):b.put(n,wrap(m),g,mat,kind)
 for g,t,sign,name in [('spin',14.65,1,'sleeve'),('dpin',17.65,1,'draw'),('stop',14.18,-1,'stop')]:
  def zz(lo,hi):return sorted([t+sign*lo,t+sign*hi])
  th=np.arange(-180.,180.,.5);r=np.array([5.44-camstroke(u,g) for u in th])
  loop=CrossSection([np.c_[-r*np.cos(np.deg2rad(th)),r*np.sin(np.deg2rad(th))][::-1]])
  cs=loop.offset(.424)-loop.offset(-.424)
  q=zpin(0,0,zz(0,1.),6.16)-cs.extrude(1.16).translate([0,0,zz(-.08,1.08)[0]])
  q+=zpin(0,0,zz(-.26,.02),6.16)
  if g=='stop':q=(q-zpin(0,0,zz(-.30,1.1),2.17)).trim_by_plane((0,0,-1),-14.415)
  if g=='spin':q=q.trim_by_plane((0,0,1),14.415)
  put(name+' closed cam',q,'cam')
  put(g+' follower',zpin(-5.44,0,zz(.90,1.33),.38),g)
  # Two pads 4.50 apart center-to-center; opposed edges set the guaranteed span.
  shoe=box((-9.76,-4.78),(-.165,.165),zz(1.08,1.29))
  for dx in [-4.10,.40]:shoe+=box((-5.44+dx-.22,-5.44+dx+.22),(-1.40,1.40),zz(1.055,1.145))
  if g=='stop':shoe-=zpin(-2.62,0,zz(.80,1.40),2.42)
  put(g+' slider shoe',shoe,g)
  for j,side in enumerate([-1,1]):
   def yy(l,h):return sorted([l*side,h*side])
   way=box((-9.91,-2.02),yy(.95,1.68),zz(1.003,1.205))-box((-10.,-1.95),yy(.90,1.44),zz(1.029,1.171))
   if g=='stop':way-=zpin(0,0,zz(.60,1.6),2.41)
   put(g+' cam follower guide '+str(j),way)
  if g=='dpin':
   pv=yz(17.70,DANG)+yz(5.18,DANG-45)
   shaft(b,'draw index pin',(-38.74,-34.24),.67,pv,g)
   shaftc=yz(17.70,DANG);disk=ring((-38.35,-36.99),1.499,5.85,*shaftc)
   for deg in [DANG-45,DANG-45-(1.29/.5*360)]:disk-=cyl((-38.42,-36.90),.722,*(shaftc+yz(5.18,deg)))
   del b['draw train root 0']; b.put('draw index disc',disk,'drot')
   for j,x in enumerate([(-38.78,-38.42),(-36.89,-35.27)]):bearing(b,'draw lock bush '+str(j),x,pv,.70,1.05)
  def coord(x,y,z):return [x+C[0],(y+C[1])*cos(radians(a))-z*sin(radians(a)),(y+C[1])*sin(radians(a))+z*cos(radians(a))]
  route=json.load(open('routes94.json')).get(g,[])
  if g=='stop':
   sec=yz(13.5,CAMANG+18)-yz(.410,CAMANG+108)
   route=[None,[-19.10,9.30,14.54],[-17.2,6.75,14.05],[-14.60,5.2,14.20],[-14.60,4.4,14.1],[-14.72,*sec]]
  if g=='spin':
   route=[None,[-20.75,9.,19.50],[-21.65,7.75,19.5],[-17.75,2.75,16.5],[-15.25,2.,12.75],[-14.5,3.75,11.25],[-14.75,*yz(13.5,PRIMARY)]]
  route[0]=coord(-5.44,0,t+sign*1.42);route.insert(1,coord(-5.44,0,t+sign*2.14))
  if g=='stop':
   route=[coord(-9.18,0,12.92),coord(-9.5,0,12.36),coord(-9.5,-.5,11.65),[-19.5,4.63,17.6],[-18.20,4.90,15.36],[-14.84,4.84,13.48],[-14.72,*(sec+yz(.82,30))]]
  import os
  if os.path.exists('links94.json'):route=json.load(open('links94.json')).get(g,route)
  end=np.array(route[-1]);xx=end[0];p={'stop':sec if g=='stop' else None,'dpin':yz(17.70,DANG)+yz(5.18,DANG-45),'spin':yz(13.50,PRIMARY)}[g];stem=.27
  # A rigid translating bridge, integral at the guide shoe; opposed flat washers
  # leave side float for the pin collar rather than imposing the bridge slope.
  pinname={'spin':'sleeve index pin','stop':'stop pilot','dpin':'draw index pin'}[g]
  stock,grp,mt,k=b[pinname];stub=cyl((xx-1.07,xx+.44),stem,*p)
  b[pinname]=((stock-cyl((xx-1.02,xx+1.),1.,*p))+stub,grp,mt,k)
  collar=cyl((xx-.115,xx+.115),.60,*p)
  b.put(g+' thrust collar',collar,g)
  fork=ring((xx-.43,xx+.43),.72,.84,*p)
  for span in [(xx-.43,xx-.14),(xx+.14,xx+.43)]:fork+=ring(span,.39,.77,*p)
  link=union(strut(p,q,.31) for p,q in zip(route,route[1:]))
  link-=cyl((xx-.43,xx+.43),.72,*p)
  b.put(g+' return fork',link+fork,g)
 # Separate commanded angular travel ±73 deg; face cam cannot be driven axially out of dwell.
 # Coaxial compound fixed-ring 16:26/14:56 epicyclic. Catalog body stays intact.
 tg=(10.99,11.55);tg2=(11.62,12.10);mod=.14;rs=1.12;rp=1.82;rsmall=.98;rr=3.92
 put('selector 0615/06-1',zpin(0,0,(-22.21,10.59),3),'fixed','catalog','envelope')
 put('selector motor key',zpin(0,0,(10.59,12.99),.43))
 put('selector sun torque sleeve',zpin(0,0,(10.62,12.58),.55)-zpin(0,0,(10.58,12.65),.455))
 put('selector sun tang',box((-.58,.58),(-.14,.14),(11.34,11.74)))
 def zr(x,y,t,i,o):return zpin(x,y,t,o)-zpin(x,y,(t[0]-.06,t[1]+.06),i)
 put('selector sun root',zr(0,0,tg,.55,rs-1.25*mod))
 put('selector sun teeth',zr(0,0,tg,rs-1.25*mod,rs+mod),'fixed','steel','teeth')
 put('selector ring teeth',zr(0,0,tg2,3.850,rr+1.25*mod),'fixed','steel','teeth')
 put('selector ring case',zr(0,0,(11.59,12.12),rr+1.25*mod,4.42)+zr(0,0,(10.91,11.61),4.935,5.08)+zr(0,0,(11.56,11.60),rr+1.25*mod,5.08),'fixed','7075')
 put('selector rear sun bush',zr(0,0,(10.66,10.98),.560,1.01),'fixed','bronze')
 put('selector carrier sun bush',zr(0,0,(12.15,12.49),.560,.92),'cam','bronze')
 plate=zr(0,0,(12.13,12.50),.92,3.70)
 for i in range(2):
  x,y=at(2.94,90.+i*180)
  put('planet pivot '+str(i),zpin(x,y,(10.97,12.46),.39),'cam')
  put('planet bush '+str(i),zr(x,y,(tg[0],tg2[1]),.402,.62)-zpin(x,y,(11.13,11.96),.431),'cam','bronze')
  put('planet root '+str(i),zr(x,y,tg,.62,rp-1.25*mod),'cam')
  put('planet teeth '+str(i),zr(x,y,tg,rp-1.25*mod,rp+mod),'cam','steel','teeth')
  put('compound hub '+str(i),zr(x,y,(tg[1],tg2[0]),.62,.81),'cam')
  put('compound root '+str(i),zr(x,y,tg2,.62,rsmall-1.25*mod),'cam')
  put('compound teeth '+str(i),zr(x,y,tg2,rsmall-1.25*mod,rsmall+mod),'cam','steel','teeth')
 put('cam carrier',plate,'cam')
 put('stop cam drive tube',zr(0,0,(12.48,14.50),2.21,2.34),'cam')
 put('cam spindle',zpin(0,0,(12.52,20.48),.75)-zpin(0,0,(12.45,12.60),.575)-zpin(0,0,(12.59,13.05),.46),'cam')
 put('cam carrier boss',zr(0,0,(12.50,12.58),.555,1.10),'cam')
 for j,t in enumerate([12.60,19.17]):
  put('cam spindle L415 '+str(j),zr(0,0,(t,t+1.20),.752,2),'fixed','bearing','envelope')
 return a,C
def fixture_holes():
 # Face x in component coordinates; service fixture is jigged at LOCK reset.
 return [(part,face,yz(r,az),depth) for part,face,r,clocks,depth in [
  ('slotted sleeve and skirt',1.48,9.05,PH,.84),('barrel',-.02,10.38,[30,150,270],1.05),
  ('annular ejector',.10,5.89,[20,140,260],.58),('rail-free cage',-8.45,2.77,[0,120,240],.49)] for az in clocks]
def front_service(b):
 # Positive pickup after .015 service take-up: shouldered skirt captures the
 # independent female nut from behind. OD clears the rotating rear hub ring.
 lip=ring((-23.055,-22.865),7.55,9.18)+ring((-22.89,-22.61),7.55,8.56)
 lip=lip^union(loc(box((-23.1,-22.5),(7.4,9.25),(-.58,.58)),a) for a in [60,210,295])
 q,g,mt,k=b['slotted sleeve and skirt'];b['slotted sleeve and skirt']=(q-lip,g,mt,k)
 b.put('sleeve service pickup lip',lip,'sleeve')

 for i,az in enumerate([60,210,295]):
  cp=yz(8.10,az)
  for n,rr in [('sleeve service pickup lip',.228),('slotted sleeve and skirt',.213)]:
   k,g,mat,stock=b[n];b[n]=(k-cyl((-23.10,-21.93),rr,*cp),g,mat,stock)
  tie=cyl((-23.055,-21.99),.206,*cp)+cyl((-23.29,-23.055),.33,*cp)
  tie-=M.cylinder(.18,.17,.17,6).rotate([0,90,0]).translate([-23.30,*cp])
  b.put('skirt pickup screw '+str(i),tie,'sleeve')

 for a in EP:
  p=yz(5.82,a);n='pushrod '+str(a)
  q,g,mt,k=b[n]
  q=q^box((-26.,-.885),(-15,15),(-15,15))
  q-=cyl((-1.55,-.80),.205,*p)
  b[n]=(q,g,mt,k)
  q,g,mt,k=b['annular ejector']
  q-=cyl((-.90,.13),.225,*p)+cyl((-.14,.13),.36,*p)
  b['annular ejector']=(q,g,mt,k)
  screw=cyl((-1.50,-.13),.199,*p)+cyl((-.13,.08),.344,*p)
  screw-=M.cylinder(.21,.18,.18,6).rotate([0,90,0]).translate([-.09,*p])
  b.put('eject rod tie '+str(a),screw,'eject')
 # Axially separable central drawbar: drive-journal tail stays attached to
 # remote yoke; the through-bolt is removable from the empty central pilot.
 q,g,mt,k=b['draw driver'];f=-19.14
 aft=q^box((-25.35,f-.024),(-5,5),(-5,5))
 b.put('draw rear tension stem',aft-cyl((f-2.05,f+.04),.345),'draw')
 front=(q^box((f+.024,-10.0),(-5,5),(-5,5)))-cyl((f-.04,-10.88),.365)-cyl((-11.48,-10.90),.73)
 b['draw driver']=(front,g,mt,k)
 bolt=cyl((f-1.99,-11.46),.334)+cyl((-11.46,-10.99),.70)
 bolt-=M.cylinder(.42,.39,.39,6).rotate([0,90,0]).translate([-11.34,0,0])
 b.put('draw receiver tie bolt',bolt,'draw')
 # Trial tapped envelopes; retained land and thread strength not certified.
 for n,face,p,depth in fixture_holes():
  q,g,mt,k=b[n];b[n]=(q-cyl((face-depth,face+.03),.255,*p),g,mt,k)
def yoke_tubes(extra):
 pts=json.load(open('routes94.json'))['draw'][:-2]+[[-33.1,-1.7,-2.4],[-27.2,-1.7,-2.4],[-25.3,0,0],[-24.6,0,0]]
 return union(union(M.sphere((.65+extra)*1.012,48).translate(np.array(p)+[dx,0,0]) for p in [u,w] for dx in [0.,1.29]).hull() for u,w in zip(pts,pts[1:]))
def subsy(b):
 base=Book();old.PIV=PIV;old.GAMMA=GAMMA;old.reserves(base)
 for n,(m,g,mt,k) in base.items():
  if n.startswith(('outer clamshell','tail shroud','tail fork','cell tray','pcb tray','cell service','pcb service','foot','fixed hinge spine')):continue
  if mt in ('cell','electronics') or n=='fourth H bridge':
   cell=n in [q[0] for q in json.load(open('catalog-reserves79.json'))['elec'][:24]]
   if cell:m=loc(loc(m,-old.CELL).translate([-2.88,2.47,0]),CELL)
   else:
    q=loc(m,-old.BOARD)
    if n in ['controller board incl LDO SWD','BMD antenna air reserve']:q=q.translate([19.70,-15.30,0]).translate([-29.3,18.17,.90])
    else:
     mid=(np.array(q.bounding_box()[:3])+q.bounding_box()[3:])/2
     places={'coupler H-bridge':((0,0,0),[-24.43571,21.745,-.825]),'independent cutoff':((90,0,0),[-17.05208,19.32,-3.42]),
       'yaw H-bridge':((0,0,0),[-18.15,17.245,3.76364]),'interface flex reserve':((0,90,0),[-28.35,21.62,5.33]),'parking motor bridge':((0,0,90),[-25.315,19.45,-6.825]),
       'fourth H bridge':((0,0,90),[-19.51667,18.42,-1.62857]),'bus connector':((0,0,90),[-16.925,20.365,3.75])}
     ang,trg=places[n];q=q.translate(-mid)
     if n in ('independent cutoff','interface flex reserve'):q=q.rotate([90,0,0])
     q=q.rotate(ang)
     if n=='interface flex reserve':q=q.rotate([90,0,0]);trg=[-31.95,21.22,-6.92]
     q=q.translate(trg)
    m=loc(q,PCB)
  b.put(n,m,g,mt,k)
 for j in (-1,1):
  b.put('turn fork '+str(j),strut(PIV+[0,0,j*3.6],[-PITCH+2.80,2.50,j*5.55],.89),'yaw','7075')
  # Fixed knuckle tines terminate on aft faces of grounded cap, outside bearing.
  a=PIV+[0,2.64,j*.64];c=[-26.34,9.32,j*12.70]
  q=strut(a,c,.53)-zpin(PIV[0],PIV[1],(-6,6),1.885)
  q-=zpin(PIV[0],PIV[1],(-4.54,-2.15),2.86)+zpin(PIV[0],PIV[1],(2.15,4.54),2.86)
  q-=box((-25.96,0),(-50,50),(-50,50))
  q+=cyl((-26.44,-25.90),.48,9.32,j*12.70)
  b.put('fixed hinge link '+str(j),q,'fixed','7075')
 # Split clamps on the yaw can seat on independent wheelside frame brackets.
 # Keep both load paths aft of the crossed-roller bearing; never carve the race.
 v=np.array(b['yaw motor body'][0].bounding_box());cx,cy=(v[:2]+v[3:5])/2
 for j,tag,z in [(-1,'lower',-4.2),(1,'upper',13.9)]:
  n='yaw motor '+tag+' saddle';q,g,mt,k=b[n]
  b[n]=(zpin(cx,cy,(z-.48,z+.48),3.43)-zpin(cx,cy,(z-.52,z+.52),3.03),g,'7075','solid')
  u=[cx-3.41,cy,z];v=[-27.60,cy,z];w=[-27.78,10.40,j*12.97];t=[-26.34,9.32,j*12.70]
  if j<0:v=[-27.6,cy,-4.20];w=[-27.94,14.9,-3.0];t=[-26.34,15.12,-3.4]
  n=tag+' yaw motor rail';q,g,mt,k=b[n]
  b[n]=(union(strut(p,r,.44) for p,r in zip([u,v,w],[v,w,t]))-zpin(cx,cy,(-18,16),3.03),g,'7075','solid')
 n='draw F3-8M 0 seat';q,g,mt,k=b[n];cp=yz(17.70,DANG)+yz(5.18,DANG-45);b[n]=(q-cyl((-35.29,-31.65),.915,*cp),g,mt,k)
 # Clear the unmodified output-bushing OD in the adjacent stationary housing.
 yc=yz(17.70,DANG)+yz(5.18,DANG-45)
 for j,n in [(0,'draw rear L730 seat'),(1,'draw thrust abutment 0')]:
  q,g,mt,k=b[n];b[n]=(q-cyl((-39.01,-34.92),1.48,*yc),g,mt,k)
 b.put('tail fairing',ring((-PITCH+2.94,-PITCH+3.33),9.90,10.45),'yaw','PA12')
def shell(b):
 center=[-21.0,0,0]
 outer=M.sphere(29.77,96).translate(center)^box((-41.55,-3.90),(-24,24),(-21.65,25.25))
 inner=M.sphere(29.32,96).translate(center)^box((-41.10,-4.35),(-23.55,23.55),(-21.20,24.80))
 # Bevel both ends vs tangential width. Cut returns actual cover thickness,
 # not just the shared volume at LOCK. Same analytic planes sweep all yaw pairs.
 for sign in [-1,1]:
  normal=(1,sign*.28,0);outer=outer.trim_by_plane(normal,-39.97+sign*.28*PIV[1])
  inner=inner.trim_by_plane(normal,-39.51+sign*.28*PIV[1])
 # Locally closed drive blisters. Use the convex stock envelope, never erode a
 # motor to make the cover pass. Nested outer & inner hulls connect to split shell.
 pods=[]
 for tag in ('sleeve','draw','eject'):
  group=[tag+' 0615/06-1',tag+' wire',tag+' motor band 0',tag+' motor band 1',tag+' floating torque tube',tag+' pinion L415 0 seat']
  pods.append([n for n in group if n in b])
 for ns in [['draw index disc','draw train teeth 0','draw rear L730 seat','draw lock bush 0 seat','draw lock bush 1 seat','draw train teeth 1'],
            ['eject thrust mesh teeth 0','eject aft radial bush seat'],['eject train teeth 0','eject relay NSK692 aft seat','eject relay axle'],['eject train teeth 1'],['eject train teeth 2','eject train idler pad 0'],['eject thrust mesh teeth 2','eject thrust mesh idler pad 0'],
            ['relay L415 0 seat','sleeve transfer teeth 1','sleeve transfer teeth 0'],['selector 0615/06-1','selector motor key','selector ring case']]:pods.append(ns)
 # Disks are bounded irrespective of polar orientation by their full circumscribed OD.
 pods.append(['sleeve closed cam','draw closed cam','stop closed cam','cam spindle L415 1'])
 pods += [['yaw motor '+tag+' saddle',tag+' yaw motor rail'] for tag in ['lower','upper']]
 oo=[outer];ii=[inner]
 for ns in pods:
  pts=np.vstack([mesh(b[n][0]) for n in ns if n in b]);qq=pts[ConvexHull(pts).vertices]
  for target,delta in [(oo,.18 if ns[0]=="eject 0615/06-1" else .35),(ii,.09)]:
   target.append(hull(np.vstack([qq+off for off in product(*[(-delta,delta)]*3)])))
 for n in ['eject train mount web 0']:
  vv=mesh(b[n][0]);vv=vv[ConvexHull(vv).vertices]
  for target,r in [(oo,.18),(ii,.08)]:target.append(hull(np.vstack([vv+o for o in product(*[(-r,r)]*3)])))
 oo.append(yoke_tubes(.38));ii.append(yoke_tubes(.19))
 outer=union(oo)^M.sphere(29.934,160).translate([-20.91315,.17396,-.02087]);inner=union(ii)^M.sphere(29.896,160).translate([-20.91315,.17396,-.02087])
 skin=outer-inner-cyl((-43,-35.22),11.15)-cyl((-4.5,-3.7),11.10)
 # Replace a completely open service aperture by the screwed cell panel, not two nested lids.
 for tag,a,x,rr,w in [('cell',CELL,(-38.04,-3.78),(13.72,22.0),9.08),('pcb',PCB,(-37.90,-14.70),(15.72,22.90),8.70)]:
  pocket=box((x[0]+.38,x[1]-.38),(rr[0]+.38,35),(-w+.38,w-.38));tray=box(x,rr,(-w,w))-pocket
  tray-=box((-26.02,-17.70),(rr[0]-.06,16.26),(-w-.1,w+.1))
  lid=box(x,(rr[1],rr[1]+.36),(-w,w))
  if tag=='pcb':
   air=loc(b['BMD antenna air reserve'][0],-a)
   x0,y0,z0,x1,y1,z1=air.bounding_box()
   innerp=box((x0-.10,x1+.10),(rr[1]-.1,y1+.12),(z0-.10,z1+.10))
   outerp=box((x0-.45,x1+.45),(rr[1]+.02,y1+.46),(z0-.45,z1+.45))
   roof=M.sphere(29.86,120).translate([-20.97,0,0]);innerroof=M.sphere(29.74,120).translate([-20.97,0,0])
   # Close the rear blister with material BETWEEN curved, concentric roofs.
   cap=(outerp^roof)-(innerp^innerroof)
   lid=(lid-innerp)+cap
   lid=lid^roof
  skin-=loc(box((x[0]-.15,x[1]+.15),(rr[0]-.13,40),(-w-.15,w+.15)),a)
  # Screw tabs on short ends would protrude into neighbor; locate along long sides.
  for i,xx in enumerate(([-27.0,-15.2] if tag=='cell' else [-30.2,-19.9])):
   z=(w+1.32)*(1 if i==0 else -1);y=rr[1]
   lid+=box((xx-1.62,xx+1.62),(y,y+.36),(min(z-1.60,w-.06) if i==0 else z-1.60,z+1.60 if i==0 else -w+.06))
   skin-=loc(box((xx-2.09,xx+2.09),(y-3.1,40),(z-2.09,z+2.09)),a)
   hole=M.cylinder(9,1.055,1.055,N).rotate([-90,0,0]).translate([xx,y-5,z])
   lug=box((xx-1.56,xx+1.56),(y-2.82,y), (z-1.48,z+1.48))-hole
   lid-=hole;b.put(tag+' screw lug '+str(i),loc(lug,a),'fixed','7075')
   sh=M.cylinder(3.35,.985,.985,N).rotate([-90,0,0]).translate([xx,y-2.81,z])
   cap=M.cylinder(.66,1.50,1.50,N).rotate([-90,0,0]).translate([xx,y+.36,z])
   socket=M.cylinder(.69,1.30/sqrt(3),1.30/sqrt(3),6).rotate([-90,0,0]).translate([xx,y+.49,z])
   b.put(tag+' M2 screw '+str(i),loc((sh+cap)-socket,a))
  # Mold longitudinal wells around installed catalog bodies; these are open scallops,
  # not evidence of enclosure strength. Verify continuous lid/pack extraction separately.
  clear=['yaw motor body','draw 0615/06-1','selector 0615/06-1','draw motor band 0','draw motor band 1','lower yaw motor rail','fixed hinge link -1','draw pinion L415 0 seat','draw pinion L415 1 seat','BMD antenna air reserve'] if tag=='pcb' else ['draw index disc','draw train teeth 0','draw runner way 0','draw runner way 1','draw M3 screw','draw F3-8M 0 seat','draw F3-8M 1 seat']
  for name in clear:
   mm=loc(b[name][0],-a);vv=mesh(mm);vv=vv[ConvexHull(vv).vertices];hole=hull(np.vstack([vv+o for o in product(*[(-.13,.13)]*3)]));tray-=hole
   if name=='selector 0615/06-1' or name=='yaw motor body':lid-=(hole+hole.translate([0,-12.02,0])).hull()
  if tag=='cell':
   for tab in [n for n in b if n.startswith('folded tab') and n.endswith(('4)','5)'))]:
    vv=mesh(loc(b[tab][0],-a));vv=vv[ConvexHull(vv).vertices]
    # Open-ended 0.13 mm clearance pockets for real folded contacts, not shaved cell parts.
    tray-=hull(np.vstack([vv+o for o in product((-.13,.13),(-.13,16.),(-.13,.13))]))
  if tag=='cell':tray-=loc(yoke_tubes(.20),-a)
  b.put(tag+' cassette',loc(tray,a),'fixed','PA12');b.put(tag+' lid',loc(lid,a),'fixed','PA12')
 for i,(x,y) in enumerate([(-28.7,-5.7),(-28.7,3.04),(-13.4,-5.7),(-12.65,3.7)]):
  b.put('foot '+str(i),box((x-1.70,x+1.70),(y-1.35,y+1.35),(-26.45,-25.09))+strut((x,y,-25.28),(x,y,-21.40),.50 if i==1 else .58),'fixed','PA12')
 # Retain the rotating tail flange/fairing: provide a swept shroud aperture in fixed skin.
 for name in ['own flange','own eject boss','tail fairing']:
  vv=mesh(b[name][0]);vv=vv[ConvexHull(vv).vertices]
  pts=[]
  for deg in range(-15,16,3):
   th=radians(deg);w=(vv-PIV)@np.array([[cos(th),sin(th),0],[-sin(th),cos(th),0],[0,0,1]])+PIV;pts.extend(w)
  vv=np.asarray(pts);vv=vv[ConvexHull(vv).vertices];skin-=hull(np.vstack([vv+o for o in product(*[(-.13,.13)]*3)]))
 for n in [k for k in b if k.startswith('yaw 114T sector')]:
  vv=mesh(b[n][0]);vv=vv[ConvexHull(vv).vertices];pts=[]
  for deg in range(-15,16,3):
   th=radians(deg);pts.extend((vv-PIV)@np.array([[cos(th),sin(th),0],[-sin(th),cos(th),0],[0,0,1]])+PIV)
  vv=np.array(pts);vv=vv[ConvexHull(vv).vertices]
  skin-=hull(np.vstack([vv+o for o in product(*[(-.10,.10)]*3)]))
 for tag,a in [('cell',CELL),('pcb',PCB)]:
  lid=b[tag+' lid'][0];v=mesh(lid.hull());dr=np.r_[0.,yz(13.,a)];skin-=hull(np.vstack([v+u+i*dr for u in product(*[(-.04,.04)]*3) for i in (0,1)]))
 # Accessible nose screws, grounded bosses and barrel ears. The clamshell
 # relief is through one small axial tunnel per drive, not removal of the shell.
 for i,az in enumerate([100,220,340]):
  cp=yz(11.50,az);skin-=cyl((-17.89,1.1),.40,*cp)
 for i,az in enumerate([80,187,320]):
  cp=yz(11.97,az)
  root=loc(box((-4.86,-4.38),(11.21,13.61),(-.91,.91)),az)
  # Ground each boss to the interior of the front cover, radial outboard
  # of the extraction slot. A registered seat face may start in contact.
  root+=loc(box((-4.54,-4.09),(12.92,14.03),(-.92,.92)),az)
  root-=cyl((-5.10,-3.90),.381,*cp)
  if i==1:root-=loc(box((-38.09,-3.73),(13.67,22.05),(-9.13,9.13)),CELL)
  tab=loc(box((-4.38,-3.89),(10.67,12.70),(-.78,.78)),az)-cyl((-4.5,-3.78),.411,*cp)
  tunnel=loc(box((-4.39,1.1),(10.64,12.78),(-.84,.84)),az)
  skin-=tunnel+cyl((-4.43,1.2),.76,*cp)
  b.put('front receiver boss '+str(i),root,'fixed','7075')
  b.put('front barrel ear '+str(i),tab,'fixed','7075')
  tie=cyl((-4.83,-3.89),.374,*cp)+cyl((-3.89,-3.59),.67,*cp)
  tie-=M.cylinder(.33,.33,.33,6).rotate([0,90,0]).translate([-3.83,*cp])
  b.put('front receiver screw '+str(i),tie)
 vv=mesh(b['dpin return fork'][0]);vv=vv[ConvexHull(vv).vertices];skin-=hull(np.vstack([vv+o for o in product((-.07,2.69),(-.07,.07),(-.07,.07))]))
 for i,h in enumerate([(-30,-.018),(.018,30)]):b.put('clamshell '+str(i),skin^box((-44,1),h,(-25,27)),'fixed','PA12')
@lru_cache(None)
def book():
 b=Book();local(b);front_service(b);sleeve_drive(b);screws(b);transfer(b);ik.install(b);subsy(b);shell(b)
 from optics94 import candidates
 for n,q in candidates(b):b.put(n,q,'fixed','7075')
 # Scallop only the unladen fairing (no flange or bearing reduction).
 p=EC+yz(8.64,143.);c=cyl((-36.06,-33.20),3.61,*p)
 cloud=np.vstack([mesh(c.translate(-PIV).rotate([0,0,th]).translate(PIV)) for th in np.arange(-15.,15.01,1.)])
 n='tail fairing';q,g,m,k=b[n];b[n]=(q-hull(cloud),g,m,k)
 # Take 93 option: finite lug with a joined backing on the actual
 # crosshead. Separate named partitions keep the lug testable.
 pos=box((-25.66,-24.46),(6.48,7.28),(-.50,.50))
 bridge=box((-25.65,-25.03),(6.16,6.52),(-.45,.45))
 q,g,m,k=b['eject crosshead'];q-=bridge
 b['eject crosshead']=(q,g,m,k)
 b.put('eject crosshead bolt',pos+bridge,'eject','H1025')
 # Cut fine probe ferrule windows into stationary noncritical block exterior.
 n='transfer guide block';q,g,m,k=b[n]
 for j in ['pilot near pickup','pilot readhead rail']:
  a=b[j][0].bounding_box();q-=box((a[0]-.06,a[3]+.06),(a[1]-.06,a[4]+.06),(a[2]-.06,a[5]+.06))
 # Moving flag nearest x at zero withdrawal; keep its entire axial sweep clear.
 a=b['pilot seat indication flag'][0].bounding_box();q-=box((a[0]-.045,a[3]+2.665),(a[1]-.045,a[4]+.045),(a[2]-.045,a[5]+.045))
 b[n]=(q,g,m,k)
 return b
def pose(b,p,t,yaw,guest=False,selector=None,auth=None,transfer_fraction=None):
 v=phase(p,t);dc=v['draw'][0];ds=v['sleeve'][0]
 unlock=p=='UNLOCK' and t>1/3 and t<1
 draw=p=='DRAW' and 0<t<1 or p=='UNLOCK' and 0<t<1/3
 th=selector if selector is not None else (176 if unlock else (-73 if draw else 0));out={}
 for n,(m,g,mt,k) in b.items():
  if g=='guest' and not guest:continue
  if g=='yaw':q=m.translate(-PIV).rotate([0,0,yaw]).translate(PIV)
  elif g in ('nut','drot'):
   ctr=np.array([0,*(yz(17.70,DANG) if g=='drot' else [0,0])]);q=m.translate(-ctr).rotate([(-720*ds if g=='nut' else 720*dc),0,0]).translate(ctr)
  elif g=='cam':
   a=SCLOCK;C=SCENTER
   q=loc(loc(m,-a).translate(-C).rotate([0,0,th]).translate(C),a)
  elif g in ('spin','dpin','stop'):
   q=m.translate([camstroke(th,g),0,0])
  elif g=='guardrot':q=ik.turn(m,-90*np.clip((3. if unlock else 0.) if auth is None else auth,0.,1.))
  elif ik.motions(g):
   vkey=3. if unlock else 0.
   tf=float(np.clip((th-58.)/3.,0.,1.)) if transfer_fraction is None else transfer_fraction
   q=m.translate(ik.position(g,th,vkey if auth is None else auth,tf))
  elif g=='coil':
   c=v['cage'][0];q=m.translate([16.16,0,0]).scale([(4.63+dc-c)/4.63,1,1]).translate([-16.16+c,0,0])
  else:q=m.translate(v[g])
  out[n]=q
 return out
