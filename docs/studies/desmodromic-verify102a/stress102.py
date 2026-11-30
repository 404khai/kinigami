from core import *
from scipy.optimize import minimize_scalar
from scipy.spatial import ConvexHull
from shapely.geometry import Polygon, box as rect
def line(F,L,R,bronze):
    e1,n1=197000.,.30;e2,n2=(110000.,.33) if bronze else (e1,n1)
    E=1/((1-n1**2)/e1+(1-n2**2)/e2);h=sqrt(4*F*R/(pi*L*E));p=sqrt(F*E/(pi*L*R))
    def f(a):
        b=-1/sqrt(1+a*a);c=-(1+2*a*a)/sqrt(1+a*a)+2*a;d=n2*(b+c)
        return sqrt(((b-c)**2+(c-d)**2+(d-b)**2)/2)*p
    res=minimize_scalar(lambda a:-f(a),bounds=(0,4),method='bounded');vm=-res.fun;lim=110.5 if bronze else 500.
    return dict(N=F,L_mm=L,Rprime_mm=R,p0_MPa=p,halfwidth_mm=h,vm_centerline_MPa=vm,
        LR_for_target_mm2=L*R*(vm/lim)**2,torque_or_force_fraction_to_target=(lim/vm)**2)
def main():
    U=json.loads((ROOT/'unlock102.json').read_text())['supported_sensitivities'];mes=json.loads((ROOT/'mesh102.json').read_text());bw=mes['worm_reachable_axial_band_upper_mm'];out=[]
    v=book();stud=tx(v['tail with three V keys'][0],reg(0,0));p=xyz(stud);p=p[(p[:,0]>-12.11)&(p[:,0]<-12.08),1:3];P=Polygon(p[ConvexHull(p).vertices]);area=[]
    for tip in [5.5,6.70,6.78,6.79,6.795,6.799]:
        area.append(dict(tip_mm=tip,projected_area_mm2=P.intersection(rect(-1.9,tip,1.9,7.)).area))
    for u in U[2::3]:
        q=u['solutions']['signed_tripod_with_other_side_reaction'];mx=q['maxima'];row={}
        for name,N in [('no_direct_side',mx['peak_pin_normal_no_extra_N']),('one_pin_takes_extra',mx['peak_pin_normal_if_side_on_single_pin_N'])]:
            row[name]={k:line(N,L,R,False) for k,L,R in [('flat',2.02,1.),('convex_inner',2.02,1/(1+1/(9.30-1.055))),('one_mm_engaged',1.,1.)]}
        for name,torque in [('nominal_retract',q['worst_assignment']['dog']['torque_Nmm']),('adverse_retract',q['worst_superposition']['superposed_direct_side']['torque_Nmm']),('full_motor',drive(.23))]:
            ft=torque/13.5;N=ft/cos(radians(20))/cos(atan(1/12));row[name]=dict(torque_Nmm=torque,
              lewis_MPa_6mm=ft/(.25*6*.45),one_normal_tooth_full6=line(N,6,1.5,True),reachable_projected_width_sensitivity=line(N,bw,1.5,True))
        out.append(dict(mass_g=u['mass_g'],peak_axial_dog_N=mx['peak_axial_N'],screens=row))
    emit('stress102',cases=out,shoulder_final_contact=area,effective_width_not_measured=True)
if __name__=='__main__':main()
