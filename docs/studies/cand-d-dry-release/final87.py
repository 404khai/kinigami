"""Take 88 final -.20 aft position; keep initial transmitted eject87 comparisons intact."""
import json
from scipy.optimize import brentq
from eject87 import run,both
def main():
 kw=dict(new=True,aftdelta=-.20)
 w=both(R=3.125,**kw)
 p=json.load(open('separation87.json'))['adverse_table'][0]['LP_dual_lower']
 return dict(label='exploratory',adopted_aft_move_mm=-.20,rejected_registered_conflict_move_mm=-.78,
  rows=[run(R=r,sg=s,**kw) for r in (2.,3.125) for s in (-1,1)],comparison_max_Nmm=w['gearhead_Nmm'],
  max_screw_thrust_certified_by_comparison_at_20=35*(20-.30)/(w['gearhead_Nmm']-.30),
  min_eff_per_mesh=brentq(lambda e:both(R=3.125,eta=e,**kw)['gearhead_Nmm']-20,.70,1),
  max_effective_rolling_mu_at_20=brentq(lambda m:both(R=3.125,muroll=m,**kw)['gearhead_Nmm']-20,.023,.075),
  adverse_thrust_lower_bound_no_thread_side_N=p,upper_torque_envelope_at_that_thrust_not_lower_bound=both(R=3.125,F=p,**kw)['gearhead_Nmm'])
if __name__=='__main__':print(json.dumps(main(),indent=2))
