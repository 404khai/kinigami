"""Take 102b. All stock changes in mm; base 7b08990."""
from solids import *
NEW=-6.41
DX=NEW-WX
MY=10.1
def newwheel():
    aa=np.radians(np.linspace(-12,12,481))[None,:];bb=np.arange(32)[:,None]*2*pi/108/32
    a=aa+bb;rings=[]
    for x in np.linspace(NEW-3,NEW+3,13):
        # Conventional pre-cut tooth blank outside hob reach; no invented load
        # over the full 6 mm. Clearance tool can only remove more material.
        pitch=P; dist=np.abs((bb*108/(2*pi)+.5)%1-.5)*pitch
        hi=np.clip(13.5+(.25*pitch-dist)/tan(radians(20)),13.13,13.75)
        lo=np.full((32,1),13.02)
        for _ in range(25):
            r=(hi+lo)/2;y=-r*np.sin(a);dz=r*np.cos(a)-WZ
            ph=np.arctan2(x-NEW,dz)
            ok=((np.hypot(x-NEW,dz)-threadR(y/P-ph/(2*pi)+108*aa/(2*pi),.045)).min(1)[:,None]>=0)
            lo=np.where(ok,r,lo);hi=np.where(ok,hi,r)
        r=np.tile(lo[:,0],108);a0=np.arange(len(r))*2*pi/len(r)
        rings.append(np.array([np.full(len(r),x),-r*np.sin(a0),r*np.cos(a0)]).T)
    return stack(rings)-cylinder('x',NEW-3.05,NEW+3.05,10.0)
def female():
    flange=cylinder('x',-16,-14.5,12.20)-cylinder('x',-16.05,-14.45,9.10,r2=7.50)
    sleeve=tube('x',-14.5,-11.80,7.30,12.20)
    cut=[]
    for a in (0,120,240):
        cut+=[rx(B(-13.90,-12.05,-1.96,1.96,5.1,12.7),a),
              rx(B(-12.051,-11.79,-1.055,1.055,8.24,12.28),a)]
    return diff(flange+sleeve,*cut,*[key(a,True).translate([-38.5,0,0]) for a in (60,180,300)])
def do(v):
    def get(n):return v[n][0]
    def put(n,q):v[n]=(q,*v[n][1:])
    def add(n,q,m,k='fixed'):v[n]=(q,m,k)
    def mov(n,x=0,y=0,z=0):put(n,get(n).translate([x,y,z]))
    put('funnel and three dog guides',female())
    # Recess shoulder only; keep the guest cone, key roots and the tip in place.
    tail=get('tail with three V keys').trim_by_plane([-1,0,0],-25.88)
    xr=26.48;dx=1.4*tan(radians(3))
    # Reentrant shoulder: outer head starts earlier than the neck end.
    stud=poly([(0,25.87),(5.40,25.87),(5.40,xr),(6.80,xr-dx),(6.80,27.40),(6.50,27.70),(6.50,27.71),(0,27.71)]).revolve(64).rotate([0,90,0])
    put('tail with three V keys',(tail+stud).trim_by_plane([-1,0,0],-27.70))
    cam=tube('x',-11.78,-9.41,7.65,13.)
    for a in (0,120,240):
        body=B(-13.85,-12.10,-1.9,1.9,5.50,9.70)
        # Corrected back flank slope on the load-carrying inner toe, not on guide ends.
        body=body.trim_by_plane([-1,0,-tan(radians(3))],(12.10-5.5*tan(radians(3)))/sqrt(1+tan(radians(3))**2))
        pin=cylinder('x',-12.36,-9.76,1,0,9.30)
        put('dog and axial pin '+str(a),rx(body+pin,a))
        route=[]
        for t in np.arange(-3,93.01,1):
            b=radians(a-t);r=rad(t)+3.80;route.append(C.circle(1.055,48).translate([-r*sin(b),r*cos(b)]))
        track=C.batch_boolean([C.batch_hull([i,j]) for i,j in zip(route,route[1:])],m.OpType.Add)
        cam-=extrax(track,-11.80,2.14)
    wheel=newwheel()
    for a in (60,180,300):
        lug=rx(B(-9.48,-8.93,-.56,.56,10.6,11.65),a)
        pocket=rx(B(-9.50,-8.89,-.60,.60,10.56,11.69),a)
        cam+=lug;wheel-=pocket
    add('blind track plate',cam,'steel','cam');put('wheel 108',wheel)
    put('eject return face crown',get('eject return face crown').trim_by_plane([1,0,0],-9.41))
    for n in ['worm thread','worm bevel','worm bush 0','worm bush 1','worm thrust collar 0','worm thrust collar 1']:
        mov(n,DX,(MY-8.4) if n=='worm bevel' else 0)
    put('worm shaft',cylinder('y',-7.60,MY-1.38,.72,NEW,WZ))
    for n in ['coupler motor','coupler journal','motor bevel','coupler bush']:mov(n,DX,MY-8.4)
    # Split clamp; a straight removal over the separate drive shaft is then possible.
    put('coupler motor saddle',diff(B(-6.78+DX,-3.78+DX,MY-3.3,MY+3.3,11.72,18.28),cylinder('x',-7+DX,-3.6+DX,3.04,MY,WZ)))
    front=tube('x',-15.78,-11.80,12.20,14.11)+tube('x',-11.80,-9.48,13.40,14.11)
    front+=tube('x',-11.81,-11.80,12.45,13.80)
    put('cam front sleeve',tube('x',-11.75,-9.53,13.035,13.40))
    rear=tube('x',-1.69,-.85,9.60,11.)
    for s in (-1,1):
        front+=B(-13.20,-.88,min(s*13.90,s*14.48),max(s*13.90,s*14.48),-2,2)
        rear+=B(-1.69,-.88,min(s*10.5,s*14.48),max(s*10.5,s*14.48),-1,1)
    for lo,hi in [(-7.14,-4.05),(3.94,4.88)]:
        h=B(NEW-1.65,NEW+1.65,lo,hi,12.50,17.20)-cylinder('y',lo-.1,hi+.1,1.38,NEW,WZ)
        front+=h+B(-11.75,NEW-1.1,lo,hi,12.6,13.48)
    front+=B(-8.05+DX,-6.88+DX,MY-1.7,14.30,13.18,16.75)-cylinder('x',-8.2+DX,-6.7+DX,1.35,MY,WZ)
    front+=B(-8.05+DX,-6.88+DX,13.93,14.41,1.8,15.2)
    front=diff(front+rear,cylinder('x',NEW-3.04,NEW+3.04,13.81),cylinder('x',-11.78,-9.46,13.4))
    front+=tube('x',-.79,-.55,8.56,10.92)+B(-1.36,-.55,10.35,10.80,-.80,.80)
    front-=cylinder('z',-2.7,.08,.43,-1.25,13.97)
    put('front metal frame',front)
    # Removable cross-follower pins in fitted radial sockets. No open escape slot in either crown.
    q=get('ejector fork and pins')
    for sign in (-1,1):
        zl,zh=sorted([sign*7.12,sign*9.05])
        pin=cylinder('z',zl,zh,.47,-2.48,0)
        q=diff(q,pin,cylinder('z',zl-.002,zh+.002,.483,-2.48,0))
        add('service follower '+str(sign),pin,'steel','eject')
    # Trim actual old end stock including the squared tang outside the cylindrical pins.
    put('ejector fork and pins',q.trim_by_plane([0,0,1],-7.92).trim_by_plane([0,0,-1],-7.92))
    return v
