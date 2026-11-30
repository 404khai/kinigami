"""Continuous registered X support. No inference from a sampled Boolean zero."""
from interval import *
def proof():
    from measure import h
    ymax=15.;pts={n:h[n] for n in names}
    def orbit(p,ymin,ymax):
        return circlebox(p,2,np.array([AX,0.,0.]),ymin,ymax)
    def limits(n):
        p=pts[n];k=v[n][2];g=p.copy()
        # Guest reference at PARK, minus independently varying chassis yaw.
        if k=='yaw':gx=p[:,0].max()
        elif k in ['fixed','eject','dog0','dog120','dog240']:
            g=np.vstack([p,p+poses(90,0)[k][:3,3]]);gx=orbit(g,-15,15)[1][0]
        else:
            # Bound the local shaft rotation before whole-guest compensation.
            L,H=swept(0,90,-15,15);i=names.index(n);gx=orbit(boxpts(L[i],H[i]),-15,15)[1][0]
        if k=='yaw':hx=orbit(p,-15.,15.)[0][0]
        elif k=='eject':hx=p[:,0].min()-.05 # relative to the guest commanded stroke; initial 0.05 mm takeup, then identical X
        elif k in ('fixed','cam','coupler','dog0','dog120','dog240'):hx=p[:,0].min()
        else:hx=swept(0,90,-15,15)[0][names.index(n),0]
        return hx,gx-38.5
    x={n:limits(n) for n in names};pairs=[];coverlower=100.
    for a,b in product(names,repeat=2):
        dl=x[a][0]-x[b][1]-1e-8
        if b in ('upper cover','lower cover'):coverlower=min(coverlower,dl)
        if dl<=0:pairs.append([a,b,dl])
    save('axial',host_min_guest_max=x,gap_to_either_guest_cover_mm=coverlower,unresolved=pairs,separated=N*N-len(pairs),method='Continuous projected bounds in the registered host frame; exact hull vertices for fixed shell/yaw arcs; conservative rotating stock boxes. Both independent yaw angles and guest cam phases covered; host and registered translation take-up coupled. A positive bound separates the complete solids. Remaining pairs require other tests.')
if __name__=='__main__':proof()
