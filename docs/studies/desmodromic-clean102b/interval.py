"""Conservative sweep boxes over full intervals. No extrapolation of nominal zeroes."""
from audit import *
from math import *
def boxpts(l,h):return np.array(list(product(*zip(l,h))))
def circlebox(pts,i,o,lo,hi):
    j=(i+1)%3;k=(i+2)%3;u=pts-o;r=np.hypot(u[:,j],u[:,k]);a=np.degrees(np.arctan2(u[:,k],u[:,j]))+lo
    l=pts.min(0);h=pts.max(0)
    for z,b in [(j,0),(k,90)]:
        d0=np.cos(np.radians(a-b));d1=np.cos(np.radians(a+hi-lo-b))
        h[z]=o[z]+np.max(r*np.where((b-a)%360<=hi-lo,1,np.maximum(d0,d1)))
        l[z]=o[z]+np.min(r*np.where((180+b-a)%360<=hi-lo,-1,np.minimum(d0,d1)))
    return l,h
@lru_cache(None)
def swept(t,T,y,Y):
    a=[];b=[];p=poses(t,y);q=poses(T,Y)
    for k,pts in zip(grp,corners):
        if k in ('worm','coupler','cam','yaw','idler','yawMotor'):
            i,o,lo,hi=dict(worm=(1,[-6.41,0,WZ],108*t,108*T),coupler=(0,[0,10.1,WZ],108*t,108*T),cam=(0,[0,0,0],t,T),yaw=(2,[AX,0,0],y,Y),idler=(2,[*ID,0],-4*Y,-4*y),yawMotor=(2,[*YM,0],12*y,12*Y))[k]
            l,h=circlebox(pts,i,np.array(o,float),lo,hi)
        else:
            l=pts.min(0)+np.minimum(p[k][:3,3],q[k][:3,3]);h=pts.max(0)+np.maximum(p[k][:3,3],q[k][:3,3])
        a.append(l);b.append(h)
    return np.array(a)-2e-9,np.array(b)+2e-9
@lru_cache(None)
def guest(t,T,y,Y):
    l,h=swept(0,90,y,Y);a=[];b=[]
    for i,(L,H) in enumerate(zip(l,h)):
        if grp[i]=='yaw':u,w=bounds[i,:3].copy(),bounds[i,3:].copy() # registered tail, inverse rotation cancels
        else:u,w=circlebox(boxpts(L,H),2,np.array([AX,0.,0.]),-Y,-y)
        a.append(u+[-38.5-max(0,ej(T)-.05),0,0]);b.append(w+[-38.5-max(0,ej(t)-.05),0,0])
    return np.array(a)-2e-9,np.array(b)+2e-9
def run():
    result={}
    for mode in ('internal','registered'):
        cells=[];counts=np.zeros((N,N),int);ts=sorted(set([0,15,30,45,45+.05*45/5.5,60,75,90]+list(range(0,91,3))))
        yz=list(zip(YS,YS[1:]))
        for t,T in zip(ts,ts[1:]):
            for y,Y in yz:
                a,A=swept(t,T,y,Y)
                for g,G in (yz if mode=='registered' else [(y,Y)]):
                    b,B=guest(t,T,g,G) if mode=='registered' else (a,A)
                    hit=(np.minimum(A[:,None,:],B[None,:,:])>=np.maximum(a[:,None,:],b[None,:,:])).all(-1)
                    if mode=='internal':hit=np.triu(hit,1)
                    counts+=hit;cells.append([t,T,y,Y,g,G,np.packbits(hit.ravel(),bitorder='little').tobytes().hex()])
        result[mode]=dict(cells=cells,pair_cell_checks=len(cells)*(N*N if mode=='registered' else N*(N-1)//2),candidate_pair_cells=int(counts.sum()),ever_candidate_pairs=int(np.sum(counts>0)),ever=dict((names[i]+' | '+names[j],int(counts[i,j])) for i,j in np.argwhere(counts>0)))
    save('interval',names=names,regions=result,method='Circular extrema of 8 polyhedron AABB vertices or two translational endpoints. Registered chassis compensates its joint, independent guest actuator range 0..90 included. Conservative whole-interval broad phase only; bit i*N+j set means unresolved/contact unless separately witnessed. No continuous clearance inferred from sampled booleans.')
if __name__=='__main__':run()
