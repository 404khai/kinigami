from audit import *
import ctypes as ct,subprocess,tempfile
from bays import SC
def triangles(q):
    m=q.to_mesh64();return np.asarray(m.vert_properties[:,:3])[m.tri_verts]
def go(t=0):
    tmp=tempfile.TemporaryDirectory()
    so=Path(tmp.name)/'pull.so'
    subprocess.run(['g++','-O2','-std=c++17','-shared','-fPIC','-o',str(so),str(Path(__file__).with_name('pull.cpp'))],check=True)
    lib=ct.CDLL(str(so));V=ct.c_void_p;N=ct.c_int
    lib.tree.argtypes=[V,N,N];lib.tree.restype=V;lib.release.argtypes=[V];lib.blocks.argtypes=[V,V];lib.blocks.restype=N
    pp=poses(t,0);q={n:posed(n,pp) for n in names}
    for i,(x,y) in enumerate(SC):q['driver '+str(i)]=cylinder('z',3.14,4.4,.54,x,y,6)+cylinder('z',4.4,26,.93,x,y)
    tri={n:triangles(sol) for n,sol in q.items()}
    g={};vectors={}
    for s,d in [('Z',(0,0,1)),('X',(1,0,0)),('Y',(0,1,0)),('120',(0,-sqrt(3)/2,-.5)),('240',(0,sqrt(3)/2,-.5))]:
        d=np.array(d);u=np.eye(3)[np.abs(d).argmin()];u=u-(u@d)*d;u/=np.linalg.norm(u);B=np.array([u,np.cross(d,u),d])
        cs={n:np.ascontiguousarray(tr@B.T) for n,tr in tri.items()}
        lo={n:lib.tree(a.ctypes.data,len(a),-1) for n,a in cs.items()}
        hi={n:lib.tree(a.ctypes.data,len(a),1) for n,a in cs.items()}
        for k in ('+','-'):
            key=k+s;vectors[key]=(d*(1 if k=='+' else -1)).tolist()
            w={n:[] for n in q}
            for a in q:
                for b in q:
                    if a!=b and (a in names or b in names) and lib.blocks(*( [lo[a],hi[b]] if k=='+' else [lo[b],hi[a]] )):w[a].append(b)
            g[key]=w
        for z in [*lo.values(),*hi.values()]:lib.release(z)
    def peel(rem,choices):
        seq=[]
        while rem:
            step=None
            for n in choices:
                if n not in rem:continue
                for k in ([('+Z') if 'upper' in n or 'screw ' in n else '-Z'] if n in ['upper cover','lower cover'] or n.startswith('cover screw') else g):
                    if not (set(g[k][n])&rem):
                        step=[n,k];break
                if step:break
            if not step:break
            seq.append(step);rem.remove(step[0])
        return seq,sorted(rem)
    order=[n for n in names if n.startswith('cover screw')]+['upper cover','lower cover']+[n for n in names if 'harness' in n or n=='cell leads']+['cell cradle','cell','PCB','service follower 1','service follower -1']+names
    seq,remain=peel(set(names),order)
    bits=[sorted(set(g['+Z']['driver '+str(i)])&set(names)) for i in range(4)]
    from plan102 import trace
    plan=trace(g,names)
    rotor={n for n in names if v[n][2]=='cam'}
    fork={k:sorted(set(g[k]['ejector fork and pins'])&rotor) for k in ['+X','-X']}
    pins={n:sorted(set(g[k][n])&(rotor|{'ejector fork and pins'})) for n,k in [('service follower 1','+Z'),('service follower -1','-Z')]}
    save('pulls',physical_sequence=plan,finished_rotor_fork_blockers=fork,radial_follower_blockers=pins,directions=vectors,blockers=g,greedy_full_disassembly=seq,unremoved=remain,initial_bit_obstructions=bits,method='Full half-line translation; intersect projected triangle interiors of back/front faces, then positive axial depth. Reverse each removal for exact nominal geometric assembly. Coincident faces allowed. No flexible-wire credit. Finite double precision: projected double-area floor 1e-11 mm2 and depth floor 1e-7 mm.')
if __name__=='__main__':go()
