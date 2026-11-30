"""Finite closed surfaces, mm. X host axis, Y worm axis, Z joint axis."""
from math import *
from functools import lru_cache
import numpy as np
import manifold3d as m
M=m.Manifold
C=m.CrossSection
N=64
def B(x,X,y,Y,z,Z):return M.cube([X-x,Y-y,Z-z]).translate([x,y,z])
def cylinder(ax,lo,hi,r,u=0,v=0,n=N,r2=None):
    q=M.cylinder(hi-lo,r,r if r2==None else r2,n)
    if ax=='x':return q.rotate([0,90,0]).translate([lo,u,v])
    if ax=='y':return q.rotate([-90,0,0]).translate([u,lo,v])
    return q.translate([u,v,lo])
def tube(ax,lo,hi,r,R,u=0,v=0,n=N):
    return cylinder(ax,lo,hi,R,u,v,n)-cylinder(ax,lo-.02,hi+.02,r,u,v,n)
def rx(q,a):return q.rotate([a,0,0])
def rad(t):return 5.5+1.9*np.clip((t-15)/30,0,1)
def ej(t):return 5.5*np.clip((t-45)/45,0,1)
def extrax(c,x,L): # local u,v -> world y,z
    return c.extrude(L).transform([[0,0,1,x],[1,0,0,0],[0,1,0,0]])
def poly(p):return C([np.array(p)])
def union(q):return M.batch_boolean(q,m.OpType.Add)
def diff(q,*cut):return M.batch_boolean([q,*cut],m.OpType.Subtract)
def xyzmesh(v,f):
    q=M(m.Mesh64(np.ascontiguousarray(v,dtype='float64'),np.ascontiguousarray(f,dtype='uint64')))
    assert q.status()==m.Error.NoError and q.volume()>0,(q.status(),q.volume())
    return q
def stack(rings,rev=False): # stacked ccw closed contours viewed from increasing axis
    vs=np.array(rings); L,n=vs.shape[:2]
    V=list(vs.reshape(-1,3)); f=[]
    for i in range(L-1):
        for j in range(n):
            a=i*n+j;b=i*n+(j+1)%n
            f.extend([[a,b,b+n],[a,b+n,a+n]])
    for i in (0,L-1):
        k=len(V);V.append(vs[i].mean(axis=0))
        for j in range(n):
            a=i*n+j;b=i*n+(j+1)%n;f.append([k,b,a] if i==0 else [k,a,b])
    return xyzmesh(V,np.array(f)[:,::-1] if rev else f)
P=pi*.25
WX=-10.56; WZ=15.
def threadR(u,extra=0): # 20 degree axial rack flank, .25 addendum, .3125 dedendum
    a=np.abs((u+.5)%1-.5)*P
    return np.clip(1.5+(.25*P-a)/tan(radians(20)),1.1875,1.75)+extra
def worm():
    # angular and axial stations include all thread corners, cropped to exact flat ends
    ph=np.linspace(0,2*pi,57)[:-1]; Y=np.linspace(-3.8,3.8,275)
    rings=[]
    for y in Y:
        r=threadR(y/P-ph/(2*pi))
        rings.append(np.array([WX+r*np.sin(ph),np.full(len(ph),y),WZ+r*np.cos(ph)]).T)
    return stack(rings)
def wheel():
    # radial graph of conjugate tooth space: envelope of oversized rolling worm cutter
    aa=np.radians(np.linspace(-12,12,481))[None,:]
    bb=np.arange(32)[:,None]*(2*pi/108/32)
    a=aa+bb; rings=[]
    for x in np.linspace(WX-.60,WX+.60,7):
        lo=np.full((32,1),13.05);hi=np.full((32,1),13.75)
        for _ in range(28):
            r=(lo+hi)/2; y=-r*np.sin(a);dz=r*np.cos(a)-WZ
            ph=np.arctan2(x-WX,dz)
            sep=np.hypot(x-WX,dz)-threadR(y/P-ph/(2*pi)+108*aa/(2*pi),.045)
            ok=(sep.min(axis=1)[:,None]>=0)
            lo=np.where(ok,r,lo);hi=np.where(ok,hi,r)
        r=np.tile(lo[:,0],108);a0=np.arange(len(r))*2*pi/len(r)
        rings.append(np.array([np.full(len(r),x),-r*np.sin(a0),r*np.cos(a0)]).T)
    return stack(rings)-cylinder('x',WX-.7,WX+.7,7.63)
def toothed(n,mod,clear=.02):
    rp=mod*n/2;rb=rp*cos(radians(20));rr=rp-1.25*mod;ra=rp+mod
    def h(r):
        t=acos(min(1,rb/r));return pi/(2*n)+(tan(radians(20))-radians(20))-(tan(t)-t)-clear/(2*rp)
    out=[]
    for k in range(n):
        for r,side in [(rr,-1)]+[(r,-1) for r in np.linspace(max(rb,rr+.001),ra,5)]+[(r,1) for r in np.linspace(ra,max(rb,rr+.001),5)]+[(rr,1)]:
            a=k*2*pi/n+side*h(r);out.append([r*cos(a),r*sin(a)])
    return poly(out)
def miter(ax,phase): # equal 16T straight bevels tapered about common apex
    r=2.4;c=toothed(16,.30,.035).rotate(phase)
    q=c.scale([1.52/r]*2).extrude(.88,scale_top=[2.4/1.52]*2).translate([0,0,1.52])
    if ax=='x':q=q.rotate([0,90,0])
    else:q=q.rotate([90,0,0])
    return q.translate([WX,7.4,WZ])
def tracks():
    # each slot has two walls and closed ends; swept Ø1.20 pin with nominal .045 radial fit
    q=tube('x',-12.54,-11.15,7.65,13.0)
    for a in (0,120,240):
        path=[]
        for t in np.arange(-3,93.1,1):
            b=radians(a-t);r=rad(t)+3.05
            path.append(C.circle(.645,32).translate([-sin(b)*r,cos(b)*r]))
        slot=C.batch_boolean([C.batch_hull([i,j]) for i,j in zip(path,path[1:])],m.OpType.Add)
        q-=extrax(slot,-12.60,1.10)
    return q
def slot_strip(a0): # radial fork pin axis; unwrap cylinder, form exact pin-envelope sections
    rings=[]
    bgrid=np.arange(-6,96.01,.5)
    for b in bgrid:
        trials=np.arange(-3,93.001,.10)
        d=7.95*np.sin(np.radians(trials-b))
        ok=np.abs(d)<.50
        if not np.any(ok):continue
        x=-2.48-ej(trials[ok]); h=np.sqrt(.50**2-d[ok]**2)
        lo=min(x-h)-.035;hi=max(x+h)+.035;p=radians(a0-b)
        rings.append([[v,-R*sin(p),R*cos(p)] for v,R in [(lo,7.6),(hi,7.6),(hi,9.5),(lo,9.5)]])
    # arbitrary prism path, orient by signed volume
    try:return stack(rings)
    except AssertionError:return stack(rings,True)
def drum():
    q=tube('x',-10.04,-1.72,8.,9.15)
    return diff(q,slot_strip(0),slot_strip(180))
def key(a,relief=False):
    # registered +X tooth, 45-degree side flanks; prism along radial direction
    e=.075 if relief else 0
    q=poly([(22.30-e,-1.01-2*e),(23.31+e,0),(22.30-e,1.01+2*e)]).extrude(2.70+2*e).translate([0,0,8.65-e])
    return rx(q,a)
def gen():
    V={}
    def add(n,q,mat,k='fixed'):V[n]=(q,mat,k)
    cone=cylinder('x',-16,-14.5,12.2)-cylinder('x',-16.05,-14.45,9.10,r2=7.50)
    sleeve=tube('x',-14.5,-12.56,7.30,12.2)
    slots=[rx(B(-14.46,-12.53,-1.96,1.96,5.1,13),a) for a in (0,120,240)]
    body=diff(cone+sleeve,*slots,*[key(a,True).translate([-38.5,0,0]) for a in (60,180,300)])
    add('funnel and three dog guides',body,'steel')
    for a in (0,120,240):
        q=B(-14.40,-12.65,-1.90,1.90,5.50,9.50)
        pin=cylinder('x',-12.68,-11.61,.6,0,8.55)
        add('dog and axial pin '+str(a),rx(q+pin,a),'steel','dog'+str(a))
    add('blind track plate',tracks(),'bronze','cam')
    add('wheel 108',wheel(),'bronze','cam')
    add('dual flank drum',drum(),'bronze','cam')
    # integral pilot boss between stepped wheel and plate
    add('cam drive shoulder',tube('x',-11.15,WX-.60,7.7,12.6),'bronze','cam') if WX-.60>-11.15 else None
    # integral parts fused after individually measuring functional surfaces
    q=cylinder('x',-10.75,-9.75,5)+cylinder('x',-9.76,-2.12,1.80)
    q+=B(-2.84,-2.12,-.70,.70,-7.95,7.95)
    q+=cylinder('z',7.75,9.02,.47,-2.48,0)+cylinder('z',-9.02,-7.75,.47,-2.48,0)
    add('ejector fork and pins',q,'steel','eject')
    # fixed double guide straddles the eject arm, grounded through a rear bridge
    cheeks=[B(-8.62,-.75,y,Y,3.8,5.6) for y,Y in ((-.99,-.75),(.75,.99))]
    add('fork slide and rear bridge',union(cheeks+[B(-1.15,-.75,-1,5.8,3.8,5.6),B(-1.15,-.75,5.2,5.8,4,12.2)]),'al')
    add('worm thread',worm(),'steel','worm')
    add('worm shaft',cylinder('y',-7.6,6.02,.72,WX,WZ),'steel','worm')
    add('worm bevel',miter('y',0),'steel','worm')
    add('motor bevel',miter('x',11.25),'steel','coupler')
    add('coupler journal',cylinder('x',WX+1.70,-6.79,.72,7.4,WZ),'steel','coupler')
    add('coupler motor',cylinder('x',-6.8,12.2,3,7.4,WZ),'motor')
    return V
