"""Feasible front-master wrenches, not a uniform mass multiplier on a fixed spring cap."""
from common99 import *
import numpy as np
from math import *
from scipy.optimize import linprog
sys.path[:0]=[str(SOURCE/'flat'),str(SOURCE)]
from pull83 import contacts,rays,wrench,X,Y,Z
import support91

def main():
    lo,hi,*bounds=boxes()['table'];rhs=np.r_[-lo,bounds,hi,bounds,45.]
    # At nominal centered guide stations and frictionless guides, station
    # loads depend linearly on six components of the cage wrench. Roller
    # contacts below do have friction (mu=.23); all cone rays are inscribed.
    J=np.array([-support91.solve(w,[-14.75,-10.21,-10.21],0,0)[0][3:5] for w in np.eye(6)]).T
    a=radians(3);dg=4.50*(1-cos(a));qt=1.50*(-sin(a)*X+cos(a)*Y)
    tf=-qt/1.50-.23*(cos(a)*X+sin(a)*Y)
    arms=np.arange(8)*pi/4;dirs=np.c_[np.cos(arms),np.sin(arms)]
    best={};eligible=0
    for i in range(-1,72):
        dirn=np.zeros(3) if i<0 else np.r_[0,cos(i*pi/36),sin(i*pi/36)]
        off=.05*dirn;d=off+(.0015+dg)*X;pt,n,_=contacts();gaps=n[:6]@d
        if min(gaps)<-.045 or sum(gaps<-.025)>1:continue
        eligible+=1;A=[];C=[];Q=[]
        def add(t=None,j=None,rr=None,s=None,c=0,cw=None):
            v=np.zeros(30)
            if t is not None:v[:6]=t
            if j is not None:v[6+j*6:12+j*6]=rr
            if s is not None:v[-6:]=s
            A.append(v);C.append(c);Q.append(np.zeros(6) if cw is None else cw)
        for m in range(6):
            if gaps[m]<=.025:
                for f in rays(n[m]):add(t=wrench(pt[m],f))
        for j,ang in enumerate(np.arange(3)*2*pi/3):
            B=np.array([X,[0,cos(ang),sin(ang)],[0,-sin(ang),cos(ang)]]).T
            cen=B@np.array([-4.22+d[0]-dg,3.85+1.5/sqrt(2)+.020+dg+off@B[:,1],off@B[:,2]])
            for nm,nr,qs in [('tail',(X+Y)/sqrt(2),[-1.5*(X+Y)/sqrt(2)]),('sl',-qt/1.5,[qt]),('wall',-X,[.5*X+t*Z for t in [-3.20,-2.99,2.99,3.20]])]:
                for q in qs:
                    for f in ([tf] if nm=='sl' else rays(nr)):
                        F=B@f;p=cen+B@q
                        add(j=j,rr=wrench(q,f),t=wrench(p-d,-F) if nm=='tail' else None,
                            s=wrench(p,-F) if nm=='sl' else None,c=-F[0] if nm=='wall' else 0,
                            cw=wrench(p,-F) if nm=='wall' else None)
        if i>=0:
            for x in [-14.30,-6.85]:add(s=wrench(x*X+9.65*dirn,-dirn+.23*X))
        add(s=wrench(off,-X));A=np.array(A).T;Q=np.array(Q).T;L=J@Q
        for j,dd in enumerate(dirs):
            res=linprog(-dd@L,A_eq=A[6:],b_eq=np.zeros(24),A_ub=np.r_[A[:6],-A[:6],np.array(C)[None,:]],b_ub=rhs,method='highs')
            if not res.success:assert res.status==2;continue
            z=res.x
            if -res.fun>best.get(j,{}).get('directional_N',-inf):
                assert max(abs(A[6:]@z))<1e-7 and C@z<45+1e-8
                best[j]=dict(direction_deg=45*j,directional_N=-res.fun,offset_index=i,
                     guest_wrench=(-A[:6]@z).tolist(),cage_wrench=(Q@z).tolist(),front_master_F=np.r_[0,L@z].tolist(),cage_axial_N=C@z)
    rows=list(best.values());worst=max(rows,key=lambda r:abs(r['front_master_F'][2]))
    emit('load99',weight_N=W,eligible_offsets=eligible,cap_N=45,guide_mu=0,roller_mu=.23,
         front_station_components=rows,selected_largest_abs_tangential=worst,
         limit='Take 85 rigid 3-degree toe incipient-slip family, all 72 offset azimuths plus center, no sleeve endcap interference; fixed planes and no pressure compatibility. Feasible rigid allocations, not an installed worst case. Does not scale a 45 N preload into an 88.5 N preload.')
if __name__=='__main__':main()
