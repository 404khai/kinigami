"""Grounding stock; witness nominal mounting surfaces rather than a fixed pose."""
from solids import *
def seat(v):
    def get(n):return v[n][0]
    def put(n,q):v[n]=(q,*v[n][1:])
    def join(n,q):put(n,get(n)+q)
    def add(n,q):v[n]=(q,'steel','fixed')
    # Planar two-bolt keel, one shelf BELOW each threaded frame, never wrapped around a bearing.
    keel=union([B(-2.42,2.21,13.52,14.44,-2.52,-1.),B(1.25,2.25,-14.92,14.34,-2.52,-.96),B(1.25,2.25,-15.20,-14.40,-8.38,-.96),B(1.25,16.1,-15.20,-13.60,-8.50,-7.81),B(14.98,16.14,-14.32,-12.41,-9.31,-7.80)])
    for x,y,z in [(-1.25,13.97,-1.),(15.5,-13.05,-7.81)]:
        keel=diff(keel,cylinder('z',z-2,z+.15,.46,x,y),cylinder('z',z-2.5,z-1.5,.78,x,y))
    put('machined chassis tie',M(keel.to_mesh64()))
    join('head upper casting',B(-2.77,-2.63,12.99,13.36,13.60,14.0)+B(-11.68,-10.50,-14.65,-14.28,1.90,2.20))
    join('idler top cap',B(14.96,15.55,-5.09,-4.70,14.87,15.17))
    join('pivot fork and idler bridge',B(14.0,16.70,-13.10,-12.78,-3.35,-2.33))
    join('fork slide and rear bridge',B(-3.48,-1.65,.86,1.10,3.86,4.0))
    # Rear-access slide attachment, clamped to rear shoulder; axial disassembly.
    y,z=5.05,9.32
    join('fork slide and rear bridge',B(-.55,-.20,4.48,5.66,8.73,10.72))
    hole=cylinder('x',-1.71,-.10,.32,y,z)
    for n in ['fork slide and rear bridge','head upper casting']:put(n,get(n)-hole)
    add('guide screw',cylinder('x',-1.58,-.19,.30,y,z)+(cylinder('x',-.20,.12,.52,y,z)-cylinder('x',-.04,.16,.26,y,z,6)))
    # Tray locator rails on the lower lid. Lead disconnects sideways.
    for yy in (-7.82,7.82):
        join('lower cover',B(-1.95,15.35,yy-.31,yy+.31,-20.46,-20.05))
    # Clamshell joint closes around fixed transverse keys on the tie. No pull undercut.
    for s in [-1,1]:
        y,Y=sorted([s*13.76,s*16.72]);joint=B(1.28,2.18,y,Y,-1.29,.64)
        join('machined chassis tie',joint)
        y,Y=sorted([s*13.73,s*16.75]);relief=B(1.25,2.21,y,Y,-1.32,.67)
        for n in ['lower cover','upper cover']:put(n,get(n)-relief)
    # Four corner PCB stand-offs now attach to two side shelves, rather than the cell.
    for s in [-1,1]:
        y,Y=sorted([s*8.62,s*9.12]);rail=B(-1.56,15.55,y,Y,-13.64,-13.26)
        rail+=B(1.25,2.21,y,Y,-13.59,-.97)
        for x in [-1,15]:
            y0,y1=sorted([s*7.0,s*8.80])
            rail+=B(x-.27,x+.27,y0,y1,-13.64,-13.26)-get('PCB standoffs')
        join('machined chassis tie',rail)
    return v
