"""Checks of the stated exploratory calculations; intentionally not acceptance tests."""
import json
from pathlib import Path
def read(n):
    data=json.loads(Path(n+'85.json').read_text());assert data['label']=='exploratory';return data
h=read('handoff');s=read('sequence');f=read('selector')
for k,guess in zip(('service','table','fault','45N_sensitivity'),(17.75,22.18,18.15,23.04)):
    assert abs(h['dry_rows'][k]['gearhead_by_mesh']['0.84']-guess)<.01
assert h['primary_clearance_with_one_bush']>.031 and h['stop_withdraw_clearance']>.026
assert h['stop_insertion_clearance']>.074 and .098<h['guaranteed_shortfall_mm']<.1
assert s['negative_primary_supported_stop_actual_q'][0]>-.46 and s['negative_primary_supported_stop_actual_q'][1]<-.25
assert [x['primary_normal_during_withdrawal'] for x in s['contact_branches']]==[None,0.,None,0.]
z=f['scenarios'];assert z['dry_old_edge']['primary']['upper_Nmm'] is None
assert 49<z['dry_installed']['primary']['upper_Nmm']<52 and z['measured_0p10']['primary']['upper_Nmm']<9.1
assert f['dormant_comparison_not_predicted_force']['primary']['0.1']['upper_Nmm']<25
assert .20<f['permissible_way_mu_for_25Nmm_in_model']<.202
l=read('load');p=read('pressure');assert 54.42<l['cases']['0.0']['cage45_table']['F']<54.44
for row in p['rows']+p['form_sensitivity']+p['edge_sensitivity']:
    assert row['force_error_N']<1e-9 and row['complementarity_mm']<7e-9
assert 870<p['rows'][2]['peak_MPa']<874 and p['rows'][2]['n']==[96,288]
assert .006<p['centered_tilt_1000MPa_deg']['72']<.0065 and p['edge_sensitivity'][0]['peak_MPa']>4000
c=read('clear');assert len(c['rows'])==50
assert all(row['remaining_mm']>0 and row['failed_cells']==0 for row in c['rows'])
g=read('contactstack');assert abs(g['draw_wall_upper_land_tail_gap'])<1e-9 and g['centered_corridor_draw_tail_gap']<-.035
assert min(g['after_pose_form_budget'].values())>.006
r=read('rock');assert 6.55<r['oblique_rear_rim_reaches_corner_deg']<6.57
assert r['common_ball_7deg']['radius']>.0119 and r['meridional_8deg_gap']>.062
q=[k for k in r['rows'] if k['rock']==7 and k['ring_after_takeup_mm']==.90][0]
assert q['head_only_volumes']['rail-free cage']>.0004 and q['head_only_gaps']['pilot']>.003
rel=read('relief');assert rel['after_roll_shift_form']>.006 and rel['lower_ligament_mm']['2.9']<0 and rel['lower_ligament_mm']['3.2']>.11
print('Take 85 exploratory regression checks passed.')
