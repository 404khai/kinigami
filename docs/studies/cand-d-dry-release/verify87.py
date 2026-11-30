"""Regression checks, not acceptance criteria."""
import json
from math import isclose
def j(p):return json.load(open(p+'87.json'))
def near(a,b,t=2e-5):assert abs(a-b)<t,(a,b)
dry=j('selector_dry')['rows']['0.23'];near(dry['primary']['gearhead_Nmm'],17.714300);near(dry['pilot']['gearhead_Nmm'],17.490626)
s=j('selector');e=j('eject');f=j('final');k=j('separation');m=j('mesh');q=j('readiness')
assert all(x['label']=='exploratory' for x in [s,e,f,k,m,q])
for p,v in [('primary',13.473596),('pilot',13.298742)]:
 r=s['frozen_adverse'][p];near(r['pessimistic_all_power_two_mesh_Nmm'],v)
 assert r['gearhead_Nmm']<v<18 and r['guide_feedback']<1 and r['cam_upper']>40
assert s['ideal_ratio']==7.5 and s['dormant_load']>=12.942
assert not m['internal'][0]['full_conjugate_path_possible'] and m['internal'][1]['full_conjugate_path_possible']
assert all(r['nominal_path_ratio']>1.5 and min(r['min_base_tangent_mm'])>0 for r in m['external'])
near(e['upgraded_ratio'],68/9);near(e['base_gearhead_86'],57.60022)
assert all(max(map(abs,r['mesh_center_errors_mm']))<1e-7 for r in f['rows'])
near(f['adopted_aft_move_mm'],-.2);near(f['comparison_max_Nmm'],18.571270);near(f['max_screw_thrust_certified_by_comparison_at_20'],37.73684)
a=k['adverse_table'][0];near(a['feasible_guest_ring_push_N'],27.245);near(a['ring_push_lower_any_contact_distribution'],25.87615)
near(a['LP_dual_lower'],41.69204);assert a['LP_dual_residual']<1e-9 and a['LP_dual_lower']>f['max_screw_thrust_certified_by_comparison_at_20']
for v in k['adverse_table']:
 near(v['LP_dual_lower'],v['lower_screw_thrust_floating_nut_projected_LP']);assert abs(v['guest_moment_balance_residual'])<1e-9
assert k['adverse_table'][-1]['LP_dual_lower']>35
w=a['external_wrench'];assert w[0]==-20 and abs(w[1])<=25*.6867 and abs(w[2])<=40*.6867
assert all(abs(aa)<=bb for aa,bb in zip(w[3:],a['table_abs_moment_limits']))
for rows in k['geometry']['routes'].values():
 for r in rows:assert r['pairs']==252 and not r['hull_requires_refinement'] and r['non_designated_min'][0]>0
assert k['geometry']['tilted_8deg_oblique_1p75mm']['pilot']['overlap_mm3']>.06
assert min(k['geometry']['opposite_shift_overlaps_mm3'].values())>.001
near(k['ideal_footprint']['max_clipped_and_shifted_radius'],5.10);near(k['geometry']['straight_terminal_pin_ahead_of_plate_mm'],.74)
near(q['acceptance_bands']['stop_withdraw_actual_q']['remaining_halfwidth_mm'],.013)
print('Take 87 exploratory regression checks passed.')
