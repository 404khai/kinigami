"""Second layout, displacing whole components, not clipping the cell/PCB or tooth stock."""
from solids import *
def refit(v):
    def get(n):return v[n][0]
    def put(n,q):v[n]=(q,*v[n][1:])
    def shift(n,*xyz):put(n,get(n).translate(xyz))
    for n in ['cell','cell cradle','PCB','MCU and driver packages','PCB standoffs']:shift(n,0,0,-7.05)
    for n in ['coupler motor','coupler motor saddle','coupler bush','coupler journal','motor bevel','worm bevel']:shift(n,0,1.0,0)
    put('worm shaft',cylinder('y',-7.60,7.02,.72,WX,WZ))
    put('coupler journal',get('coupler journal').trim_by_plane([-1,0,0],6.8))
    # Two U-shaped casting pockets around rotating gear envelopes, not a claim for the remaining ligaments.
    q=get('front metal frame')
    q-=B(-8.10,-6.85,4.7,13.1,12.9,17.2)
    q+=B(-8.05,-6.88,6,13.2,13,17)-cylinder('x',-8.2,-6.7,1.35,8.4,WZ)
    q-=cylinder('y',-3.90,3.90,1.84,WX,WZ)
    q-=cylinder('y',5.9,7.1,2.78,WX,WZ)
    q-=cylinder('x',WX-.64,WX+.65,13.83)
    q-=cylinder('x',-12.545,-11.145,13.09)
    q-=cylinder('x',-12.51,-11.20,13.41)
    put('front metal frame',q)
    put('cam front sleeve',diff(get('cam front sleeve'),cylinder('y',-3.90,3.90,1.84,WX,WZ),cylinder('y',5.9,7.1,2.78,WX,WZ)))
    # Rear-grounded fixed fork rail, beyond the rotating journal end
    put('fork slide and rear bridge',union([B(-8.62,-.20,y,Y,3.8,5.6) for y,Y in ((-.99,-.75),(.75,.99))]+[B(-.46,-.20,-1,5.8,3.8,5.6),B(-.46,-.20,5.2,5.8,4,12.2),B(-1.50,-.20,4.5,5.8,10.5,12.2)]))
    from package import YM,ID,AX,shellcs
    put('pivot fork and idler bridge',diff(get('pivot fork and idler bridge'),cylinder('z',8.8,16.4,.88,*ID),cylinder('z',11.63,12.66,1.75,*YM)))
    put('yaw readhead',B(15.40,16.80,-5.4,-3.90,14.34,15.12))
    # Remap full harness paths to the lower deck, insulated wire radius unchanged.
    for n,pp in [('motor harness',[(12.2,8.4,15),(13.3,9.8,15),(13.3,10.4,-9.5),(9.,6.,-10.15)]),('yaw harness',[(YM[0],YM[1],-7.7),(9,-11,-8.4),(9,-10.5,-9.8),(8,-6,-10.45)]),('sensor harness',[(16.2,-5.1,15.0),(17.7,-7.3,15.35),(17.8,-9.7,10.85),(17.0,-10.4,1),(14.6,-10.3,-9.4),(7,-6,-10.45)]),('switch harness',[(-2.6,2.5,3),(.1,6.2,3),(.4,11.8,2),(.4,11.8,-10),(0,6,-10.55)]),('cell leads',[(11.8,8,-15.55),(12.5,8.8,-14.05),(10,9.2,-10.05),(9,6,-10.45)]),('head harness',[(-11.,-14.2,3),(-6.8,-14.3,3),(-2.2,-13.0,-9),(-4.6,-6.,-10.15)])]:
        hubs=[M.sphere(.26,12).translate(p) for p in pp]
        put(n,union([M.batch_hull([a,b]) for a,b in zip(hubs,hubs[1:])]))
    def cover(shrink):
        i=shrink
        base=extrax(shellcs(16.9-i,-21.0+i,20.30-i,4.8-.4*i),-16.05+i,31.50-2*i)
        return union([base,cylinder('z',-8.95+i,16.9-i,7.65-i,AX,0),B(12,19.85-i,-16.3+i,1,-8.95+i,16.9-i)])
    shell=diff(cover(0),cover(.85),cylinder('x',-16.2,-15.05,14.22),B(13.4,24,-8.7,8.7,-6.03,6.90))
    # Bosses tied to shell sides; through-holes for driver bits (not just line of sight)
    for i,(x,y) in enumerate([(-7.5,15.80),(-7.5,-15.80),(4.0,15.80),(4.0,-15.80)]):
        post=cylinder('z',-3.3,3.8,1.20,x,y)-cylinder('z',-3.4,3.9,.65,x,y)
        shell+=post;shell-=cylinder('z',2.6,22,1.18,x,y);shell-=cylinder('z',-3.4,2.61,.65,x,y)
        put('cover screw '+str(i),cylinder('z',-2.8,2.61,.60,x,y)+(cylinder('z',2.60,3.60,1.12,x,y)-cylinder('z',3.10,3.65,.60,x,y,6)))
    put('upper cover',shell.trim_by_plane([0,0,1],.025))
    put('lower cover',shell.trim_by_plane([0,0,-1],.025))
    # Indexed flats transfer rotation at dissimilar-material interfaces. Stock is
    # reassigned, not counted twice. Bronze press-fit/screw ratings remain unknown.
    for shaft,gears,x,y,r in [('yaw spindle',['yaw output wheel','yoke'],AX,0,1.55),('idler journal',['yaw compound wheel','yaw compound pinion'],*ID,.84),('yaw motor journal',['yaw pinion'],*YM,.65)]:
        for n in gears:
            lo,hi=get(n).bounding_box()[2::3]
            seg=cylinder('z',lo,hi,r,x,y)^B(x+.7*r,x+r+.1,y-r-.1,y+r+.1,lo,hi)
            put(shaft,get(shaft)-seg);put(n,get(n)+seg)
    return v
