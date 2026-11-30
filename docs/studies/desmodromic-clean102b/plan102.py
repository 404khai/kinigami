from copy import deepcopy
from sequence import divide,traps
def trace(g,names):
    g=deepcopy(g)
    proc=[('machined chassis tie','PCB standoffs'),('eject driving face crown','eject return face crown','drum rear journal','crown strap 40','crown strap 220'),('yaw motor','yaw motor journal'),('head upper casting','cam optical head','coupler motor saddle'),('pivot fork and idler bridge','yaw motor clamp'),('idler top cap','yaw readhead'),('fork slide and rear bridge','fork end switch'),('coupler motor','coupler journal'),('PCB','MCU and driver packages')]
    bound={}
    def thread(a,b,k):
        bound[a]=[b,k];rev=('+' if k[0]=='-' else '-')+k[1:]
        for d,w in g.items():
            if d!=k:w[a].append(b)
            if d!=rev:w[b].append(a)
    for a,b,k in [('guide screw','head upper casting','+X'),('head upper casting screw 0','front metal frame','+Z'),('head upper casting screw 1','front metal frame','+Z'),('frame screw 0','front metal frame','-Z'),('frame screw 1','pivot fork and idler bridge','-Z'),('pivot upper cap screw 0','pivot fork and idler bridge','+Z'),('idler top cap screw 0','pivot upper cap','+Z'),('service follower 1','ejector fork and pins','+Z'),('service follower -1','ejector fork and pins','-Z')]+[('crown clamp screw '+str(j),'eject return face crown','-X') for j in range(3)]+[('rim clamp screw '+str(j),'wheel 108','-X') for j in range(3)]+[('cover screw '+str(j),'lower cover','+Z') for j in range(4)]:thread(a,b,k)
    members=set(names);first=[]
    for n,d in [(f'cover screw {i}','+Z') for i in range(4)]+[('upper cover','+Z'),('lower cover','-Z'),('cell leads','+Y'),('cell cradle','-Z'),('cell','-Z')]:
        blocked=sorted(set(g[d][n])&members)
        first.append(dict(moving=n,direction=d,blockers=blocked))
        if not blocked:members.remove(n)
    seq=divide(g,sorted(members),proc)
    return dict(service_first=first,bench_tree=seq,trapped=traps(seq),procured_or_integral=proc,thread_envelope_axis=bound,method='Straight disjoint subassembly partition, actual back/front face shadow for translation to infinity. Reverse tree = assembly. Screw/free follower vs seated parent must translate on withdrawal axis. Thread turns, grip/tool holding and contact forces not modeled.')
