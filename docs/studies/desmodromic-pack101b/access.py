from audit import *
def bounds_hit(q,r):
    a,b=q.bounding_box(),r.bounding_box()
    return all(min(a[i+3],b[i+3])-max(a[i],b[i])>1e-8 for i in range(3))
def ov(q,r):
    if not bounds_hit(q,r):return 0.
    m=q^r;assert m.status().name=='NoError';return round(max(0,m.volume()),8)
def service():
    paths={}
    def check(label,moving,removed,dr,length,t=0,extras=None):
        p=poses(t,0);st={n:posed(n,p) for n in names if n not in removed+moving}
        mv={n:posed(n,p) for n in moving};mv.update(extras or {})
        pairs={};stats={}
        for n,q in mv.items():
            en=M.batch_hull([q,q.translate(np.array(dr)*length)])
            for m,r in st.items():
                if not bounds_hit(en,r):continue
                envelope=ov(en,r)
                if envelope<=1e-7:continue
                rows=[]
                for f in sorted(set([0.,.05,.12,.25,.5,1.,2.,3.,4.,6.,8.,10.,12.,15.,20.,24.,30.,length])):
                    if f>length:continue
                    val=ov(q.translate(np.array(dr)*f),r)
                    if val>1e-7:rows.append([f,val])
                pairs[n+' | '+m]=dict(hull=envelope,sampled_penetrations=rows)
        paths[label]=dict(moving=list(mv),removed=removed,axis=dr,mm=length,theta=t,collision_pairs=sum(bool(k['sampled_penetrations']) for k in pairs.values()),hull_only_unresolved=sum(not bool(k['sampled_penetrations']) for k in pairs.values()),pairs=pairs)
    fast=[n for n in names if n.startswith('cover screw')];bare=fast+['upper cover','lower cover']
    for i,(x,y) in enumerate([(-7.5,15.80),(-7.5,-15.80),(4.,15.80),(4.,-15.80)]):
        # start with actual bit seated in hex pocket; rest of tool above cover.
        bit=cylinder('z',3.14,4.40,.54,x,y,6)+cylinder('z',4.4,26,.93,x,y)
        check('bit withdrawal '+str(i),[],[],[0,0,1],21,extras={'hex bit':bit})
        check('screw removal '+str(i),[fast[i]],[],[0,0,1],24)
    check('upper clamshell', ['upper cover'],fast,[0,0,1],24)
    check('lower clamshell', ['lower cover'],fast,[0,0,-1],24)
    check('cell and cradle below',['cell','cell cradle'],bare+['cell leads'],[0,0,-1],23)
    check('PCB below after cell',['PCB','MCU and driver packages','PCB standoffs'],bare+['cell','cell cradle']+[n for n in names if 'harness' in n or n=='cell leads'],[0,0,-1],23)
    check('coupler motor aft',['coupler motor','coupler journal','motor bevel'],bare+['motor harness','coupler motor saddle'],[1,0,0],26)
    check('yaw motor down',['yaw motor','yaw motor journal','yaw pinion'],bare+['yaw harness','yaw motor clamp'],[0,0,-1],30)
    check('worm lateral',['worm thread','worm shaft','worm bevel','worm thrust collar 0','worm thrust collar 1'],bare, [0,-1,0],22)
    cam=[n for n in names if v[n][2]=='cam']
    check('front cassette negative X',cam+[n for n in names if n.startswith('dog and')]+['funnel and three dog guides','front metal frame','cam front sleeve','cam rear sleeve','ejector fork and pins'],bare,[-1,0,0],24)
    check('last cam onto ejector; reverse incidence +X',['ejector fork and pins'],[n for n in names if n not in cam+['ejector fork and pins']],[1,0,0],16)
    check('last cam onto ejector; reverse incidence -X',['ejector fork and pins'],[n for n in names if n not in cam+['ejector fork and pins']],[-1,0,0],16)
    check('dog installation inverse without plate',['dog and axial pin 0'],[n for n in names if n not in ['dog and axial pin 0','funnel and three dog guides']],[0,0,1],14)
    check('yaw spindle up',['yaw spindle'],bare+['yaw thrust collar'],[0,0,1],27)
    save('service',paths=paths,method='Finite actual stationary/moving solids; each pair broad-phased by full-path convex hull. Positive actual intersections are witnesses; hull-only candidates not cleared. Straight reverse is corresponding assembly path, not proof no alternative sequence exists.')
def controls():
    rows=[]
    for t in (0,7.5,15,30,45,67.5,90):
        p=poses(t,0)
        for a in (0,120,240):
            n='dog and axial pin '+str(a);q=posed(n,p);r=posed('blind track plate',p)
            for d in (-.12,.12):
                v1=q.translate([0,-sin(radians(a))*d,cos(radians(a))*d]);rows.append([t,n,d,ov(v1,r)])
        for d in (-.20,.20):
            q=posed('ejector fork and pins',p).translate([d,0,0])
            rows.append([t,'fork X',d,*[ov(q,posed(n,p)) for n in ('eject return face crown','eject driving face crown')]])
    regs=[]
    for t,roll in product([0,45,45.5,50,60,75,90],[-3,0,3]):
        tail=rx(v['tail with three V keys'][0],roll).translate([-38.5-max(0,ej(t)-.05),0,0]);p=poses(t,0)
        regs.append([t,roll,*[ov(tail,posed(n,p)) for n in ('funnel and three dog guides','dog and axial pin 0','ejector fork and pins')],posed('funnel and three dog guides',p).min_gap(tail,9.)])
    held=[]
    for t in (45,45+.05*45/5.5,46,67.5,90):
        held.append([t,ov(posed('ejector fork and pins',poses(t,0)),v['tail with three V keys'][0].translate([-38.5,0,0]))])
    save('controls',forced_flank_overlaps=rows,registered_roll=regs,stationary_guest=held,notes='Displacements are forced with cam held. Positive volume establishes a geometric stop, not a contact force. Registered guest starts moving only after 0.05 mm of disk take-up; no credit for independent release, authorization, pose correction, velocity, or load.')
if __name__=='__main__':(service if sys.argv[1]=='service' else controls)()
