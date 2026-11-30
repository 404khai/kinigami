from common99 import *
use98()
from assembly98 import camstroke
from math import *
def main():
    j=json.loads((PEER/'forward-key98/key98.json').read_text())
    k=j['routed_carrier'];c=j['coast'];x=k['last_axial_overlap_mm']
    a=c['selector_unchanged_first_retained_pill_contact_deg'];w=camstroke(a[1],'stop')
    bearing=.37;assert 0<w<bearing
    # Nominal full-height face is optimistically credited right up to last overlap.
    # Single shear and face pressure comparisons use the local pivot, not global R.
    r=k['one_provisional_75Nmm_comparison']['max_tip_radius_mm'];A=.20*.19
    stress=[]
    for e in (0.,.85,.93,.943):
        l=min(k['flank_x_mm'][1]-k['flank_x_mm'][0],max(0,x-e))
        stress.append(dict(e=e,axial_overlap_mm=l,pure_shear_VM_for_75Nmm_at_least=75/r/A*sqrt(3),
             optimistic_2x_torque_ceiling_Nmm=min(500*A*r/sqrt(3),500*r*l*.20)))
    seq=[(0,0,0,0),(117,0,0,0),(117,1,0,0),(117,1,-90,0),(117,1,-90,1),(121,1,-90,1),(176,1,-90,1)]
    seq=[dict(selector_deg=t,crosshead_mm=e,catch_deg=d,spacer_out=bool(s),
              primary_withdrawal_mm=camstroke(t,'spin'),pilot_withdrawal_mm=camstroke(t,'stop')) for t,e,d,s in seq]
    assert all(abs(seq[-1][n]-2.62)<1e-10 for n in ['pilot_withdrawal_mm','primary_withdrawal_mm'])
    g=json.loads((SOURCE/'handoff91.json').read_text())['spacer_in']['depth_cases']
    emit('key99',stop_contact_deg=k['analytic_first_contact_deg'],first_pill_deg=a,
         selector_ramp_start_deg=121,free_ramp_deg=a[1]-121,pilot_withdrawal_at_block_mm=w,
         nominal_far_bush_at_block_mm=bearing-w,min_conditional_engagement_mm=g['design_stack']['at_least_one_far_bush_engagement'],
         free_screw_turns=x/.35,no_load_ring_travel_left_after_key_clears_mm=1.15-x,
         tooth_sensitivity=stress,admissible_free_coordinate_path=seq,two_sign_unconditional=False,
         note='Ramp entry is NOT loss of both stops. With spacer mechanically captured the far-bush invariant holds. At mu=0 a free screw has zero holding torque on the translational release coordinate; unloaded slot produces zero axial force, not a positive axial stop. The collision-screened unlock path can be traversed without distinguishing commands from disturbances/coast; not a claim of spontaneous motion at exact rest. No spring latch or friction credit. No certified external catch torque; 75 Nmm illustrative only.')
if __name__=='__main__':main()
