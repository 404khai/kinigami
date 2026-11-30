"""Positive two-pilot takeover. Signed nut registration q=R sin(theta), mm."""
from math import *
import json
from pathlib import Path
from scipy.optimize import brentq
R=13.50;lead=.50;mu=.23;dm=17.675;ratio=102/14
Eseat=.030+.012+.007+.004
Efree=.030*(1+2*2.25/1.55)+.012+.007+.004
def interval_gap(lo,hi,b,rad,E):
    # Actual as-gauged interval incl error; absolute trig bounds (lo,hi cross 0 ok).
    a=asin(max(abs(lo),abs(hi))/R)
    t=max(abs(b-lo),abs(b-hi))+abs(b)*(1-cos(a))
    y=R*(1-cos(a))+abs(b)*sin(a)
    return 1-.008-(rad+.004+.001)-E-hypot(y,max(0,t-(.16-.005)))
def gap(q,b,rad,outer):
    a=asin(q/R);t=b*cos(a)-q;y=R*(cos(a)-1)+b*sin(a)
    # Lipschitz bound on signed gap with supported pilot flex/position size tolerances.
    e=1 if outer else -1
    return (1+e*.008)-(rad-e*(.004+.001))+e*Eseat-hypot(y,max(0,abs(t)-(.16+e*.005)))
def result():
    ann=atan(lead/(pi*dm));rho=atan(mu/cos(pi/6));up=dm/2*tan(ann+rho);down=dm/2*tan(rho-ann)
    data=json.loads((Path('base')/'band83.json').read_text())
    vals={k:max(data['keyed_'+s]['continuous_parallel_flat_upper']['cage45_'+k] for s in ('positive','negative')) for k in ('service','table','fault')}
    vals['45N_sensitivity']=45.
    rows={}
    for k,F in vals.items():
        T=F*up;M=T+5+4
        rows[k]=dict(F=F,raise_thread_Nmm=T,lower_thread_Nmm=F*down,mu0_Nmm=F*lead/(2*pi),
            main_nut_with_drag_and_seat_Nmm=M,
            gearhead_by_mesh={str(e):M/(ratio*e**2) for e in (.84,.88,.92)},
            motor_shaft_at_0p60_gearbox_0p84_mesh_Nmm=M/(ratio*.84**2*256*.60),
            min_gearbox_efficiency_at_0p156Nmm=M/(ratio*.84**2*256*.156))
    worst=rows['45N_sensitivity'];T=worst['raise_thread_Nmm'];M=worst['main_nut_with_drag_and_seat_Nmm']
    # Smaller friction-cone tangential projection, at primary OR secondary seated cap.
    # rad. offset .053 incl deformation + .021 curvature term at |q|<=.48.
    cross=(Eseat+.022)/(.187);nt=sqrt(1-cross**2)
    cone=nt*cos(.038)-cross*sin(.038);lever=(R-1.18)*(cone-mu*sqrt(1-cone**2))
    P=(M+T+5)/lever
    sl=brentq(lambda q:gap(q,-.410,.75,False),-.18,.18)
    sh=brentq(lambda q:gap(q,-.410,.75,True),-.18,.18)
    qlo=-.17;qhi=.12
    partial=[]
    for q in [-.40,-.36,-.26,-.22,-.20,-.18,-.17,-.10,0.,.10,.16,.22]:
        g=interval_gap(q-.012,q+.012,0,.80,Efree)
        partial.append(dict(indicated_q=q,lower_gap=g,zero_normal_proved=bool(g>0),
            flange_side_upper_if_supported=None if g<=0 else 0.))
    # Worst geometric tolerance on two-sided rotation with primary still supported.
    qp=brentq(lambda q:gap(q,0,.80,True),.2,.55)
    pilot_range=[sl,sh];short=sl-qlo
    return dict(label='exploratory',inputs=dict(mu=mu,thread_mean_d=dm,ratio=ratio,free_axis_drift=Efree,supported_axis_drift=Eseat,
        output_drag_allowance_Nmm=5,net_seat_allowance_Nmm=4,cam_clearance_oracle=False),
        dry_rows=rows,stop_seated_q_range=pilot_range,primary_permitted_actual_q=[qlo,qhi],
        primary_clearance_with_one_bush=interval_gap(qlo,qhi,0,.8,Efree),
        stop_insertion_actual_q=[-.46,-.25],stop_insertion_clearance=interval_gap(-.46,-.25,-.410,.75,Efree),
        stop_withdraw_actual_q=[-.235,-.185],stop_withdraw_clearance=interval_gap(-.235,-.185,-.410,.75,Efree),
        guaranteed_shortfall_mm=short,guaranteed_shortfall_deg=degrees(short/R),
        partial_samples_one_bush=partial,nominal_reseat_to_stop_deg=degrees(asin(.36/R)),
        worst_mu0_primary_backlash_deg=2*degrees(asin(qp/R)),
        worst_mu0_primary_axial_slack_mm=lead*2*asin(qp/R)/(2*pi),
        cone_min_tangential_lever_mm=lever,max_seating_normal_N=P,
        max_full_flange_projected_bearing_MPa=P/(1.5*2),max_unassisted_residual_normal_N=T/lever,
        partial_torque_loss=[dict(takeover_fraction=f,max_not_yet_unloaded_N=T*(1-f)/lever)
            for f in [0,.5,.9,.99,1.]],
        direct_45N_straight_hole_flank_to_flank_deg=4*degrees(asin((.85-.80)/(2*R))),
        powered_carry_no_passive_retention_midtravel=True)
if __name__=='__main__':print(json.dumps(result(),indent=2))
