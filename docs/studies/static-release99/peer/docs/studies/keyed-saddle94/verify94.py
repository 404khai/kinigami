"""Replay invariants for an exploratory study, not acceptance criteria or an installed rating."""
import json
from pathlib import Path
def j(stem):return json.loads(Path(stem+'.json').read_text())
STEMS=[x+'94' for x in 'phase-pairs local interval frontier neighbor register service bench sphere yaw relief drives package handoff bridge supports servicepath allstock bindings resolve enclose narrow residual seats gages closure strength clear joint elastic bolt variants verdict'.split()]+['eject87','selector87','selector_dry87','mechanics89/selector89','mechanics89/split89','mechanics89/wheel89']
def main():
 for s in STEMS:assert j(s)['label']=='exploratory',s
 h=j('allstock94');n=h['part_count'];assert n*(n-1)//2==h['pair_count']==h['broad_separated']+len(h['solid_separated'])+len(h['contact_or_unresolved'])
 f=j('frontier94');assert f['cartesian_pairs']==n*n and len(f['remaining'])+len(f['registered_interface'])+len(f['exterior_referred_to_SAT'])==f['whole_stroke_AABB_candidates']
 assert len(j('register94')['rows'])==len(f['registered_interface'])
 w=j('bridge94');assert len(w['cam_sectors'])>100 and all(r['cells'] or r['enclosure_unresolved'] for r in w['cam_sectors'])
 assert j('sphere94')['simultaneous_lower_diameter']<=j('sphere94')['nominal_upper_diameter']
 assert j('servicepath94')['negative_control']['overlap_mm3'] and j('servicepath94')['remaining_parts']>200
 assert len(j('bindings94')['four_heads'])==4
 s=j('drives94');assert len(s['rows'])==32 and max(max(abs(e) for e in r['mesh_center_errors_mm']) for r in s['rows'])<1e-7
 assert max(r['gearhead_Nmm'] for r in s['rows'] if r['screw_thrust_N']==35 and r['collar_effective_r']==3.125)>15
 assert max(max(r['shaft']['relay']['independent_max_each_N']) for r in s['rows'] if r['screw_thrust_N']==53.482)<98
 b=j('bolt94');assert b['lower_axial_gap_at_all_catch_angles_mm']>7.5 and b['clock_trials_with_hits']==72
 assert b['coast']['first_pilot_vs_datum_pill_contact_deg'][0]>b['coast']['existing_stop_pilot_withdrawal_ramp_begins_deg']
 assert any(r['at_minus_090_mm3']>3.7 for r in b['complete_prestroke_obstructions'])
 a=j('joint94');assert a['minimum_wall_normal_lower_mm']>.349 and a['aluminum_tenon_feasible_uniform_pressure']['max_equilibrium_residual']<1e-7
 e=j('elastic94')['rows'];assert len(e)==6 and all(r['free_residual_max_N']<1e-6 and r['max_projection_error_mm']<1e-5 for r in e)
 k=j('verdict94');assert not k['power_off_positive_capture'] and abs(sum(k['mass']['by_part_delta_g'].values())-k['mass']['delta_g'])<1e-8
 assert [r['variant'] for r in j('variants94')['rows']]==['A','B']
 print(f'{len(STEMS)} exploratory JSON results. Replay invariants only; inspect remaining interval enclosures and mechanical limits.')
if __name__=='__main__':main()
