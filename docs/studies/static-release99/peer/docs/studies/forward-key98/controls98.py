"""Release, loaded signs, unpowered escape coordinates and incompatibility controls."""
from assembly98 import *
from trial98 import trial
def main():
 raw=book();old=pose(raw,'PARK',0,0,True)
 oq=M(old['annular ejector'].to_mesh64());ob=M(old['guest eject boss'].to_mesh64())
 negative={str(x):overlap(sx(oq,x),ob) for x in [0,.60,.90,1.,1.20]}
 assert 9.48<negative['0.9']<9.50,negative
 B=Book(raw);k,tip,w,c=stock(B)
 installed=assembly();m=pose98(installed,'PARK',0,0,True)
 d=installed['transfer rotary catch'][0];datum=pose(raw,'PARK',0,0,True)
 # The flat-to-flat barrier: transform the far tip corner into wheel frame;
 # it is inside the (wider) wheel polygon at first contact, not outside the rim.
 root=brentq(lambda a:.57*sin(a)+.095*cos(a)-.110,0,.12)
 footprint=.57*cos(root)-.095*sin(root)
 # A finite penetration on the path from 0 to -90 excludes free rotation
 # without treating every imposed later sample as a reachable state.
 axial=float(bb(w)[3]-bb(tip)[0])
 p=ik.pivot[1:];fn=lambda e,m:sx(m['annular ejector'],e)
 sw=linear_sweep(m['annular ejector'],1.0)
 ge={n:dict(gap_mm=sw.min_gap(q,1.),overlap_mm3=overlap(sw,q)) for n,q in datum.items() if n.startswith('guest ')}
 ring=m['annular ejector'];boss=datum['guest eject boss']
 recess=Book(raw);stock(recess,True)
 # Entire carrier-to-stock sweep for release. Remove its joined parent rod.
 # At selector 117, the forbidden forced rotation is replaced by actual
 # authorized dog rotation only AFTER forward clearance. When testing ring
 # translation, do not treat the rods as stationary obstacles.
 mm=pose98(installed,'LOCK',0,0,True,selector=117,auth=0)
 arm=linear_sweep(k,1.0);unrelated={n:v for n,v in hits(arm,mm).items() if n not in ['pushrod 60','transfer rotary catch']}
 cap=ik.guardcap(w);cap_obs={n:v for n,v in hits(cap,mm).items() if n not in ['pushrod 60','transfer rotary catch']}
 # Explicit all unrelated stationary-at-117 parts; analytic transfer link
 # and guard motion have their own gage test. Proof applies on this branch only.
 angular=ik.guardcap(w);pre=hits(angular,datum);rawhits=hits(k,datum)
 mf=radians(6);front=bb(w)[3];end=bb(tip)[0]
 path=[]
 for e,a,s,auth in [(0,0,0,0),(0,0,117,0),(1,0,117,0),(1,-45,117,.5),(1,-90,117,1),(1,-90,117,2),(1,-90,117,3),(1,-90,121,3),(1,-90,176,3)]:
  z=ik.turn(d,a);mm=pose98(installed,'LOCK',0,0,True,selector=s,auth=auth)
  add={n:v for n,v in hits(ik.turn(w,a),mm).items() if n not in ['pushrod 60','transfer rotary catch']}
  addk={n:v for n,v in hits(sx(k,e),mm).items() if n not in ['pushrod 60','transfer rotary catch']}
  path.append(dict(forward_mm=e,catch_deg=a,selector_deg=s,guard_auth=auth,to_catch_mm3=overlap(sx(k,e),z),other_wheel_hits=add,other_carrier_hits=addk))
 _,arm2,rail2,tip2,w2,k2=trial(Book(raw))
 mm=pose(raw,'PARK',0,0,True)
 straight=dict(key_box_mm=bb(k2).tolist(),slot_band_mm=bb(w2)[[0,3]].tolist(),forced_6deg_mm3=overlap(ik.turn(w2,-6),k2),free_x_clear_mm=bb(w2)[3]-bb(tip2)[0],park_stock=hits(k2,mm),whole_eject_key_sweep_against_stationary_park=hits(linear_sweep(k2,8.1),mm),note='True fore-projecting terminal tongue; local wheel/key clears after +stroke, but its carrier is physically infeasible. No cut made to the existing lock bushing, guide, fork or pill to excuse these clashes.')
 pil=raw['stop pilot'][0];pid=raw['transfer pilot pill'][0].translate(.214*ik.U)
 ang=brentq(lambda s:camstroke(s,'stop')-camstroke(121,'stop')-.001,121,176)
 orig=json.load(open('bolt94.json'))['coast']
 before=raw['transfer guide block'][0];after=installed['transfer guide block'][0]
 emit('key98',dict(label='exploratory',straight_terminal_finger=straight,routed_carrier=dict(axis=ik.pivot.tolist(),flank_x_mm=[float(bb(w)[0]),front],slot_global_radius_mm=np.linalg.norm(p+[-.47,0]),stock_without_windows=rawhits,windows_removed_mm3_and_components=c,original_guide_block_component_volumes=sorted(x.volume() for x in before.decompose()),revised_guide_block_component_volumes=sorted(x.volume() for x in after.decompose()),rod_components=len(installed['pushrod 60'][0].decompose()),catch_components=len(d.decompose()),rod_crosshead_union_overlap_mm3=overlap(m['pushrod 60'],m['eject crosshead']),actual_catch_to_wheel_mm3=overlap(raw['transfer rotary catch'][0],w),park_gap_mm=k.min_gap(d,.5),analytic_first_contact_deg=degrees(root),corner_local_u_abs_mm=footprint,forced_catch_6deg_overlap_mm3=overlap(ik.turn(d,-6),k),last_axial_overlap_mm=axial,released_1mm_gap_mm=sx(k,1.).min_gap(d,.5),zero_friction_axial_component_from_slot_sidewall_per_unit_normal=0.,one_provisional_75Nmm_comparison=dict(max_tip_radius_mm=hypot(.57,.095),force_at_least_N=75/hypot(.57,.095),nominal_single_shear_MPa_at_least=75/hypot(.57,.095)/(.20*.19),actual_catch_disturbance_torque_known=False),prestroke_at_selector117_other_hits=unrelated,wheel_whole_rotation_cap_at_117_other_hits=cap_obs,release_path=path),
 face=dict(unmodified_guest=True,ring_shift_aft_mm=SHIFT,crosshead_datums_shifted=False,old_face_first_contact_mm=.60,new_face_first_contact_mm=bb(boss)[0]-bb(ring)[3],ring_connected_components=len(ring.decompose()),whole_1mm_prestroke_against_every_guest=ge,old_ring_boss_controls_mm3=negative,new_ring_boss_controls_mm3={str(x):overlap(fn(x,m),boss) for x in [0,.944,1.,1.10,1.15,1.20]},separate_guest_recess_with_original_ring_overlap_at_1p20_mm3=overlap(fn(1.20,datum),recess['guest eject boss'][0]),guest_travel_after_first_contact_mm=8.1-(bb(boss)[0]-bb(ring)[3]),original_guest_travel_mm=7.5),
 coast=dict(selector_and_catch_separate=True,selector_reaches_withdrawal_onset_deg=121,selector_unchanged_first_retained_pill_contact_deg=orig['first_pilot_vs_datum_pill_contact_deg'],selector_at_0p001mm_of_pilot_withdrawal_deg=ang,at_121_pilot_to_pill_gap_mm=pil.translate([camstroke(121,'stop'),0,0]).min_gap(pid,.50),frictionless_screw_turns_for_release=axial/.35,engaged_catch_block_if_crosshead_axially_held=True,independent_positive_crosshead_hold=False,installed_power_off_capture=False),limits='Returning tooth on a rigid forward rod, not a successful straight fore-pointing finger. The selector is NOT the catch. A free screw or initial axial velocity can remove the key before the ring hits any guest. Modeled carrier join and clearance checks are neither an attachment rating nor an installed shock, wear, tolerancing or actuator proof.'))
if __name__=='__main__':main()
