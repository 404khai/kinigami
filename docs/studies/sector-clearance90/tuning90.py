from survey90 import *
def main():
 b=book()
 yaw=[b[k][0].translate(-PIV).rotate([0,0,a]).translate(PIV) for k in b if k.startswith('yaw 114T') for a in [-15,0,15]]
 sel=['selector ring case','selector 0615/06-1','draw closed cam','stop closed cam'];C=np.array([-20.97,0,0]);P=[mesh(b[n][0]) for n in sel]
 top=[]
 for x,r,z in product(np.arange(-1,.21,.2),np.arange(-.8,.41,.20),[-.5,-.25,0,.25,.5]):
  off=np.r_[x,yz(r,SCLOCK)+yz(z,SCLOCK+90)];rad=max(max(np.linalg.norm(v+off-C,axis=1)) for v in P)
  if rad>29.80:continue
  bad=False;ming=.3
  for n in sel:
   q=b[n][0].translate(off)
   for y in yaw:
    d=q.min_gap(y,.3);ming=min(ming,d)
    if d<.17:bad=True;break
   if bad:break
  if not bad:top.append((round(rad,3),round(ming,3),off.round(3).tolist(),[x,r,z]))
 print(sorted(top)[:8],flush=True)
if __name__=='__main__':main()
