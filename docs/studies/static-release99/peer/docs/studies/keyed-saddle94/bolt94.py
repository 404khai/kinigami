"""Finite parked/withdrawal witnesses; do not equate clearance to engagement."""
from survey94 import *
from servicepath94 import sweep
def main():
 b=book();Q=lambda n:b[n][0];m=pose(b,'PARK',0,0);dog=Q('transfer rotary catch');lug=Q('eject crosshead bolt');xg=bb(dog)[0]-bb(lug)[3]
 # No rotation around X changes this interval. Covers every release angle,
 # even if the nominal body radius and radius about the dog pivot are confused.
 xcontrol=float(bb(dog)[0]-(-24.46))
 tests=[]
 for a in range(0,360,5):
  q=loc(box((-25.75,-24.95),(8.90,10.10),(-.50,.50)),a)
  hit=sorted([[k,(q^z).volume()] for k,z in m.items() if not k.startswith('eject crosshead') and cand(bb(q),bb(z)) and (q^z).volume()>1e-8])
  tests.append(dict(clock_deg=a,hits=hit))
 at=ik.turn(dog,-90);forced={}
 for u in [0.,18.,90.]:
  z=ik.turn(dog,-u);forced[str(u)]=dict(lug_gap_capped_40mm=z.min_gap(lug,40.),lug_overlap=(z^lug).volume())
 # Testing only the pad would miss collisions of the assembly driving it.
 # Whole moving stock vs all others; named work contacts are retained.
 rows=[]
 for n,q in m.items():
  if b[n][1]!='eject':continue
  start=q;end=q.translate([-.9,0,0]);bbox=np.r_[bb(end)[:3],bb(start)[3:]]
  for k,z in m.items():
   if b[k][1]=='eject' or not cand(bbox,bb(z)):continue
   v0=max(0,(start^z).volume());v1=max(0,(end^z).volume())
   if v1<1e-7:continue
   lo,hi=0.,.90
   for _ in range(18):
    mid=(lo+hi)/2
    if (q.translate([-mid,0,0])^z).volume()>1e-7:hi=mid
    else:lo=mid
   rows.append(dict(parts=[n,k],home_volume_mm3=v0,at_minus_090_mm3=v1,sample_bracket_positive_overlap_mm=[lo,hi]))
 # A local independent lockout: build a keyed wheel overlapping the existing
 # rear dog head and a finite pin. Isolate this proof-of-concept from the
 # installed ledger: no carrier, remote transmission, drive or return assumed.
 c=ik.pivot[1:];yp,zp=c+np.array([0,.32])
 pin=cyl((-17.60,-17.02),.086,yp,zp)
 wheel=cyl((-17.43,-16.904),.48,*c)-cyl((-17.46,-16.87),.100,yp,zp)
 augmented=dog+wheel
 v90=(ik.turn(augmented,-90)^pin).volume()
 def gap(a):return ik.turn(augmented,-a).min_gap(pin,.5)
 lo,hi=0.,18.
 for _ in range(25):
  a=(hi+lo)/2
  if gap(a)>1e-8:lo=a
  else:hi=a
 withdrawn=pin.translate([-.9,0,0])
 retry=dict(lever_mm=.32,pin_OD_mm=.172,first_stop_bracket_deg=[lo,hi],positive_forced_overlap_at_18deg_mm3=(ik.turn(augmented,-18)^pin).volume(),pin_contact_force_for_75_Nmm=75/.32,pin_nominal_single_shear_for_75_Nmm_MPa=(75/.32)/(pi*.086**2),parked_dog_and_new_wheel_union_components=len(augmented.decompose()),retracted_axial_gap_to_wheel_mm=bb(wheel)[0]-bb(withdrawn)[3],clear_unloaded_parked_parts=[n for n,q in [('wheel',wheel),('pin',pin)] if not any((q^z).volume()>1e-8 for k,z in m.items() if k not in ('transfer rotary catch',) and cand(bb(q),bb(z)))],limit='Local alternate not installed/in mass ledger; unrealistic proof shear, no machined shaft/key/carrier strength, no positive independent transmission or commanded release. Not an accepted substitute.')
 # Guard retained: calculate the first incompatible actual cam-driven pilot
 # with captured bar. Selector path starts in LOCK and passes the ramp onset;
 # impossible posed penetrations after first contact are not accessible states.
 pilot=Q('stop pilot');pill=Q('transfer pilot pill').translate(.214*ik.U)
 lo,hi=121.,176.
 for _ in range(28):
  a=(lo+hi)/2
  if pilot.translate([camstroke(a,'stop'),0,0]).min_gap(pill,.2)>1e-8:lo=a
  else:hi=a
 dump('bolt94.json',dict(label='exploratory',parked_lug_bounding_box=bb(lug).tolist(),catch_bounding_box=bb(dog).tolist(),lower_axial_gap_at_all_catch_angles_mm=xg,archived_unbacked_lug_axial_control_mm=xcontrol,actual_lug_catch=forced,R9p5_body_radius_72_clock_trials=tests,clock_trials_with_hits=sum(bool(r['hits']) for r in tests),complete_prestroke_obstructions=rows,coast=dict(catch_rotational_coordinate_independent_of_selector=True,existing_stop_pilot_withdrawal_ramp_begins_deg=121.,first_pilot_vs_datum_pill_contact_deg=[lo,hi],permitted_path_if_guard_free='At 117 deg rotate dog 0 to -90, lift keeper .45, withdraw spacer .49, continue to 176. Eject coordinate remains parked throughout. See gages/closure for authorized geometrical corridors. No work or inertia bound; this does not predict a spontaneous release.',conclusion='Remote lug imposes no stop on selector or unloaded catch at mu=0. Other interlock parts limit subsequent motion if held engaged. Ramp access is not proof of actual release.'),diagnostic_local_lockout=retry,limits='Park datum only for negative pre-stroke; one finite intrusion defeats the proposed path. Exact R9.5 lug has no modeled connection to remote catch; do not infer shock reliability.'))
if __name__=='__main__':main()
