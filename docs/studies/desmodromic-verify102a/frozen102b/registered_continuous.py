from axial import *
from pulls import triangles
import tempfile,subprocess,ctypes as ct
def study():
    tmp=tempfile.TemporaryDirectory();so=Path(tmp.name)/'check.so';subprocess.run(['g++','-O2','-shared','-std=c++17','-fPIC',str(Path(__file__).with_name('pull.cpp')),'-o',str(so)],check=True)
    lib=ct.CDLL(str(so));V=ct.c_void_p;N_=ct.c_int
    lib.tree.argtypes=[V,N_,N_];lib.tree.restype=V
    lib.release.argtypes=[V];lib.finite_hit.argtypes=[V,V,ct.c_double];lib.finite_hit.restype=N_
    def test(a,b,dx):
        dr=np.asarray(dx);L=np.linalg.norm(dr);w=dr/L
        u=np.eye(3)[np.abs(w).argmin()];u=u-(u@w)*w;u/=np.linalg.norm(u);B=np.array([u,np.cross(w,u),w])
        def tree(q,sign):
            data=np.ascontiguousarray(triangles(q)@B.T);return lib.tree(data.ctypes.data,len(data),sign)
        a,b=tree(a,1),tree(b,-1)
        ans=lib.finite_hit(a,b,L);lib.release(a);lib.release(b);return bool(ans)
    cube=M.cube([1,1,1]);selftest=[test(cube,cube.translate([2,0,0]),[l,0,0]) for l in (.5,1.,1.01,4.)]+[test(cube,cube.translate([1,0,0]),dx) for dx in ([1.,0,0],[-1.,0,0],[0,1.,0])]
    assert selftest==[False,False,True,True,True,False,False]
    data=json.loads((O/'axial.json').read_text());rows=[]
    for a,b,dl in data['unresolved']:
        q,k=v[a][0],v[a][2]
        if b=='yaw compound wheel':
            p=np.asarray(v[b][0].to_mesh64().vert_properties)[:,:2];ra=np.linalg.norm(p-np.array(ID),axis=1).max()
            xmax=circlebox(np.array([[*ID,0.]]),2,np.array([AX,0.,0.]),-15.,15.)[1][0]+ra-38.5
            rows.append([a,b,'yaw idler swept cylinder X gap',q.bounding_box()[0]-xmax]);continue
        tail=v[b][0].translate([-38.5,0,0])
        if k=='cam':
            # Rotating about X cannot enter an empty cylinder of revolution about X.
            suffix=tail.trim_by_plane([1.,0,0],q.bounding_box()[0]-.00001)
            r=np.linalg.norm(np.asarray(suffix.to_mesh64().vert_properties)[:,1:3],axis=1).max()
            bound=cylinder('x',q.bounding_box()[0]-.01,q.bounding_box()[3]+.01,(r+.00001)/cos(pi/96),n=96)
            rows.append([a,b,'rotationally invariant outer bound of penetrating tail suffix; min gap',q.min_gap(bound,2.)]);continue
        if k=='eject':
            rows.append([a,b,'axial contact plane: maximum possible penetration mm, incl mesh roundoff',max(0,tail.bounding_box()[3]-(q.bounding_box()[0]-.05))]);continue
        def sweep(q1,t1,d,why):
            ov=(q1^t1).volume()
            rows.append([a,b,why,test(q1,t1,d),ov])
        if k.startswith('dog'):
            u=poses(45,0)[k][:3,3];sweep(q,tail,u,'dog radial withdrawal past stationary guest')
            q=q.translate(u)
        sweep(tail,q,[-5.45,0,0],'registered guest straight departure after take-up')
    save('registered_continuous',checks=rows,finite_test_selfcheck=selftest,scope='All residual X candidates. Finite translation: project outward moving front and stationary back triangles; clip transverse triangles and test affine signed depth range [0,L). Separate initial Boolean. Ignores footprints of double-area <1e-11 mm2 and endpoint deviations <1e-8 mm. Nominal touching not preload. Rotations use exact-inscribed stock and circumscribed radial bounds; no tangential pose/fabrication error included.')
if __name__=='__main__':study()
