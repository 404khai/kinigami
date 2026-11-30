from survey86 import *
b=book();names=[row[0] for tag in ['yaw_fixed','yaw_turn'] for row in json.load(open('catalog-reserves79.json'))[tag]]
tar={n:v for n,v in pose(b,'LOCK',0,0,selector=59).items() if n not in names and not n.startswith(('clamshell','fixed hinge link','turn fork'))}
ls=[]
for dg in np.arange(-24,24.1,2):
 hits=[]
 for theta in [-15,0,15]:
  s={k:b[k][0].translate(-PIV).rotate([0,0,dg+(theta if b[k][1]=='yaw' else 0)]).translate(PIV) for k in names}
  hits+=contacts(s,tar)
 ls.append((sum(v for v,n,k in hits),dg,sorted(hits,reverse=True)[:2]))
print(sorted(ls)[:7])
