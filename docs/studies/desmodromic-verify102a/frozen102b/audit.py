from package import *
from pathlib import Path
from itertools import combinations,product
import json,sys,os
O=Path(os.getenv('OUT','.')); O.mkdir(exist_ok=True,parents=True)
def save(n,**d):
    (O/(n+'.json')).write_text(json.dumps(dict(label='exploratory',**d),sort_keys=True,indent=1,allow_nan=False)+'\n')
v=book();names=list(v);Q=[v[n][0] for n in names];grp=[v[n][2] for n in names]
bounds=np.array([q.bounding_box() for q in Q])
corners=np.array([list(product(*zip(b[:3],b[3:]))) for b in bounds]);N=len(Q)
def acmat(p):return np.array([p[k] for k in grp])
def bb(ms):
    w=corners@ms[:,:3,:3].transpose(0,2,1)+ms[:,None,:3,3]
    return w.min(1),w.max(1)
@lru_cache(130000)
def overlap(i,j,rt):
    r=np.array(rt).reshape(3,4)
    bj=Q[j].transform(r)
    a,b=Q[i].bounding_box(),bj.bounding_box()
    if any(min(a[k+3],b[k+3])-max(a[k],b[k])<1e-8 for k in range(3)):return 0.
    q=Q[i]^bj
    volume=q.volume()
    assert np.isfinite(volume) and q.status().name=='NoError'
    return round(max(volume,0),8)
def iv(A):
    inv=I.copy();inv[:3,:3]=A[:3,:3].T;inv[:3,3]=-inv[:3,:3]@A[:3,3];return inv
def hits(A,B=None):
    internal=B is None
    if internal:B=A
    a,aa=bb(A);b,bb_=bb(B)
    mask=(np.minimum(aa[:,None,:],bb_[None,:,:])-np.maximum(a[:,None,:],b[None,:,:])>1e-8).all(-1)
    if internal:mask=np.triu(mask,1)
    rows=[];ij=np.argwhere(mask)
    for i,j in ij:
        r=(iv(A[i])@B[j])[:3,:].round(11)
        val=overlap(i,j,tuple(r.ravel()))
        if val>1e-7:rows.append([names[i],names[j],val])
    return rows,len(ij)
TH=sorted(set(np.arange(0,91,5.).tolist()+[.625,14.75,15.25,44.75,45.25,45+.05*45/5.5,67.5,89.75]))
YS=[-15.,-7.5,0.,7.5,15.]
def audit(mode):
    data=[];peak={}; cnt=0
    for t in TH:
        if mode=='internal':
            poseset=[(y,None,None) for y in YS]
        else:poseset=list(product(YS,YS,[0.,15.,30.,45.,67.5,90.]))
        for y,gy,gt in poseset:
            A=acmat(poses(t,y))
            B=None if gy is None else reg(t,gy)@acmat(poses(gt,gy))
            rows,n=hits(A,B);cnt+=n
            data.append([t,y,gy,gt,n,rows])
            for n,m,vol in rows:
                k=n+' | '+m
                if k not in peak or vol>peak[k][0]:peak[k]=[vol,t,y,gy,gt]
        print(mode,t,len(peak),overlap.cache_info(),flush=True)
    save(mode,names=names,units='mm, degrees, mm3',rows_format='theta,host_yaw,guest_yaw,guest_theta,aabb_candidates,all_positive_overlaps (unlisted pairs <=1e-7 mm3 incl touching)',poses=data,peak_pairs=peak,evaluations=len(data)*(N*(N-1)//2 if mode=='internal' else N*N),aabb_candidates=cnt,distinct_narrow_queries=overlap.cache_info().misses)
def posed(n,p):return v[n][0].transform(p[v[n][2]][:3])
def gap(a,b,p,lim=2):
    q,r=posed(a,p),posed(b,p)
    for search in (.07,.35,lim):
        actual=q.min_gap(r,search)
        if actual<search-1e-9:break
    return round(actual,10),round(max(0,(q^r).volume()),10)
def fits():
    results={}
    def lane(a,b,d):
        rows=[[t,y,*gap(a,b,poses(t,y))] for t,y in d]
        results[a+' | '+b]=dict(samples=rows,min_gap=min(r[2] for r in rows),max_mm3=max(r[3] for r in rows))
    for a,b in [('worm thread','wheel 108'),('worm bevel','motor bevel')]:
        lane(a,b,[(float(t),0) for t in np.linspace(0,360/108,33)])
    for a,b in [('yaw pinion','yaw compound wheel'),('yaw compound pinion','yaw output wheel')]:
        lane(a,b,[(0,float(y)) for y in np.linspace(-15,15,65)])
    for a,b in [('dog and axial pin 0','blind track plate'),('service follower 1','eject driving face crown'),('service follower 1','eject return face crown'),('service follower -1','eject driving face crown'),('service follower -1','eject return face crown')]:
        lane(a,b,[(float(t),0) for t in np.arange(0,90.01,1)])
    for a,b in [('worm shaft','worm bush 0'),('worm shaft','worm bush 1'),('coupler journal','coupler bush'),('yaw spindle','pivot top bush'),('idler journal','idler top bush'),('wheel 108','front metal frame'),('coupler motor','upper cover'),('yaw motor','lower cover'),('PCB','cell'),('blind track plate','cam front sleeve'),('drum rear journal','cam rear sleeve')]:
        lane(a,b,[(t,0) for t in (0,.625,15,30,45,67.5,90)])
    for a,b in [('worm bevel','wheel 108'),('front metal frame','blind track plate')]:lane(a,b,[(float(t),0) for t in np.linspace(0,90.,91)])
    save('fits',details=results)
if __name__=='__main__':
    if sys.argv[1]=='fits':fits()
    else:audit(sys.argv[1])
