"""Quasistatic unilateral free-body branches and explicit fault/hold budgets."""
from handoff85 import *
def main():
    h=result();T=h['dry_rows']['45N_sensitivity']['raise_thread_Nmm'];B=5;M=T+B+4
    rows=[]
    for t in (-T,T):
        for sign,contact in [(-1,'fully seated primary negative flank'),(1,'fully seated pilot center stop')]:
            net=sign*M+t-sign*B
            assert sign*net>0
            rows.append(dict(residual=t,drive=sign*M,moving_drag=-sign*B,
                loaded_member=contact,net_signed_Nmm=net,
                nominal_tangent_reaction=abs(net)/R,
                primary_normal_during_withdrawal=0. if sign==1 else None))
    # Gauge allowed to read -.210 with .012 error, total width .025 each side.
    tracking=.025-.012
    return dict(label='exploratory',contact_branches=rows,
        negative_primary_supported_stop_actual_q=[-brentq(lambda q:gap(q,0,.80,e),.2,.55) for e in (True,False)],
        post_pilot_backoff=dict(target_indicated_q=-.210,gauge_error=.012,remaining_hold_motion_mm=tracking,
            zero_lash_stiffness_required_Nmm_per_rad_if_full_residual_flips=(2*T)*R/tracking,
            formula='R*(lash_rad+delta_torque/K)+dynamic_error_mm <= .013; use measured nut/dog registration throughout'),
        index_pitch_deg=18,adjacent_centers=2*R*sin(radians(9)),
        radial_tooth_ligament=14.925-(hypot(R,.16)+1),
        stadium_neighbor_stock_lower=2*R*sin(radians(9))-2*(1+.16),
        engaged_far_bush_min_if_takeup_error_0p12=.37-.12,
        withdrawn_front_face_gap_if_takeup_error_0p12=.20-.12,
        quick_gear_change_ratio_if_aggregate_dormant_bounded_12p94=65.20/(.84*25),
        no_two_sign_passive_hold_after_both_noses_out=True)
if __name__=='__main__':print(json.dumps(main(),indent=2))
