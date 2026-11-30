from common99 import *
use98()
from assembly98 import assembly
import joint94 as j
import elastic_kernel99 as fe
import numpy as np
def integrate(t,f):
    w=np.array([[2/3,1/6,1/6],[1/6,2/3,1/6],[1/6,1/6,2/3]])
    return np.einsum('ij,njk->nik',w,t).reshape(-1,3),np.repeat(f/3,3,axis=0)
def main():
    b=assembly();name='cage ground station 1';t=j.inner(b);loads=json.loads((ROOT/'load99.json').read_text())
    f=np.array(loads['selected_largest_abs_tangential']['front_master_F'])
    assert np.linalg.norm(f)>40
    j.F=f.copy();a,z=fe.loads(b)
    lo,_=j.pressure(t,3,False);hi,_=j.pressure(t,3,True);alu,_=j.outer()
    # Pressure on the bore pushes radially outward into the housing. Choose
    # only the straight central land facing the applied load, not relieved ends.
    v=j.triangles(b[name][0]);u=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);u/=np.linalg.norm(u,axis=1)[:,None]
    d=v[:,:,1:]-[3.64,0];r=np.linalg.norm(d,axis=2)
    bore=v[(np.max(abs(v[:,:,0]+10.21),axis=1)<.201)&(np.max(abs(r-.782),axis=1)<1e-6)&(np.abs(u[:,0])<1e-7)&(-u@f>0)]
    j.F=-f;bl,_=j.pressure(bore,2,False);bu,(_,F)=j.pressure(bore,0,True);bb=integrate(bore,F)
    j.F=f.copy()
    rows=[]
    for size,cap in [(.14,2500),(.065,6500),(.025,12500)]:
        for nm,L in [(name,[(a[0],-a[1]),bb]),('barrel mortise insert',[a,z]),('barrel',[(z[0],-z[1])])]:
            row=fe.run(b,nm,size,cap,L);rows.append(row)
            print(nm,cap,row['max_vm_MPa'],flush=True)
            assert row['free_residual_max_N']<1e-5
            if nm!='barrel': assert row['max_individual_constraint_reaction_N']<1e-5
    emit('joint99',mass_g=MASS,actual_contact_witness=loads['selected_largest_abs_tangential'],
        inner_interface_minimax_pressure_MPa=[lo['MPa'],hi['MPa']],
        bore_minimax_pressure_MPa=[bl['MPa'],bu['MPa']],tenon_uniform_feasible_peak_MPa=alu['peak_uniform_patch_MPa'],
        yield_comparison_MPa={'bronze_C95400':221.,'H1025':1000.,'7075_T6':503.},meshes=rows,installed_2x=False,
        note='Take 98 actual windowed stock. LP brackets the best static pressure allocation, not the elastic solution or a material VM. The FE uses one independently equilibrated normal-only allocation, linear tetrahedra, a centered half-bore land and a provisional fixed Al mounting fixture. Neither sample nor high local field is an installed allowable. Single free-guide load branch; other stations, fit, gap and calibrated edge radii unresolved.')
if __name__=='__main__':main()
