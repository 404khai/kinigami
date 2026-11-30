"""No Gate execution: convert inherited actual-nut intervals to indicated accept bands."""
import json
from math import asin,degrees
def main():
 h=json.load(open('base/handoff85.json'))
 domains={k:h[k] for k in ['stop_insertion_actual_q','primary_permitted_actual_q','stop_withdraw_actual_q']}
 # Candidate instrument bound is *total* indicated-to-actual error, not just scale resolution.
 E=.012
 windows={k:dict(actual_mm=v,indicated_safe_mm=[v[0]+E,v[1]-E],remaining_halfwidth_mm=(v[1]-v[0])/2-E)
          for k,v in domains.items()}
 return dict(label='exploratory',q_sensor_total_error_assumed_mm=E,angle_equivalent_deg=degrees(asin(E/13.5)),
  working_shortfall_from_seat_not_sensor_spec_deg=h['guaranteed_shortfall_deg'],acceptance_bands=windows,
  constraints=[
   'Verify actual flange registration and each full-depth/retracted dog; phase, commanded motor or drive-side hub angle is insufficient.',
   'Separate torque carry and flank-load-off indication; fail closed on partial insertion, jam, lost encoder or welded drive.',
   'Show passive seated two-sign force path, actual take-up force independent of retention and bounded backlash with a recessed contact.',
   'Provide a positive safe transition or enforce and validate fail-safe/recovery if main drive loses power between pins.',
   'Prove force-limited six-DOF alignment before seating and safe reverse under the SAME service/table/fault wrenches, not prescribed pose.',
   'Bound loaded skew, equilibrium and compliance through DRAW, unlock, eject and return; ring capture and physical neighbour clearance.',
   'Qualify tip/cheek/pin/gear edge, shaft, housing, attachment, wear and fatigue; verify overhung loads and shock.',
   'Prove toleranced gear, guide, bridge and extraction/tool access with sleeve, bearing, keys, ties and leads installed.',
   'Characterize efficiency, self-stress, minimum supply, duty, drag, calibrated observables and actual phase fault discrimination.',
   'Independent reviewer records G6 rationale on frozen successor; no automatic pass from Take 88 packaging.'
  ],official_status='Q100 prior v7 failed G6; R10 blocked. This study changes no decision, criteria or declaration.')
if __name__=='__main__':print(json.dumps(main(),indent=2))
