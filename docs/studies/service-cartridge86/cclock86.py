from survey86 import *
b=book();q=pose(b,'LOCK',0,0)
ns=[n for n in b if n.startswith(('selector ','cam spindle','planet','cam carrier','stop cam drive','stop closed','sleeve closed','draw closed')) or n.endswith(('slider shoe',' follower','follower guide 0','follower guide 1'))];obs={n:v for n,v in q.items() if n not in ns and n not in ['clamshell 0','clamshell 1'] and not n.endswith('return fork')};rows=[]
for a in np.arange(-12,15,.5):
 m={n:loc(q[n],a) for n in ns};h=contacts(m,obs);rows.append((round(sum(i[0] for i in h),6),a,h[:2]))
print(sorted(rows)[:12])
