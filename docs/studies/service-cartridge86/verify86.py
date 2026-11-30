"""Internal consistency/regression checks on exploratory outputs, not a design Gate."""
from pathlib import Path
import json
def j(stem):return json.loads(Path(stem+'86.json').read_text())
outputs='phase-pairs local interval frontier neighbor bench service sphere yaw register relief eject-search material handoff package drives'.split()
def main():
 for f in outputs:assert j(f)['label']=='exploratory',f
 y=j('yaw');assert all(not r['unresolved'] and r['lower_gap_mm']>0 for r in y['rows'])
 assert 0<j('sphere')['simultaneous_lower_diameter']<=j('sphere')['nominal_upper_diameter']<=60
 assert j('local')['crosshead_shaft_min_x_gap']>1.939999
 assert not any(r['unresolved_count'] for r in j('interval')['rows'])
 f=j('frontier');assert not any(r.get('unresolved') or r.get('first_unresolved') for r in f['remaining'])
 assert len(f['remaining'])+len(f['registered_interface'])+len(f['exterior_referred_to_SAT'])==f['whole_stroke_AABB_candidates']
 assert not j('neighbor')['unresolved'] and len(j('register')['rows'])==len(f['registered_interface'])
 for r in j('register')['rows']:
  assert (r['separated_lower_gap'] or r['designated_contact']) and all(s[3]<1e-7 for s in r['whole_branch_contact_swept_overlap_mm3'])
 b=j('bench')['rows'];assert b['pcb lid versus supports']['positive_swept_gap_to_obstacles_mm']>0 and not b['front extraction after removing rear journal keeper']['swept_intersections']
 assert b['same nut forward through whole installed Kin']['swept_intersections'] and b['negative control integral rear journal collar left on']['swept_intersections']
 assert j('material')['common_sphere_radius_mm']>0 and max(j('material')['csg_ball_minus_each_part_mm3'])<1e-10
 assert j('drives')['eject_35N']['gearhead_Nmm']>25 and j('package')['remaining_projected_margin_mm']>0
 print('Exploratory consistency checks complete; the installation is rejected.')
if __name__=='__main__':main()
