from common99 import *
from math import *
import os
sys.path.insert(0,str(SOURCE/'flat'))
import band83
def main():
    band83.boxes.update(boxes())
    data={str(s):band83.upper(0,s)['continuous_parallel_flat_upper'] for s in [-1,1]}
    val={k:max(v['cage45_'+k] for v in data.values()) for k in boxes()};val['separate_45N_contingency']=45.
    mu=.23;up=17.675/2*tan(atan(.5/(pi*17.675))+atan(mu/cos(pi/6)));ratio=102/14;eta=.84
    rows={}
    for k,F in val.items():
        T=up*F;out=T+9;rows[k]=dict(flat_upper_axial_N=F,nut_Nmm=out,gearhead_Nmm=out/(ratio*eta**2),
                hypothetical_2x_one_extra_mesh_Nmm=out/(2*ratio*eta**3))
    # Carry worst of this LP ceiling and separate contingency into the seated
    # dormant pin. Keep the Take 85 conditional geometry/torque limit.
    T=max(val.values())*up;cross=(.053+.022)/.187;cone=sqrt(1-cross**2)*cos(.038)-cross*sin(.038)
    lever=(13.50-1.18)*(cone-mu*sqrt(1-cone**2));normal=(2*T+14)/lever
    dormant=mu*normal*(1+(1+2*mu*.8/2.3)/(1-2*mu*.8/2.3))
    os.chdir(SOURCE/'selector');sys.path.insert(0,str(SOURCE/'selector'))
    import selector89
    selector89.qs=dormant
    sel={}
    for k,c in [('primary',93),('pilot',75)]:
        a=selector89.solve(k,c,30,project=True,overhang=2.)['rows']['0.23']
        sel[k]=dict(gearhead_Nmm=a['gearhead'],all_power_two_meshes_Nmm=a['allpower_through_two'],
             one_planet_pin_bending_screen_MPa=a['pin_nominal_bending_MPa'],
             one_planet_mesh_normal_N=a['full_load_mesh_normals'],
             hypothetical_15to1_one_extra_mesh_Nmm=a['allpower_through_two']/(2*eta))
    emit('sleeve99',mass_g=MASS,source_cap_N=45,lp_by_key_sign=data,sleeve=rows,selector=sel,
         sleeve_actual_ratio=ratio,selector_actual_ratio=7.5,primary_pilot_dormant_conditional_N=dormant,
         conditional_gearhead_limit_Nmm=23.96,scope='No full mass scaling of preload, 20 N cap, parasitics or fixed 52.2 Nmm. Flat aligned keyed LP only; no skew pinch, end-stop windup, loaded pin extraction, hyperstatic preload, remote draw lock or material/duty qualification. New postgears are sensitivities, not CAD installations.')
if __name__=='__main__':main()
