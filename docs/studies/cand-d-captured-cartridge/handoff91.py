"""Continuous geometric invariant on actual pin lands, finite rear-tip probe and catch load."""
from math import *
import json,numpy as np
from scipy.optimize import brentq
from package91 import head92
from interlock92 import L,mid,N
from handoff85 import Eseat,Efree
def gap(q,b,r,e,err):
 a=asin(q/13.50);t=b*cos(a)-q;y=13.50*(cos(a)-1)+b*sin(a)
 return 1+e*.008-(r-e*.005)+e*err-hypot(y,max(0,-.16-e*.005-t,t-.218-e*.005))
def stops(b,r):
 f=lambda q:gap(q,b,r,1,Eseat)
 l=brentq(f,b-.8,b);h=brentq(f,b,b+.8)
 return dict(outer_q=[l,h],max_lash_deg=degrees(asin(h/13.5)-asin(l/13.5)),max_sleeve_drift_mm=.5*(asin(h/13.5)-asin(l/13.5))/(2*pi))
def cam(t,a):
 u=max(0,min(1,(t-a)/55));return 2.62*u*u*(3-2*u)
def main():
 prev=json.load(open('base/handoff89.json'));peer=json.load(open('base/gages92.json'))
 ab=[mid-.123-.600,.240,L-.766-mid-.123];cap=L-1.55*cos(pi/N);ex=sum(ab)-cap
 # Midplane through both pin axes must fit the slider assembly. Finite
 # rectangular ends span +/- .036 axially. The greatest radius along this
 # axial strip is what limits entry into each annular groove.
 def maxmin(e,misreg,half,flat=.077):
  # At least one groove must absorb e/2 radially; the straight 3:1 flank
  # runs from flat to flat+.080. If the other is on full land, needs all e.
  return [flat+.080-s/3+misreg-half for s in [e/2,e]]
 cases={}
 for k,radial_debit,ax,half in [('nominal',0,0,.036),('guide_axial_slack',0,.018,.036),('design_stack',.025+.022+.007+.006+.009,.018+.006,.034)]:
  m=maxmin(ex-radial_debit,ax,half);cases[k]=dict(excess=ex-radial_debit,max_smaller_withdrawal=m[0],max_if_other_on_land=m[1],at_least_one_far_bush_engagement=.37-m[0],if_other_is_clear_far_bush_engagement=.37-m[1],far_bush_before_axial_tip_length_tolerance=True)
 # −1/+1 phase errors on each cam independently. From monotone ramp ends:
 # main at zero through 60, stop at zero from 59 to 120. Past the first
 # independently authorized guard motion DO NOT assert both-sign retention.
 for t in [0,60]:
  assert cam(t+1,61)==0
 for t in [59,120]:
  assert abs(2.62-cam(t-1,3)+cam(t+1,121))<1e-12

 return dict(label='exploratory',old_counterexample=prev['old_actual_pin_withdrawals_at_counterexample'],spacer_in=dict(parts_length=ab,straight_land_free=cap,overfill=ex,after_spacer_removed=.24-ex,depth_cases=cases),
  nominal_dwell_intervals_with_1deg_phase_allowance=[[0,60],[59,120]],protected_until_independent_authorization_if_fixed_catch=True,
  at_175_if_authorized=[cam(175,61),2.62-cam(175,3)+cam(175,121)],at_176_if_authorized=[cam(176,61),2.62-cam(176,3)+cam(176,121)],
  primary=stops(0,.8),pilot=stops(-.410,.75),new_q_minus_036=peer['primary_at_prescribed_q_minus_0360'],new_negative_seat_peer=[-.417388,-.417373],final_catch_peer=json.load(open('base/final_peer92.json')),
  interposer_stack=dict(keeper_lost_V_travel_nominal=.24,spacer_first_pill_release_travel=.036+.064,spacer_hits_keeper_at=.095-.075,keeper_hits_dog_at=.352-.30,
  superseded_self_opening_keeper_moment_per_N=[.295-.690,.400-.690],catch_min_axial_toe_keeper_overlap_at_head_endplay=min(min(.174+d,.19)-max(.110+d,.095) for d in [-.020,.020]),catch_min_axial_stop_overlap=min(min(.174+d,.265)-max(.110+d,.083) for d in [-.020,.020]),keeper_lift_moment_Nmm_per_N=[.087-.005,.145-.005],min_toe_dip_angle_deg=degrees(atan2(.082,1.01-.352)),max_initial_toe_dip_mm=hypot(.14,.658)-.658,dog_authorized_rotation_deg=-90,
  flat_face_loaded_rotation='Revised toe generates positive torque INTO a fixed stop at mu=0, not in the negative authorizing direction. With keeper already pressing there, initial opening rotation requires keeper retreat. UNLOADED nominal .052 initial gap exceeds eccentric dip; dog has no independent anti-coast keeper and can open with kinetic/external energy. Capture of free authorization coordinate is unproved.'),
  distal_probe=dict(nose_x=-20.32,probe_x=-20.225,beam_diam=.050,maximum_withdrawal_full_dark=.095-.025,minimum_withdrawal_full_clear=.095+.025,remaining_far_bush_depth_at_beam_clear_threshold=.37-.120,
    caution='Dark with illuminated reference and healthy near-seat flag indicates tip entered calibrated bore, not load at flank. A bright beam is NOT clearance of the flange (withdrawal >=2.50 required for .08 gap). Broken nose can remain dark; require clear/reseat transitions at both ends, fault inhibit, proof load and independent flange encoder.'),
  pill_area=.072*.24,nominal_jam_axial_pin_force_at_400MPa_pill=3*.072*.24*400,per_pin_min_groove_diameters=[2*(.8-.24),2*(.75-.24)],pilot_insertion_at_true_old_new_seat=[gap(q,-.410,.75,-1,Efree) for q in [-.35947,-.41739]],
  installed_power_off_both_signs=False,scope='Straight guided sliders; no loss of capture by yaw, bending or fracture. No motor angle is counted as a pin. One captured pin through an enclosed flange slot bounds rotation in both signs with backlash, not zero take-up or contact preload. The design_stack is a proposed total debit on center distance/pin side play/short pill stack/elastic compression, not measured. Conditional proof also needs spacer remaining axially aligned and no out-of-plane bypass. Never count release after positive authorization as retained.')
if __name__=='__main__':print(json.dumps(main(),indent=2))
