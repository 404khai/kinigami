"""Traceable outcome. Engineering comparisons, not a Gate or acceptance test."""
import json
def read(n):return json.load(open(n+'91.json'))
def main():
 c,w,f,r,b,d,h,e,m=map(read,['clear','wrench','fem','land','bearing','dish','handoff','escape','mortise'])
 st=max(i['all'][0] for i in f['rows'] if i['fixture']=='guides')
 return dict(label='exploratory',base_commit='3092dc70417398320920623e3c9918ca52470b1b',
  cage=dict(steel_witness_section_VM=max(i['nominal_VM'] for i in w['all_feasible_nominal_sections']),steel_cage_FE_peak=st,steel_H1025_sampled_yield_ratio=1000/st,rigid_corridors=c['pass_count'],loaded_corridors_proven=False,installed_peak_below_400_proven=False),
  guide=dict(bronze_loaded_land_max_sampled=max(x['peak'] for rr in r['relieved_mu0_FE'] for x in rr['rows']),mortise_necessary_pressure_MPa=[x['rows'][-1]['dual_ratio_MPa'] for x in m['stations']],material_qualified=False),
  handoff=dict(dwell=h['nominal_dwell_intervals_with_1deg_phase_allowance'],min_supported_depth_with_key_nominal=h['spacer_in']['depth_cases']['nominal']['at_least_one_far_bush_engagement'],positive_two_sign_geometry_while_key_captured=True,all_power_loss_states_proven=False),
  bearings=dict(old_demand_direct_margin=b['baseline_direct_s0'],actual_layout_worst=b['layouts']['dished']['rows'][-1],max_local_sampled_dish_VM=max(q['VM_peak'] for x in d['meshes'] for q in x['rows']),rating_is_installed=False),
  separation=dict(table_box=e['table_wrench_components_limits'],ideal_guide_train=e['broad_ideal'],postpilot_deficit=e['postpilot']['unsupplied'],escape_proven=False),
  next_work=['Design a continuous frame load path or wide positive anchor; resolve 7075 shell & bronze-seat elasticity, two-sided contacts, fits, wear, fatigue and loaded skew.','Bound negative rotation of the unpowered catch before authorization; test jam, fractured probe, stalled selector, impact capacity and reverse re-arm.','Demonstrate compliant loaded 6D disengagement and post-pilot recontact on the same wrench; bound nut/rail and mesh force including preload.'],gate_run=False)
if __name__=='__main__':print(json.dumps(main(),indent=2))
