from solids import *
from package import AX,ID,YM
def work(v):
    def get(n):return v[n][0]
    def put(n,q):v[n]=(q,*v[n][1:])
    def add(n,q,m,k='fixed'):v[n]=(q,m,k)
    for n,c,r in [('yaw spindle',(AX,0),1.55),('idler journal',ID,.84),('yaw motor journal',YM,.65)]:
        x,y=c;put(n,get(n)-B(x+.70*r,x+r+.2,y-r-.2,y+r+.2,-10,17))
    # Serviceable head and pivot cap splits with machined screw seats. All split
    # members remain in both the mass ledger and both Kins' collision audits.
    def split(n,other,h,xy,up=True):
        q=get(n)
        for j,(x,y) in enumerate(xy):
            boss=cylinder('z',h-1.38,h+1.22,1.07,x,y)
            q+=boss
            q=diff(q,cylinder('z',h-1.42,h+1.5,.45,x,y),cylinder('z',h+.72,22.0,.83,x,y))
            screw=cylinder('z',h-1.29,h+.73,.42,x,y)+(cylinder('z',h+.72,h+1.18,.78,x,y)-cylinder('z',h+.92,h+1.22,.40,x,y,6))
            add(other+' screw '+str(j),screw,'steel')
        add(other,q.trim_by_plane([0,0,1],h+.008),'al')
        put(n,q.trim_by_plane([0,0,-1],-h+.008))
    land=B(-2.42,-.87,12.68,15.28,-2.52,-1.00)
    put('machined chassis tie',diff(get('machined chassis tie')-B(-2.5,-.86,12.6,15.33,-1.,2.2)+land,cylinder('z',-3.2,-.90,.46,-1.25,13.97),cylinder('z',-3.2,-2.50,.78,-1.25,13.97)))
    put('front metal frame',diff(get('front metal frame')-land+B(-2.28,-.87,13.0,15.05,-1.,.48),cylinder('z',-1.1,.08,.43,-1.25,13.97),B(-2.5,-.86,12.6,15.33,-2.55,-1.)))
    split('front metal frame','head upper casting',0.,[(-13.12,13.73),(-13.12,-13.73)])
    q=get('pivot fork and idler bridge')+B(16.39,17.02,-13.29,-12.66,-7.71,15.35)
    for zl,zh in [(-7.64,-7.28),(9.22,9.66),(14.9,15.34)]:q+=B(14.67,17.02,-13.29,-12.67,zl,zh)
    q+=B(14.06,16.90,-14.34,-13.96,14.90,15.34)+B(16.59,17.01,-14.13,-12.76,14.90,15.34)
    put('pivot fork and idler bridge',q-cylinder('z',-8.8,-6.68,.43,15.5,-13.05))
    split('pivot fork and idler bridge','idler top cap',11.03,[(15.60,-13.0)])
    split('pivot fork and idler bridge','pivot upper cap',-.25,[(15.58,-12.96)])
    # These crown sections form one machinable rotor around its through bore.
    for j,a in enumerate((15,135,255)):
        yc=-8.68*sin(radians(a));zc=8.68*cos(radians(a))
        hole=cylinder('x',-11.82,-8.82,.32,yc,zc)
        face=cylinder('x',-11.82,-11.38,.56,yc,zc)
        put('blind track plate',diff(get('blind track plate'),hole,face))
        put('eject return face crown',diff(get('eject return face crown'),hole))
        q=cylinder('x',-11.73,-11.38,.53,yc,zc)-cylinder('x',-11.76,-11.55,.28,yc,zc,6)
        add('crown clamp screw '+str(j),q+cylinder('x',-11.38,-8.90,.30,yc,zc),'steel','cam')
    # Steel plate lugs take torque; three flush axial fasteners retain the bronze rim.
    for j,a in enumerate((15,135,255)):
        yc=-11.50*sin(radians(a));zc=11.50*cos(radians(a))
        bore=cylinder('x',-11.81,-8.51,.33,yc,zc)
        put('blind track plate',diff(get('blind track plate'),bore,cylinder('x',-11.81,-11.44,.52,yc,zc)))
        put('wheel 108',get('wheel 108')-bore)
        add('rim clamp screw '+str(j),(cylinder('x',-11.755,-11.44,.50,yc,zc)-cylinder('x',-11.80,-11.58,.26,yc,zc,6))+cylinder('x',-11.44,-8.60,.31,yc,zc),'steel','cam')
    # D-shaped torque seats with a continuous flat to the shaft end.
    for name,shaft,ax,c,flat in [('motor bevel','coupler journal','x',(10.10,15.),B(-5.,-2.6,10.61,10.88,14.23,15.77)),('worm bevel','worm shaft','y',(-6.41,15.),B(-5.90,-5.62,-7.7,8.82,14.23,15.77))]:
        q=get(shaft);k=0 if ax=='x' else 1
        bounds=get(name).bounding_box();lo,hi=bounds[k],bounds[k+3]
        seg=cylinder(ax,lo,hi,.72,*c)^flat
        put(name,get(name)+seg);put(shaft,q-flat)
    put('worm thread',get('worm thread')+(cylinder('y',-3.8,3.8,.72,-6.41,15.)^B(-5.90,-5.62,-3.81,3.81,14.23,15.77)))
    return v
