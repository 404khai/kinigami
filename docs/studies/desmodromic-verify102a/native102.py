from core import *
from retention102 import first
from unlock102 import corners,ORIGIN
from scipy.optimize import linprog
def main():
    v=book();g=tx(v['tail with three V keys'][0],reg(0,0));ds=[v['dog and axial pin '+str(a)][0] for a in [0,120,240]]
    hits=[first(lambda s:(d^g.translate([-s,0,0])).volume(),.2) for d in ds];ss=min(hits)
    q=g.translate([-ss,0,0]);tube=v['funnel and three dog guides'][0];push=v['ejector fork and pins'][0]
    rows=[]
    for mu in [0.,.23]:
        for ideal_seated in [False,True]:
            cols=[];loc=[]
            for a,d,h in zip([0,120,240],ds,hits):
                if not ideal_seated and h>ss+1e-5:continue
                radial=np.array([0,-sin(radians(a)),cos(radians(a))]);over=(d^g.translate([-h-1e-5,0,0]));verts=xyz(over)
                # Net loaded guest force uses the measured dog toe plane normal.
                p,n=normals(d);ix=(n[:,0]>.98)&(p[:,:,0].mean(1)<-12.)&(p.mean(1)@radial<7.)
                # Opposing dog planar working face; pinned x/toe displacement.
                nf=n[ix][0];ft=radial-(radial@nf)*nf;f=nf+mu*ft/np.linalg.norm(ft)
                for pos in verts:
                    cols.append(np.r_[f,np.cross(pos-[ORIGIN,0,0],f)]);loc.append(pos.tolist())
            A=np.array(cols).T;ok=0
            for w,_ in corners(stock_mass(v)):
                ok+=int(linprog(np.ones(A.shape[1]),A_eq=A,b_eq=-w,method='highs').success)
            rows.append(dict(mu=mu,force_all_three_into_contact=ideal_seated,count_equilibrated_of_64=ok,rank=int(np.linalg.matrix_rank(A,tol=1e-8)),near_touch_vertices=loc))
    emit('native102',pull_mm_each_clock=hits,barrel_key_gap_mm=q.min_gap(tube,1.),pusher_gap_mm=q.min_gap(push,1.),
        witness='centered rigid pure pull to first dog touch. No artificial preload, other open contacts supply no reaction; second branch independently closes minute dog offsets.',cases=rows)
if __name__=='__main__':main()
