from audit import *
def bounds_hit(q,r):
    a,b=q.bounding_box(),r.bounding_box()
    return all(min(a[i+3],b[i+3])-max(a[i],b[i])>1e-8 for i in range(3))
def ov(q,r):
    if not bounds_hit(q,r):return 0.
    m=q^r;assert m.status().name=='NoError';return round(max(0,m.volume()),8)
def controls():
    rows=[]
    for t in (0,7.5,15,30,45,67.5,90):
        p=poses(t,0)
        for a in (0,120,240):
            n='dog and axial pin '+str(a);q=posed(n,p);r=posed('blind track plate',p)
            for d in (-.12,.12):
                v1=q.translate([0,-sin(radians(a))*d,cos(radians(a))*d]);rows.append([t,n,d,ov(v1,r)])
        for d in (-.20,.20):
            q=union([posed(n,p) for n in names if v[n][2]=='eject']).translate([d,0,0])
            rows.append([t,'fork X',d,*[ov(q,posed(n,p)) for n in ('eject return face crown','eject driving face crown')]])
    regs=[]
    for t,roll in product([0,45,45.5,50,60,75,90],[-3,0,3]):
        tail=rx(v['tail with three V keys'][0],roll).translate([-38.5-max(0,ej(t)-.05),0,0]);p=poses(t,0)
        regs.append([t,roll,*[ov(tail,posed(n,p)) for n in ('funnel and three dog guides','dog and axial pin 0','ejector fork and pins')],posed('funnel and three dog guides',p).min_gap(tail,9.)])
    held=[]
    for t in (45,45+.05*45/5.5,46,67.5,90):
        held.append([t,ov(posed('ejector fork and pins',poses(t,0)),v['tail with three V keys'][0].translate([-38.5,0,0]))])
    save('controls',forced_flank_overlaps=rows,registered_roll=regs,stationary_guest=held,notes='Displacements are forced with cam held. Positive volume establishes a geometric stop, not a contact force. Registered guest starts moving only after 0.05 mm of disk take-up; no credit for independent release, authorization, pose correction, velocity, or load.')
if __name__=='__main__':controls()
