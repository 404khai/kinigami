from survey90 import *
def main():
 b=book();board=['controller board incl LDO SWD','BMD antenna air reserve'];N=['parking motor bridge','yaw H-bridge','bus connector','fourth H bridge'];others=[(n,loc(q,-PCB)) for n,(q,g,*_) in b.items() if g!='guest' and n not in N+['pcb lid','pcb cassette','clamshell 0','clamshell 1']]
 fixed=[(n,q.translate([0,0,-1.22]) if n in board else q) for n,q in others];FB=np.array([bb(q) for n,q in fixed]);pool={}
 for n in N:
  q=loc(b[n][0],-PCB);B=bb(q);mid=(B[3:]+B[:3])/2;cs=[]
  for rot in [(0,0,0),(0,90,0),(90,0,0),(0,0,90),(90,0,90),(90,90,0)]:
   v=q.translate(-mid).rotate(rot);ab=bb(v)
   for x,y,z in product(np.unique(np.r_[np.arange(-36.7,-14.7,.50),mid[0]+np.arange(-.48,.49,.16)]),np.unique(np.r_[np.arange(16.3,22.9,.40),mid[1]+np.arange(-.48,.49,.16)]),np.unique(np.r_[np.arange(-7.8,8.4,.40),mid[2]+np.arange(-.48,.49,.16)])):
    d=np.array([x,y,z]);U=ab+np.tile(d,2)
    if U[0]<-37.45 or U[3]>-15.16 or U[1]<16.14 or U[4]>22.81 or max(abs(U[[2,5]]))>8.23:continue
    ids=np.where(np.all(np.maximum(FB[:,:3]-U[3:],U[:3]-FB[:,3:])<.07,axis=1))[0]
    # Exclude boxlike electrical modules by their actual occupied volume.
    if any(fixed[i][0] in board+['coupler H-bridge','interface flex reserve','independent cutoff'] for i in ids):continue
    score=np.linalg.norm(d-mid)+int(any(rot))*.60
    cs.append((score,rot,d.tolist(),U.tolist(),ids))
  cs.sort(key=lambda r:r[0]);P=[]
  for cost,rot,d,U,ids in cs:
   z=q.translate(-mid).rotate(rot).translate(d)
   if any(z.min_gap(fixed[i][1],.07)<.068 for i in ids):continue
   P.append((cost,rot,d,np.array(U))); 
   if len(P)>=220:break
  pool[n]=P;print(n,len(P),P[0][:3] if P else '',flush=True)
 def dfs(i,used):
  if i==len(N):return used
  n=N[i]
  for cost,rot,d,U in pool[n]:
   if any(max(np.maximum(U[:3]-v[3:],v[:3]-U[3:]))<.07 for _,_,_,v in used):continue
   r=dfs(i+1,used+[(n,rot,d,U)])
   if r:return r
 result=dfs(0,[])
 if result:print({n:[a,d] for n,a,d,u in result},flush=True)
if __name__=='__main__':main()
