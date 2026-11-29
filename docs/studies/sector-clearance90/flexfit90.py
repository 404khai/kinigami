from survey90 import *
def main():
 b=book();n='interface flex reserve';q=loc(b[n][0],-PCB);v=bb(q);mid=(v[:3]+v[3:])/2;Q=q.translate(-mid)
 obs={k:loc(m,-PCB) for k,(m,g,*_) in b.items() if n!=k and g!='guest'};N=list(obs);B=np.array([bb(z) for z in obs.values()]);best=999;win=None
 for rot in [(0,0,0),(90,0,0),(0,90,0),(0,0,90),(90,0,90),(90,90,0)]:
  Z=Q.rotate(rot);v=bb(Z)
  for y,z in product(np.arange(16.1,22.82,.32),np.arange(-8.2,8.24,.32)):
   for x in np.arange(-37.45,-15.16,.5):
    p=np.array([x,y,z]);U=v+np.tile(p,2);c=sum((p-mid)**2)+int(any(rot))
    if c>=best or U[0]<-37.46 or U[3]>-15.14 or U[1]<16.1 or U[4]>22.82 or max(abs(U[[2,5]]))>8.25:continue
    ids=np.where(np.all(np.maximum(B[:,:3]-U[3:],U[:3]-B[:,3:])<.07,axis=1))[0]
    if any(b[N[i]][2]=='electronics' or N[i]=='BMD antenna air reserve' for i in ids):continue
    F=Z.translate(p)
    if not any(F.min_gap(obs[N[i]],.07)<.065 for i in ids):best=c;win=(rot,p.tolist());print(win,flush=True)
if __name__=='__main__':main()
