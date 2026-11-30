"""Replay invariants for an exploratory study, not acceptance criteria or an installed rating."""
import json
from pathlib import Path
def j(stem):return json.loads(Path(stem+'.json').read_text())
STEMS=[x+'92' for x in 'phase-pairs local interval frontier neighbor register service bench sphere yaw relief drives package handoff bridge supports servicepath allstock bindings resolve enclose narrow residual seats gages closure strength clear'.split()]+['eject87','selector87','selector_dry87','mechanics89/selector89','mechanics89/split89','mechanics89/wheel89']
def main():
 for s in STEMS:assert j(s)['label']=='exploratory',s
 h=j('allstock92');n=h['part_count'];assert n*(n-1)//2==h['pair_count']==h['broad_separated']+len(h['solid_separated'])+len(h['contact_or_unresolved'])
 f=j('frontier92');assert f['cartesian_pairs']==n*n and len(f['remaining'])+len(f['registered_interface'])+len(f['exterior_referred_to_SAT'])==f['whole_stroke_AABB_candidates']
 assert len(j('register92')['rows'])==len(f['registered_interface'])
 w=j('bridge92');assert len(w['cam_sectors'])>100 and all(r['cells'] or r['enclosure_unresolved'] for r in w['cam_sectors'])
 assert j('sphere92')['simultaneous_lower_diameter']<=j('sphere92')['nominal_upper_diameter']
 assert j('servicepath92')['negative_control']['overlap_mm3'] and j('servicepath92')['remaining_parts']>200
 assert len(j('bindings92')['four_heads'])==4
 s=j('drives92');assert len(s['rows'])==32 and max(max(abs(e) for e in r['mesh_center_errors_mm']) for r in s['rows'])<1e-7
 assert max(r['gearhead_Nmm'] for r in s['rows'] if r['screw_thrust_N']==35 and r['collar_effective_r']==3.125)>15
 assert max(max(r['shaft']['relay']['independent_max_each_N']) for r in s['rows'] if r['screw_thrust_N']==53.482)<98
 print(f'{len(STEMS)} exploratory JSON results. Replay invariants only; inspect remaining interval enclosures and mechanical limits.')
if __name__=='__main__':main()
