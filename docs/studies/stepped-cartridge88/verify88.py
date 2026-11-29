"""Exploratory reproducibility assertions, including the required reason NOT to install this model."""
from pathlib import Path
import json
def j(stem):return json.loads(Path(stem+'.json').read_text())
STEMS=[x+'88' for x in 'phase-pairs local interval frontier neighbor register service bench sphere yaw relief drives package handoff bridge supports servicepath'.split()]+['eject87','selector87','selector_dry87']
def main():
 for s in STEMS:assert j(s)['label']=='exploratory',s
 y=j('yaw88');assert all(not r['unresolved'] and r['lower_gap_mm']>0 for r in y['rows'])
 assert next(r['lower_gap_mm'] for r in y['rows'] if r['tail']=='own flange' and r['drive']=='eject M3 screw')>=.268
 assert 0<j('sphere88')['simultaneous_lower_diameter']<=j('sphere88')['nominal_upper_diameter']<=60
 assert j('local88')['crosshead_shaft_min_x_gap']>=1.94-1e-12
 assert not any(r['unresolved_count'] for r in j('interval88')['rows'])
 f=j('frontier88');assert not any(r.get('unresolved') or r.get('first_unresolved') for r in f['remaining'])
 assert len(f['remaining'])+len(f['registered_interface'])+len(f['exterior_referred_to_SAT'])==f['whole_stroke_AABB_candidates']
 assert not j('neighbor88')['unresolved'] and len(j('register88')['rows'])==len(f['registered_interface'])
 assert not any(r[4] for r in j('neighbor88')['sample_rows'])
 for r in j('register88')['rows']:assert (r['separated_lower_gap'] or r['designated_contact']) and not any(s[3]>1e-9 for s in r['whole_branch_contact_swept_overlap_mm3'])
 for k,r in j('bench88')['rows'].items():assert not r['swept_intersections'] and ('versus supports' not in k or r['positive_swept_gap_to_obstacles_mm']>0)
 b=j('bridge88');assert next(x['gap_lower_or_capped_mm'] for x in b['bridge_rows'] if x['other']=='selector ring case')>.20
 w=b['internal_witness'];assert w['radius_mm']>.52 and min(w['center_to_mesh_triangles_mm'])>=w['radius_mm'] and not any(w['polyhedron_ball_minus_part_mm3'])
 d=j('drives88');assert max(d['selector_gearhead_Nmm'].values())<18
 assert 18<max(x['gearhead_Nmm'] for x in d['eject_35N'])<23.96
 for c in j('selector_dry87')['rows']['0.23'].values():assert c['gearhead_Nmm']<=18<c['all_power_mesh_pessimism_Nmm']<23.96
 assert not j('supports88')['unresolved']
 sp=j('servicepath88');assert sp['remaining_parts']>200 and sp['negative_control']['overlap_mm3']
 for row in sp['steps']+sp['puller_install']+sp['clip_tool_holds']+sp['front_member_sweeps']+sp['bench_and_final_release']:
  assert not row.get('overlap_mm3') and not row.get('unresolved_count'),row
  if 'other_stock_gap_mm' in row:assert row['other_stock_gap_mm']>1e-8,row
  if 'lower_gap_mm' in row:assert row['lower_gap_mm']>0
  for k in ['after_0p065_lift','released_after_0p065_mm','other_than_designated_head_seat','other_than_designated_seat']:
   if k in row:assert row[k]['lower_or_capped_gap_mm']>0,row
 assert min(min(r['seat_backing_fraction'],r['tapped_wall_fraction']) for r in sp['puller_stations'])>.999999
 assert sp['minimum_x_of_extracted_set']>sp['max_x_of_remaining_kin'] and sp['nut_exit_axial_gap_mm']>13 and sp['nut_to_skirt_after_12_turns_mm']>3
 assert next(r['lower_or_capped_gap_mm'] for r in sp['front_member_sweeps'] if r['step']=='rotating hollow nut')>.019
 print('Exploratory consistency checks complete; reject this installation.')
if __name__=='__main__':main()
