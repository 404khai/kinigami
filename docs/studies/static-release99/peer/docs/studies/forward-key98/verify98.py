"""Reproducibility and counterexample checks. Not preregistered acceptance tests."""
import json
from pathlib import Path
D=Path(__file__).resolve().parent
def j(n):return json.loads((D/(n+'98.json')).read_text())
def close(a,b,eps=1e-7):return abs(a-b)<eps
def main():
 k=j('key');face=k['face'];r=k['routed_carrier'];s=k['straight_terminal_finger'];c=k['coast']
 assert c['engaged_catch_block_if_crosshead_axially_held'] and not c['installed_power_off_capture'] and not c['independent_positive_crosshead_hold']
 assert 1.50<r['analytic_first_contact_deg']<1.52 and r['forced_catch_6deg_overlap_mm3']>8e-4
 assert close(r['last_axial_overlap_mm'],.944) and close(face['new_face_first_contact_mm'],1.15)
 assert not r['prestroke_at_selector117_other_hits'] and not r['wheel_whole_rotation_cap_at_117_other_hits']
 assert not any(x['other_carrier_hits'] or x['other_wheel_hits'] or x['to_catch_mm3']>1e-8 for x in r['release_path'])
 assert r['rod_components']==r['catch_components']==face['ring_connected_components']==1 and r['actual_catch_to_wheel_mm3']>0
 assert face['old_ring_boss_controls_mm3']['0.9']>9.48 and face['new_ring_boss_controls_mm3']['1.0']==0
 assert face['new_ring_boss_controls_mm3']['1.2']>1.50 and min(q['gap_mm'] for q in face['whole_1mm_prestroke_against_every_guest'].values())>.1499
 assert s['park_stock']['sleeve lock bushing 1']>.17 and s['forced_6deg_mm3']>1e-5
 g=j('train');assert g['largest_center_error_mm']<1e-8 and max(v[2] for v in g['reprofiled_pair_mesh_samples'])<1e-8
 assert g['seat']['pre_relief_overlap_mm3']>.18 and close(g['ratio'],9.96376811594203)
 assert g['seat']['cell_tray_gap_mm']>.015 and g['minimum_margin_Nmm']>.69
 assert .85<max(max(x['shaft']['relay']['independent_max_each_N']) for x in g['signed_upper_bounds'])/55<1
 h=j('allstock');f=j('frontier');n=h['part_count']
 assert n*(n-1)//2==h['pair_count']==h['broad_separated']+len(h['solid_separated'])+len(h['contact_or_unresolved'])
 assert n*n==f['cartesian_pairs'] and f['whole_stroke_AABB_candidates']==len(f['remaining'])+len(f['registered_interface'])+len(f['exterior_referred_to_SAT'])
 issues=[x for x in f['remaining'] if x.get('unresolved') or x.get('first_unresolved')]
 reg=j('register')['rows'];issues.extend(x for x in reg if not x['designated_contact'] and x['unclosed_count'])
 assert not issues and not j('neighbor')['unresolved']
 sv=j('servicepath');fail=[x for x in sv['front_member_sweeps'] if x['overlap_mm3']]
 assert {x['step'] for x in fail}=={'barrel mortise insert','slotted sleeve and skirt','rotating hollow nut'}
 lids=j('resolve')['lid_exact_sweeps'];assert all(t[2]<1e-8 for vv in lids.values() for t in vv)
 v=json.loads((D.parent/'keyed-saddle94'/'verdict94.json').read_text())
 e=j('enclose')['linear'];cs=j('bridge')['cam_sectors'];p0=j('gages')['primary_at_prescribed_q_minus_0360']['new_gap_and_overlap'];yb=next(r for r in j('yaw')['rows'] if r['tail']=='own flange' and r['drive']=='eject M3 screw')
 mins=dict(cam_vs_sector=min(r['gap_mm'] for r in cs if r['stock']=='stop closed cam'),yoke_shell=min(r['lower_mm'] for r in e if r['parts'][0]=='draw wrap yoke'),bridge_case=next(r['lower_mm'] for r in e if r['parts'][1]=='selector ring case'),own_flange_screw=yb['lower_gap_mm'],crosshead_shaft=j('local')['crosshead_shaft_min_x_gap'],primary_flange=p0[0])
 assert all(mins[n]+1e-9>=o for n,o in v['clearance_minima_mm'].items())
 pkg=j('package');heads=j('bindings')['four_heads']
 assert j('clear')['pass_count']==50 and len(heads)==4 and all(not q['obstructions_at_zero'] for q in heads)
 assert j('sphere')['nominal_upper_diameter']<=60 and j('servicecontrol')['alternative_pulling_rod_with_receiver']['swept_hits']['clamshell 1']>.22
 verdict=dict(label='exploratory',release_band_mm=[r['last_axial_overlap_mm'],face['new_face_first_contact_mm']],first_contact_held_deg=r['analytic_first_contact_deg'],free_selector_reaches_ramp=True,whole_system_positive_poweroff=False,straight_forward_finger_fits=False,routed_key_preserves_M18_service=False,service_interferences=fail,local_minima_mm=mins,cage_pass=j('clear')['pass_count'],lids_mm=[12,12],sensor_gaps_mm=[r['gap'] for r in heads],covered_diameter_mm=j('sphere')['nominal_upper_diameter'],ledger_mass_g=pkg['ledger_subtotal_g'],delta_from_94_g=pkg['ledger_subtotal_g']-v['mass']['trial_g'],projected_support_margin_mm=pkg['remaining_projected_margin_mm'],gear_ratio=g['ratio'],signed_torques_Nmm=[x['gearhead_Nmm'] for x in g['signed_upper_bounds']],internal_pairs=h['pair_count'],broad_separated=h['broad_separated'],finite_separated=len(h['solid_separated']),internal_contact_or_unresolved=len(h['contact_or_unresolved']),registered_pairs=f['cartesian_pairs'],registered_candidate_count=f['whole_stroke_AABB_candidates'],registered_designated_contacts=sum(bool(x['designated_contact']) for x in reg),unintended_registered_findings=len(issues),limit='The phase schedule is a test path, not passive retention. Not a collision-free installed design, Gate evaluation, load qualification, or guarantee of ejection.')
 (D/'verdict98.json').write_text(json.dumps(verdict,sort_keys=True,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
