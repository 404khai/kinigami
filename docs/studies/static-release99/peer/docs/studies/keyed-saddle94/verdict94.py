"""Regressions and decision boundaries on the final common installed stock."""
from verify94 import j
from head82 import dump
from math import *
def main():
 base=j('take92-reference/package92');new=j('package94');A={r['part']:r['ledger_mass_g'] for r in base['parts']};B={r['part']:r['ledger_mass_g'] for r in new['parts']}
 changes={n:B.get(n,0)-A.get(n,0) for n in sorted(A.keys()|B.keys()) if abs(A.get(n,0)-B.get(n,0))>1e-9}
 dia=j('sphere94')['nominal_upper_diameter'];h=j('allstock94');f=j('frontier94');reg=j('register94')['rows'];bad=[r for r in f['remaining'] if r.get('unresolved') or r['first_unresolved']]+[r for r in reg if not r['designated_contact'] and r['unclosed_count']]
 serv=j('servicepath94');e=j('enclose94')['linear'];cs=j('bridge94')['cam_sectors'];pin=j('gages94')['primary_at_prescribed_q_minus_0360']['new_gap_and_overlap'];yb=next(r for r in j('yaw94')['rows'] if r['tail']=='own flange' and r['drive']=='eject M3 screw')
 mins=dict(cam_vs_sector=min(r['gap_mm'] for r in cs if r['stock']=='stop closed cam'),yoke_shell=min(r['lower_mm'] for r in e if r['parts'][0]=='draw wrap yoke'),bridge_case=next(r['lower_mm'] for r in e if r['parts'][1]=='selector ring case'),own_flange_screw=yb['lower_gap_mm'],crosshead_shaft=j('local94')['crosshead_shaft_min_x_gap'],primary_flange=pin[0])
 for k,floor in zip(mins,[.50,.1945,.4444,.35,1.94,.0574]):assert mins[k]+1e-9>=floor,k
 assert not bad and not j('neighbor94')['unresolved'] and j('clear94')['pass_count']==50 and dia<=60 and pin[1]==0
 stages=['steps','clip_tool_holds','bench_and_final_release','puller_install','front_member_sweeps']
 assert not any(r.get('overlap_mm3') or r.get('unresolved_count') for g in stages for r in serv[g])
 lids=j('resolve94')['lid_exact_sweeps'];assert all(z[2]<1e-8 for a in lids.values() for z in a)
 heads=j('bindings94')['four_heads'];assert len(heads)==4 and all(not r['obstructions_at_zero'] for r in heads)
 mech=j('elastic94')['rows'];steel=max(r['max_vm_MPa'] for r in mech if r['material'].startswith('17-'));al=max(r['max_vm_MPa'] for r in mech if r['material']=='7075-T6')
 rows=[r for r in j('drives94')['rows'] if r['collar_effective_r']==3.125]
 k=next(r['thread_Nmm']/r['screw_thrust_N'] for r in rows);mu=.23;W=new['ledger_subtotal_g']*9.80665/1000
 p=(20+mu*hypot(25,40)*W)/(1-mu*mu);g=mu*p;d=sqrt(3)*5.82;b=d*cos(radians(31))-.331;arm=d+.331;ae=hypot(.87,2.23)+.044;ecc=hypot(4.95,2.23)+6.32
 D=2+2*(mu*arm+.36)/14;feedback=2*mu*(ae+.477)/14+D*(k*mu+.044)/b
 force=p+mu*((2*(p*ecc+g*(8.2+1.94))/14+g+D*(k*p+(6.32+5.82+.044)*g)/b)/(1-feedback))
 import drives94 as drv
 orig=drv.audit.layout
 try:
  drv.main()
  drive=[drv.audit.run(F=force,R=3.125,sg=s,new=True,edges=True)['gearhead_Nmm'] for s in (-1,1)]
 finally:drv.audit.layout=orig
 stock={n for n in B if n.startswith(('insert draw screw','barrel mortise insert','eject crosshead bolt'))}
 rigid=[r for r in h['contact_or_unresolved'] if stock.intersection(r['parts']) and r['same_rigid_motion'] and r['enclosure_or_rigid_overlap_mm3']>1e-8]
 assert not rigid,rigid
 dump('verdict94.json',dict(label='exploratory',mass=dict(base_g=base['ledger_subtotal_g'],trial_g=new['ledger_subtotal_g'],delta_g=new['ledger_subtotal_g']-base['ledger_subtotal_g'],by_part_delta_g=changes,ideal_continuous_ring_replacement_delta_g=pi*(10.9**2-9.7**2)*7.6*.00499,remaining_projected_support_margin_mm=new['remaining_projected_margin_mm']),isolated_station1_assumed_pressure_mesh_envelope=dict(max_steel_vm_MPa=steel,max_7075_vm_MPa=al,steel_ratio=1000/steel,aluminum_ratio=503/al,installed_yield_proven=False),covered_diameter_mm=dia,clearance_minima_mm=mins,cage_corridors=j('clear94')['pass_count'],internal_pairs=h['pair_count'],internal_parts=h['part_count'],broad_separated=h['broad_separated'],finite_separated=len(h['solid_separated']),unresolved_or_contact=len(h['contact_or_unresolved']),narrow=j('narrow94')['counts'],registered_pairs=f['cartesian_pairs'],registered_AABB_candidates=f['whole_stroke_AABB_candidates'],unintended_registered_findings=bad,service=dict(lid_pulls_mm=[12,12],front_pull_mm=serv['travel_mm'],nut_exit_x_gap_mm=serv['nut_exit_axial_gap_mm'],nut_to_skirt_after_12_turns_mm=serv['nut_to_skirt_after_12_turns_mm'],four_flange_head_gaps_mm=[r['gap'] for r in heads]),power_off_positive_capture=False,rejected_reverse_stroke_mm=-.90,ledger_mass_guide_broad_branch=dict(load_model='Single-ring/pilot table branch, Take 89 guide equations; not measured mass or measured stall.',screw_thrust_N=force,ring_push_N=p,gearhead_Nmm=drive,rating_Nmm=23.96),scope='Nominal packaging. No installed strength, loaded retention, dynamic coast, fatigue, or zero-collision acceptance. Includes finite failed release/pre-stroke evidence separately from the nominal operating sweep.'))
if __name__=='__main__':main()
