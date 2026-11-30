"""Bound sliding polar cam and two-plane guide torque, including the two dormant tracks."""
import json
from math import *
from pathlib import Path
from scipy.optimize import brentq

MU=.23;A=radians(55);rr=.38;L=4.06
def rise(u):return 2.62*u*u*(3-2*u)
def cell(u,v,part,way,offset,P,free_drag,dwell,W,l1):
    # Interval arithmetic: r and d monotone. Bound derivatives on a whole u cell.
    d0,d1=rise(u),rise(v);r=5.44-d0
    w=min(v,max(.5,u));vel=2.62*6*w*(1-w)/A
    s=vel/(5.44-d1);K=(s+MU)/(1-MU*s);n=sqrt(1+s*s)/(1-MU*s)
    e={'primary':7.6002,'pilot':7.4166}[part]+.06;rp={'primary':.80,'pilot':.75}[part]
    # Pin overhang bound for floating collar (distal x<=-14.50+d), one bush.
    # Effective supported span >=1.55; same plane worst torque due axial friction.
    kp=1+2*max(0,-14.50+d1+16.05+.025)/1.55
    kf=1+2*max(0,-17.65-max(-19.9,-20.32+d0)) /1.55
    if -20.32+d0>=-17.90:P=0.
    # Eccentricity of collar face pressure is NOT necessarily zero. Measured
    # admissible through-line bound .15 mm in this sensitivity, not spherical magic.
    prop=1-2*MU*rp/1.55
    sp=(kf+2*rp*MU/1.55)*P/prop
    sd=(kp*MU+2*.15/1.55)/prop
    D=(free_drag+MU*(P+sp))/(1-MU*sd)
    # Opposed replaceable pads/planes, no independent binding self-stress.
    # Excess normals above this statically determinate force/couple construction
    # must be captured by a measured parasitic. Rectangular ways use an L1 sum.
    fp=.23*n*rr
    # componentwise side reaction and lip couple; axial guide friction on eccentric
    # pad produces upstream pitch/yaw (sum of two transverse offsets <=1.65).
    Ng_Q=K*(1+2*offset/W)+2*(offset+fp)/L
    yoke_pitch=e+.50
    Ng_D=2*sqrt(2)*yoke_pitch/L+MU*(sqrt(2)*(1+2*4.0/L)+2*yoke_pitch/W)
    # 4 mm max axial overhang beyond pads for side force, pressure-center error above.
    selfN=2*way*l1/L
    fb=way*Ng_Q/(1-selfN)
    if fb>=1:return dict(feedback=fb,torque=None)
    Q=(D+.10+way*(Ng_D*D+.20)/(1-selfN))/(1-fb)
    scale=r*K+fp
    # .20 N independent squeeze allowance; .10 N axial rail/breakaway;
    # .70 Nmm total shaft/bearing/coupling loss incl quasi-static disturbances.
    td=MU*(5.44+rr)*dwell
    return dict(feedback=fb,torque=scale*Q+td+.70,
                active_axial=Q,output_pin_axial=D,yoke_normal=(Ng_Q*Q+Ng_D*D+.20)/(1-selfN),
                pin_normal=sp+sd*D,torque_per_cam_axial=scale,dormant_drag=td)
def bound(part,way,offset,P=0.,free_drag=.14,dwell=2.,cells=1024,W=1.90,l1=2.15):
    f=lambda a,b:cell(a,b,part,way,offset,P,free_drag,dwell,W,l1)
    out=[f(i/cells,(i+1)/cells) for i in range(cells)]
    mid=[f((i+.5)/cells,(i+.5)/cells) for i in range(cells)]
    fb=max(x['feedback'] for x in out)
    if any(x['torque'] is None for x in out):
        return dict(enclosure_feedback=fb,upper_Nmm=None,reason='feedback enclosure >= 1, not proof of an actual jam')
    j=max(range(cells),key=lambda i:out[i]['torque'])
    return dict(enclosure_feedback=fb,upper_Nmm=out[j]['torque'],max_midpoint_formula=max(x['torque'] for x in mid),
                worst_fraction=[j/cells,(j+1)/cells],at_cell=out[j])
def main():
    h=json.loads(Path('handoff85.json').read_text());p=h['max_unassisted_residual_normal_N']
    scenarios={}
    for name,way,dt,w,l1 in [('dry_installed',.23,.46,1.90,2.15),('dry_old_edge',.23,.50,.810,1.65),('measured_0p10',.10,.46,1.90,2.15),('balanced_dry',.23,.06,1.90,2.15)]:
        scenarios[name]={s:bound(s,way,dt,W=w,l1=l1) for s in ('primary','pilot')}
    Pseat=h['max_seating_normal_N'];Nseat=(1+2*MU*.8/2.3)*Pseat/(1-2*MU*.8/2.3)
    # Straight intended pins, already seated; Coulomb side load is not an axial
    # preload measurement. The rigid bridge can further amplify radial return load.
    Qpre=MU*(Pseat+Nseat)
    clean=scenarios['measured_0p10']['primary']['upper_Nmm']
    lim=lambda coeff:bound('primary',coeff,.46,cells=256)['upper_Nmm']
    fcrit=brentq(lambda z:(lim(z) or 1e30)-25,.10,.23)
    return dict(label='exploratory',assumed_total_dormant_radial_N=2.,independent_pin_drag_N=.14,
        stages=['3..58 deg pilot inserts while primary held','61..116 deg primary withdraws on seated pilot',
                '119..174 deg pilot withdraws after actual negative backoff; no simultaneous ramps'],
        scenarios=scenarios,partial=[dict(residual_P=P,result=bound('primary',.10,.46,P)) for P in (0,.05,.25,1.,p)],
        permissible_way_mu_for_25Nmm_in_model=fcrit,
        max_total_dormant_radial_N_for_25=2+(25-clean)/(MU*(5.44+rr)),
        dormant_seated_dog_axial_cone_allowance_N=Qpre,
        dormant_comparison_not_predicted_force={part:{str(w):bound(part,w,.46,dwell=Qpre) for w in (.23,.10)} for part in ('primary','pilot')},
        unbounded_assembly_drag_without_preload_limits=True)
if __name__=='__main__':print(json.dumps(main(),indent=2,allow_nan=False))
