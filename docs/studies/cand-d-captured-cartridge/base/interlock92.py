"""Split captive transfer key on the physical pin lands, dimensions in mm."""
from head92 import *
A=np.array(at(13.5,93.));B=np.array(at(13.5,75.))-np.array(at(.410,165.));U=(B-A)/np.linalg.norm(B-A)
az=degrees(atan2(U[1],U[0]));P=np.r_[0.,A];U=np.r_[0.,U];V=np.array([0.,-U[2],U[1]])
X=np.array([1.,0.,0.]);L=np.linalg.norm(B-A);mid=(L+.05)/2
def tr(x,y,z):return loc(box(x,y,z),az).translate(P)
pivot=P+(mid+.005)*U+1.01*V
def turn(q,a):return q.translate(-pivot).rotate([a,0,0]).translate(pivot)
def guardcap(q):
 v=mesh(q);r=max(np.linalg.norm((v-pivot)[:,1:],axis=1))/cos(pi/N)+1e-8
 return cyl((v[:,0].min(),v[:,0].max()),r,*pivot[1:])
def motions(g):
 if g in ('pillA','pillB'):return [np.zeros(3),.214*U]
 if g=='spacer':return [y*U+x*X for y in (0.,.214) for x in (0.,.49)]
 if g=='keeper':return [np.zeros(3),.45*V]
 return []
def position(g,a,auth,transfer):
 # transfer: with both pins seated, the bar can migrate between the two grooves.
 # 0..1 rotates independent dog; 1..2 lifts keeper; 2..3 withdraws spacer.
 d=.214*transfer
 if g=='keeper':return np.clip(auth-1,0,1)*.45*V
 if g=='spacer':return d*U+np.clip(auth-2,0,1)*.49*X
 if g=='pillA':return d*U
 if g=='pillB':return (.214*transfer*(1-smooth91(a,117.5,3.5)))*U
def smooth91(a,start,width):
 t=np.clip((a-start)/width,0.,1.);return t*t*(3-2*t)
def install(b):
 cx=-16.65
 for name,axis,R in [('sleeve index pin',A,.80),('stop pilot',B,.75)]:
  q,g,m,k=b[name]
  # End the flat full-depth pocket before relieving the axial lead-out flanks.
  radii=[(-.157,R),(-.077,R-.24),(.077,R-.24),(.157,R)]
  core=union(M.cylinder(x1-x0,r0,r1,N).rotate([0,90,0]).translate([cx+x0,*axis]) for (x0,r0),(x1,r1) in zip(radii,radii[1:]))
  cut=cyl((cx-.157,cx+.157),R+.05,*axis)-core
  b[name]=(q-cut,g,m,k)
 def part(n,g,*args):b.put(n,tr(*args),g)
 # The finite pin/slider end actually crosses the pin center plane at z=0.
 part('transfer primary pill','pillA',(cx-.036,cx+.036),(.600,mid-.123),(-.12,.12))
 part('transfer pilot pill','pillB',(cx-.036,cx+.036),(mid+.123,L-.766),(-.12,.12))
 part('transfer spacer','spacer',(cx-.064,cx+.075),(mid-.120,mid+.120),(-.12,.24))
 # A solid shoulder directly obstructs axial extraction across all lateral float.
 part('transfer keeper','keeper',(cx+.095,cx+.19),(mid-.15,mid+.40),(.00,.30))
 channel=tr((cx-.054,cx+.054),(.47,L-.43),(-.145,.145))
 keyway=tr((cx-.083,cx+.587),(mid-.15,mid+.365),(-.15,.268))
 lockway=tr((cx+.081,cx+.205),(mid-.17,mid+.42),(-.02,.78))
 shell=tr((cx-.20,cx+.665),(.96,L-.91),(-.27,.815))
 # A rotary square-flank dog blocks keeper escape before the guard key
 # turns. Pivot journal is outside the keeper's lateral footprint.
 xg=(cx+.110,cx+.174);peg=cyl((cx-.251,cx+.699),.094,*pivot[1:])
 # A shoulder on each side of the housing captures axial travel. Second
 # head would need forming/retaining after journal installation.
 peg+=cyl((cx-.263,cx-.210),.150,*pivot[1:])+cyl((cx+.655,cx+.708),.150,*pivot[1:])
 lug=union([tr(xg,(mid-.062,mid+.072),(.946,1.068)),tr(xg,(mid+.087,mid+.145),(.352,.407))]).hull()
 cap=guardcap(lug)
 frame=tr((cx-.19,cx+.635),(mid-.205,mid+.365),(.752,1.207))
 shell+=frame
 shell-=cyl((xg[0]-.016,xg[1]+.016),.73,*pivot[1:])+cyl((cx-.23,cx+.68),.108,*pivot[1:])
 # A radial stop sits on the positive-rotation side. Keeper lift pushes
 # the eccentric toe toward it; release rotation is negative.
 shell+=tr((cx+.083,cx+.265),(mid+.128,mid+.36),(.797,.855))
 b.put('transfer rotary catch',peg+lug,'guardrot')
 for axis,R in [(A,.83),(B,.78)]:shell-=cyl((cx-.21,cx+.67),R,*axis)
 for n in ['sleeve lock bushing 1','sleeve lock bushing 1 seat','stop bushing 1','stop bushing 1 seat']:
  q,g,m,k=b[n];b[n]=(q-channel-keyway-lockway,g,m,k)
  assert b[n][0].volume()>2.,n
  shell-=b[n][0]
 b.put('transfer guide block',shell-channel-keyway-lockway,'fixed','7075')
