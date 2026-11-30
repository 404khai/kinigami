from newhead import *
from package import AX,YM,ID
SC=[(-2.0,16.48),(-2.0,-16.48),(5.2,16.1),(5.2,-16.48)]
def skin(i):
    w=17.04-i;front=-14.99+i
    a=22.30-i
    cs=poly([(front,-w),(a-.272*w,-w),(a,0),(a-.272*w,w),(front,w)])
    return cs.extrude(41.7-2*i).translate([0,0,-21.10+i])^M.sphere(29.82-i,96).translate([.80,0,-.25])
def wire(points):
    hubs=[M.sphere(.23,12).translate(p) for p in points]
    return union([M.batch_hull([a,b]) for a,b in zip(hubs,hubs[1:])])
def fit(v):
    def get(n):return v[n][0]
    def put(n,q):v[n]=(q,*v[n][1:])
    def add(n,q,m,k='fixed'):v[n]=(q,m,k)
    for n in ['cell','PCB','cell cradle','PCB standoffs','MCU and driver packages']:
        put(n,get(n).translate([4,0,0]))
    put('front metal frame',diff(get('front metal frame'),cylinder('x',-13.92,-11.795,12.28),get('machined chassis tie')))
    # Corner is remote from the pivot sleeve; trim the fixed bridge, not the rotating gears.
    q=get('pivot fork and idler bridge')
    for sign in (-1,1):
        normal=np.array([-1.,sign*.272,0]);q=q.trim_by_plane(normal.tolist(),-21.26/np.linalg.norm(normal))
    put('pivot fork and idler bridge',q)
    put('cam optical head',B(-11.7,-10.20,-14.95,-14.2,2.2,3.8))
    put('yaw readhead',B(15.0,16.35,-4.7,-3.40,14.38,15.28))
    routes=[
      ('motor harness','coupler motor',[(16.35,MY,15),(16.8,MY,15),(16.8,10,12),(16.8,9.5,-8.8),(15.1,7,-9.4),(15.1,6.8,-11.55)]),
      ('head harness','cam optical head',[(-10.35,-14.57,3.1),(-9.85,-14.57,3.1),(-9.3,-14.8,4.2),(.48,-14.77,4.2),(3.10,-15.83,4.2),(3.10,-15.83,-9.8),(3.10,-12.,-10),(3.10,-7.4,-10.0),(3.10,-7.4,-11.55)]),
      ('switch harness','fork end switch',[(-1.6,2.20,3.4),(-.95,2.2,3.4),(4.25,2.2,3.4),(4.25,6.6,3.4),(4.25,6.6,-10.0),(4.25,6.6,-11.55)]),
      ('yaw harness','yaw motor',[(YM[0],YM[1],-7.64),(YM[0],YM[1],-8.8),(10.5,-9.6,-9.55),(8.1,-7.3,-10.2),(8.1,-7.3,-11.55)]),
      ('sensor harness','yaw readhead',[(15.3,-3.7,15.17),(15.3,-3.7,15.8),(12.7,-3.7,16.7),(8.2,-7.1,16.7),(7.35,-8.1,11.1),(7.35,-8.1,-8.75),(6.7,-7.3,-9.7),(6.7,-7.3,-11.55)]),
      ('cell leads','cell',[(16.24,7.96,-16.73),(16.24,8.88,-16.73),(16.48,9.45,-12.15),(15.68,9.6,-10.1),(12.5,7.4,-9.7),(12.5,7.4,-11.55)])]
    for n,src,points in routes:
        q=wire(points)
        # Machine ends terminate flush on actual component and board faces.
        q=diff(q,get(src),get('PCB'))
        put(n,q)
    put('cell cradle',get('cell cradle')-cylinder('y',7.7,8.6,.31,16.24,-16.73))
    # Convex nested shells, open yoke throat through split, yaw-facing end
    # limited by inclined planes over both yaw signs, not carved against another Kin pose.
    shell=diff(skin(0),skin(.70),cylinder('x',-15.2,-14.08,14.18),B(13.4,24,-8.65,8.65,-6.35,6.95),B(18.25,24,-14.0,14.0,-11.82,11.82))
    for i,(x,y) in enumerate(SC):
        shell+=cylinder('z',-3.3,3.8,1.13,x,y)
        shell=diff(shell,cylinder('z',2.60,22,1.18,x,y),cylinder('z',-3.4,2.61,.65,x,y))
        put('cover screw '+str(i),cylinder('z',-2.80,2.61,.60,x,y)+(cylinder('z',2.60,3.60,1.12,x,y)-cylinder('z',3.10,3.65,.60,x,y,6)))
    put('upper cover',shell.trim_by_plane([0,0,1],.025));put('lower cover',shell.trim_by_plane([0,0,-1],.025))
    return v
