"""Regression guards for this exploratory study. Not Gate criteria."""
import json
def load(name):
 j=json.load(open(name+'89.json'));assert j['label']=='exploratory'
 return j
def near(a,b,eps=.0001):assert abs(a-b)<eps,(a,b)
e=load('eject');h=load('handoff');s=load('sensor');d=load('split');c=load('coupling');p=load('front');k=load('skew');st=load('strength');r=load('selector')
near(e['old_lower'],41.692040);near(e['T_at_old_lower'][0],22.064758);near(e['break_even_F'],45.32252)
assert not e['physical_escape_across_table_box'] and 31.5>e['free_ring_side_capacity_N']
for z in e['fixed_contact_minimum']:
 near(z['F'],z['dual']);assert z['dual_stationarity']<1e-9 and 42.68<z['F']<42.70
assert e['fixed_contact_minimum'][0]['F']<=e['fixed_contact_minimum'][1]['F']
assert not h['power_off_current_both_signs_all_phases'] and h['old_actual_pin_withdrawals_at_counterexample']==[2.62,2.62]
assert all(2 in ss for ss in h['mechanical_alternative']['actual_states'])
assert 0<s['limits']['total_q_error']<.012 and s['coarse']['period_alias_margin_q']>0
assert not s['hardware_credit'] and abs(s['limits']['phase_windows']['stop_withdraw_actual_q'][0]+.223)<1e-8
near(d['split_drive'][2]['gearhead'][0],19.04709);near(d['guide_ideal']['F'],39.52264)
for row in d['guide_disturbed']:
 assert row['feedback']<1 and row['F']>=d['guide_ideal']['F'] and row['equiv_F_for_train']>=row['F']
assert d['max_H_for_relay_C0_screen']<d['max_H_for_42']<d['max_H_for_23p96']
near(d['split_drive'][2]['per_support_outer']['relay'][0],36.636261)
assert st['old42']['motor_L415_static_s0']<1<d['split_drive'][2]['s0_per_L415']['motor tube']
assert c['H_breaks_torque_comparison']>1 and p['single_cylindrical_pilot_box']['F_upper']>42
near(p['cheek']['necessary_peak_for_actual_85_witness_MPa'][0],3848.605327)
near(p['cheek']['actual_solid_section_area_mm2'][0],p['cheek']['both_area'],1e-8)
assert st['loaded_skew']['smallest_frozen_clearance']['remaining_mm']<.00003
assert k['rows'][1]['pressure']['peak_MPa']<1000<k['rows'][2]['pressure']['peak_MPa']
near(r['trial']['primary']['rows']['0.23']['gearhead'],18.45068)
near(r['refined_directed']['primary']['rows']['0.23']['gearhead'],17.974584)
assert r['refined_directed']['primary']['rows']['0.23']['allpower_through_two']>18
w=load('wheel');near(w['rows'][-1]['gearhead'][0],23.100657);near(w['rows'][-1]['per_support_outer']['relay'][0],44.563934)
print('Take 89 numerical and scope regressions passed (exploratory).')
