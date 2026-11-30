"""Indexed nut relative to rigid ground; positive means less engagement."""
from math import *
from scipy.optimize import brentq
from itertools import product
import sys,json
sys.path.insert(0,'base')
from handoff85 import gap
def contacts(b,r):
 def side(outer,sg):
  return brentq(lambda q:gap(q,b,r,outer),*(sorted((b,b+sg*.55))))
 lo=side(True,-1);hi=side(True,1)
 return dict(q_outer=[lo,hi],negative_stop_inner=side(False,-1),positive_stop_inner=side(False,1),
        full_backlash_deg=degrees(asin(hi/13.5)-asin(lo/13.5)),lead_slack=.5*(asin(hi/13.5)-asin(lo/13.5))/(2*pi))
def lift(t,a):u=max(0,min(1,(t-a)/55));return 2.62*(3*u*u-2*u**3)
def x(t,part):
 return lift(t,61) if part=='primary' else 2.62-lift(t,3)+lift(t,119)
def main():
 # At least .25 mm rear-bush insertion, or .08 mm fully clear. Each
 # nominal stroke can differ by .12 mm at fixed phase in the old model.
 # Therefore only dwell is credited. Geometric phase uncertainty ±1° is
 # a proposed extra allowance, not concealed inside the .12 travel budget.
 p=contacts(0,.80);s=contacts(-.410,.75)
 protected=[0,118];both=[59,60]
 # Infinite family: in [0,60] main is at zero and [59,118] stop at zero for
 # all independent ±1° shifts, follows monotonic ramp endpoints and dwells.
 for a,b,key in [(0,60,'primary'),(59,118,'pilot')]:
  for t in (a,b):
   for f in [-1,1]:assert abs(x(t+f,key))<1e-12
 assert all(abs(x(175,i)-2.62)<1e-12 for i in ('primary','pilot'))
 # An alternate bounded-step escapement has two physical bolts through
 # indexed flange: A grounded, B in shuttle with hard limits one pitch apart.
 # A trapped-key bar prevents either falling short if the other is partial.
 # Possible states are actual support (0 clear,1 partial,2 rear-bushed),
 # not commands. Include all continuous partial depths in class 1.
 states=[(2,0)];edges=[]
 while True:
  old=len(states)
  for a,b in list(states):
   for da,db in ((1,0),(-1,0),(0,1),(0,-1)):
    n=(a+da,b+db)
    if min(n)<0 or max(n)>2 or (da and b!=2) or (db and a!=2):continue
    edges.append(((a,b),n))
    if n not in states:states.append(n)
  if old==len(states):break
 assert all(max(st)==2 for st in states)
 pmax=p['full_backlash_deg'];smax=s['full_backlash_deg'];swing=18+smax
 return dict(label='exploratory',supported_primary=p,supported_pilot=s,
   old_protected_if_cam_stays_in_interval_deg=protected,old_both_worstcase_deg=both,
   old_counterexample_deg=175,old_actual_pin_withdrawals_at_counterexample=[x(175,i) for i in ['primary','pilot']],
   power_off_current_both_signs_all_phases=False,
   full_pin_can_stop_both_signs_but_reverse_catches_partial_primary=(s['negative_stop_inner']<-.17),
   mechanical_alternative=dict(actual_states=states,transition_count=len(set(edges)),shuttle_hard_travel_deg=18,
     worst_bounded_rotation_if_selector_cannot_auto_rearm=swing,axial_sleeve_drift=.5*swing/360,
     power_steps_per_4p60_stroke=ceil(4.6/(.5/20)),
     required_extra_hard_stop_radial_quasistatic_N=109.461/13.5,
     requirements=['New guided full-depth moving B bush and bilateral end stops and trapped-key bar; not present on 88.',
       'Separate positive anti-run latch: full state cannot transition on inertia or by backdrive; retaining a bolt alone does not prevent repeated cycles.',
       'Opposed-flank takeup must limit actual registration drift while either partial; 4.08° gross arrest alone can reload a withdrawing nose.',
       'Return B to start only while A is physically trapped grounded. Restore fail-closed from either endpoint before restart.',
       'Bound hard-stop impact, ±0.031 mm axial creep vs retained contact reserve, assembly/184-cycle fatigue, and only intentionally authorize guest release.']))
if __name__=='__main__':print(json.dumps(main(),indent=2,allow_nan=False))
