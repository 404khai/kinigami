from solids import *
from scipy.spatial.transform import Rotation
AX=15.3
ID=(13.50,-sqrt(7.20**2-1.80**2))
YM=(ID[0]-2.8,ID[1]-sqrt(5.76**2-2.8**2))
ST=(AX,0.)
def shellcs(w,b,t,c):
    return poly([(-w+c,b),(w-c,b),(w,b+c),(w,t-c),(w-c,t),(-w+c,t),(-w,t-c),(-w,b+c)])
def bevel_ctr(n,q,ax,r,u,v,lo,hi):return diff(q,cylinder(ax,lo,hi,r,u,v))
def gphase():
    # Involute tooth centres on local +X. Opposite pitch point is a tooth space.
    a=degrees(atan2(ID[1]-YM[1],ID[0]-YM[0]));b=degrees(atan2(-ID[1],AX-ID[0]))
    return a,a+180+5,b,b+180+3.75
@lru_cache(None)
def book():
    v=gen()
    def add(n,q,m,k='fixed'):v[n]=(q,m,k)
    def change(n,q):v[n]=(q,*v[n][1:])
    # Don’t double-count material where integral drive sections meet.
    change('wheel 108',v['wheel 108'][0].trim_by_plane([1,0,0],-11.15))
    change('dual flank drum',v['dual flank drum'][0].trim_by_plane([1,0,0],WX+.60))
    for name,shaft,ax,r,u,w,lo,hi in [('worm thread','worm shaft','y',.72,WX,WZ,-8,7),('worm bevel','worm shaft','y',.72,WX,WZ,-8,7),('motor bevel','coupler journal','x',.72,7.4,WZ,-12,-6)]:
        change(name,diff(v[name][0],cylinder(ax,lo,hi,r,u,w)))
    # Bronze plain journal bushings seated in a two-sided aluminum head frame.
    head=tube('x',-15.8,-12.55,12.20,14.15)+tube('x',-12.55,-11.21,13.41,14.15)
    add('cam front sleeve',tube('x',-12.50,-11.22,13.035,13.41),'bronze')
    # rear drum bearing is on an unperforated rear pilot beyond the pin travel
    add('drum rear journal',tube('x',-1.72,-.82,8,9.15),'bronze','cam')
    add('cam rear sleeve',tube('x',-1.69,-.85,9.19,9.60),'bronze')
    rear=tube('x',-1.69,-.85,9.60,11.0)
    for sy in (-1,1):
        head+=B(-13.2,-.88,min(sy*13.92,sy*14.48),max(sy*13.92,sy*14.48),-2.0,2.0)
        rear+=B(-1.69,-.88,min(sy*10.5,sy*14.48),max(sy*10.5,sy*14.48),-1,1)
    for k,(lo,hi) in enumerate([(-7.14,-4.05),(3.94,4.88)]):
        add('worm bush '+str(k),tube('y',lo,hi,.745,1.38,WX,WZ),'bronze')
        h=B(WX-2.25,WX+2.25,lo,hi,12.,17.2)-cylinder('y',lo-.1,hi+.1,1.38,WX,WZ)
        arm=B(-14.45,WX-1.7,lo,hi,12.0,13.1)
        head+=h+arm
    add('coupler bush',tube('x',-8.05,-6.88,.745,1.35,7.4,WZ),'bronze')
    head+=B(-8.05,-6.88,5.0,14.45,13.,17.0)-cylinder('x',-8.1,-6.75,1.35,7.4,WZ)
    head+=B(-8.05,-6.88,13.0,14.45,1.5,15.5)
    add('front metal frame',head+rear,'al')
    add('coupler motor saddle',diff(B(-6.78,-3.78,4.3,14.47,11.75,18.25),cylinder('x',-7,-3.6,3.04,7.4,WZ)),'al')
    # rotation about Z: 12:36, 12:48. No angular motion credited to an X-axis bearing.
    p1,g1,p2,g2=gphase()
    for n,teeth,(x,y),z,h,ph,grp,r in [
        ('yaw pinion',12,YM,11.69,.90,p1,'yawMotor',.65),('yaw compound wheel',36,ID,11.69,.90,g1,'idler',.84),
        ('yaw compound pinion',12,ID,13.15,1.0,p2,'idler',.84),('yaw output wheel',48,ST,13.15,1.0,g2,'yaw',1.55)]:
        q=toothed(teeth,.24,.025).rotate(ph).extrude(h).translate([x,y,z])
        add(n,q-cylinder('z',z-.05,z+h+.05,r,x,y),'bronze' if teeth>12 else 'steel',grp)
    add('yaw motor',cylinder('z',-7.7,11.3,3,*YM),'motor')
    add('yaw motor journal',cylinder('z',11.3,13,.65,*YM),'steel','yawMotor')
    add('idler journal',cylinder('z',9.0,16.2,.84,*ID),'steel','idler')
    add('yaw spindle',cylinder('z',-8.25,14.4,1.55,*ST),'steel','yaw')
    supports=[]
    for n,(x,y),lo,hi,ri,ro in [('pivot bottom',ST,-7.8,-6.0,1.59,3.00),('pivot top',ST,8.5,10.2,1.59,3.00),('idler bottom',ID,9.18,10.66,.87,1.50),('idler top',ID,14.80,16.08,.87,1.50)]:
        add(n+' bush',tube('z',lo,hi,ri,ro,x,y),'bronze')
        supports.append(diff(B(x-ro-1,x+ro+.6,-14.5,y+ro+.55,lo,hi),cylinder('z',lo-.1,hi+.1,ro,x,y)))
    support=union(supports+[B(11.4,12.38,-14.52,-13.25,-7.8,16.08)])
    support=diff(support,cylinder('z',-7.95,11.37,3.04,*YM),cylinder('z',9.12,10.70,1.5,*ID))
    add('pivot fork and idler bridge',support,'al')
    add('yaw motor clamp',diff(B(YM[0]-3.3,YM[0]+3.3,-15.75,YM[1]+3.3,-3.4,-2.1),cylinder('z',-3.5,-2.0,3.04,*YM)),'al')
    q=cylinder('z',-5.9,6.35,4.10,*ST)+B(14.9,21.0,-3.75,3.75,-4.9,4.9)+cylinder('x',20.5,22.5,7.40)
    add('yoke',diff(q,cylinder('z',-9,15,1.55,*ST)),'al','yaw')
    tail=cylinder('x',22.05,22.50,11.63)+cylinder('x',22.5,24,8.95,r2=7.45)+cylinder('x',24,25.9,5.40)+cylinder('x',25.9,27.4,6.80)+cylinder('x',27.4,27.7,6.80,r2=6.50)
    tail=diff(union([tail]+[key(a) for a in (60,180,300)]),cylinder('x',21.9,22.50,7.40))
    add('tail with three V keys',tail,'steel','yaw')
    add('cell',B(-6.5,12.5,-8,8,-12.5,-7),'cell')
    add('PCB',B(-6.0,12.0,-8,8,-6,-4.4),'fr4')
    add('cell cradle',diff(B(-6.91,12.91,-8.41,8.41,-13,-8.1),B(-6.56,12.56,-8.06,8.06,-12.57,-7.9)),'pa')
    add('PCB standoffs',union([cylinder('z',-6.98,-6,.48,x,y) for x in (-5,11) for y in (-7,7)]),'pa')
    add('MCU and driver packages',B(-4,5.5,-6.5,-1,-4.4,-3.2)+B(5.8,10.5,1.2,5.2,-4.4,-3.3),'ic')
    # Optical readheads / flags; explicit envelopes, no detection or seating claim.
    for n,coords in [('cam optical head',(-11.9,-10.3,-14.6,-13.8,2.2,4.1)),('fork end switch',(-3.6,-1.5,1.10,2.6,2.,4.0)),('yaw readhead',(15.1,16.8,-6.9,-5.95,12.75,14.45))]:
        add(n,B(*coords),'ic')
    for n,points in [('head harness',[(-11.0,-14.2,3),(-6.8,-14.3,3),(-4.6,-9.4,-2),(-4.6,-6,-3.1)]),('motor harness',[(12.2,7.4,15),(12.9,8.0,15),(12.9,9.0,-2),(9.,6.,-3.1)]),('yaw harness',[(YM[0],YM[1],-7.7),(9.,-10.,-8),(9.,-8.7,-3.4),(8.,-6.,-3.4)]),('sensor harness',[(15.6,-6.5,12.8),(12.7,-9.0,11),(9.5,-9,-3.1),(8,-6,-3.4)]),('switch harness',[(-2.6,2.5,3),(-4.2,7.8,3),(-3.,7.5,-3.5)]),('cell leads',[(11.8,8,-8.5),(12.5,8.8,-7),(10,8.7,-3),(9,6,-3.4)])]:
        hubs=[M.sphere(.26,12).translate(p) for p in points]
        add(n,union([M.batch_hull([a,b]) for a,b in zip(hubs,hubs[1:])]),'wire')
    # Complete outer clamshell, tail swing opening and mating face opening
    shell=extrax(shellcs(16.2,-15.45,19.65,5.8),-16.05,31.50)-extrax(shellcs(15.35,-14.60,18.80,5.3),-15.20,29.80)
    shell=diff(shell,cylinder('x',-16.2,-15.05,12.25),B(14.4,15.6,-9.0,9.0,-5.8,6.8))
    screws=[]
    for i,(x,y) in enumerate([(-13.85,14.75),(-13.85,-14.75),(9.1,14.75),(8.3,-14.75)]):
        post=cylinder('z',-3.3,3.8,1.52,x,y)-cylinder('z',-3.4,3.9,.65,x,y)
        shell+=post
        # heads embedded in counterbores; cylindrical fastener stock incl hex key seat
        shell-=cylinder('z',2.6,20,1.18,x,y)
        screws.append(cylinder('z',-2.8,2.61,.60,x,y)+(cylinder('z',2.60,3.60,1.12,x,y)-cylinder('z',3.10,3.65,.60,x,y,6)))
    add('upper cover',shell.trim_by_plane([0,0,1],.025),'pa')
    add('lower cover',shell.trim_by_plane([0,0,-1],.025),'pa')
    for i,q in enumerate(screws):add('cover screw '+str(i),q,'steel')
    for n,(q,m,k) in v.items():assert q.status().name=='NoError' and q.volume()>0,n
    from refit import refit
    from facecam import replace
    from mounts import add as mounts
    from newhead import do
    from bays import fit
    from split102 import work
    from seats import seat
    return seat(work(fit(do(mounts(replace(refit(v)))))))
I=np.eye(4)
def T(x,y,z):
    q=I.copy();q[:3,3]=[x,y,z];return q
def R(ax,a,p):
    c=I.copy();c[:3,:3]=Rotation.from_euler(ax,a,degrees=True).as_matrix();c[:3,3]=np.array(p)-c[:3,:3]@p;return c
def poses(t,y):
    d=rad(t)-5.5
    p=dict(fixed=I,cam=R('x',t,[0,0,0]),worm=R('y',(108*t)%360,[-6.41,0,WZ]),coupler=R('x',(108*t)%360,[0,10.1,WZ]),eject=T(-ej(t),0,0),yaw=R('z',y,[AX,0,0]),idler=R('z',-4*y,[*ID,0]),yawMotor=R('z',12*y,[*YM,0]))
    for a in (0,120,240):p['dog'+str(a)]=T(0,-d*sin(radians(a)),d*cos(radians(a)))
    return p
def reg(t,y,follow=True):
    # Tail is held registered, NOT guest chassis. Guest body takes inverse own-joint transform.
    return T(-38.5-(max(0,ej(t)-.05) if follow else 0),0,0)@R('z',-y,[AX,0,0])
