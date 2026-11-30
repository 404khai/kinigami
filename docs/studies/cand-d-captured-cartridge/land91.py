"""Third 92 land: conditional center-of-pressure, dry skew, mortise retention."""
from rib91 import run
from support91 import *
from scipy.optimize import brentq
def main():
 lim=[]
 for loss in [0.,.010,.020,.040]:
  theta=brentq(lambda t:.60*tan(t)+.75*(1/cos(t)-1)+loss-.070,0,.3)
  lim.append(dict(total_extra_radial_error=loss,theta_strict_limit_deg=degrees(theta)))
 rx=[]
 for beta in [0.,.5,1.,2.,3.]:
  mu=tan(atan(.23)+radians(beta));q=audit(mu,[(0.,0.)],.29)
  r=ribs(q,1.2,1.60,3.40,half=.29);rx.append(dict(max_contact_normal_tilt_deg=beta,effective_axial_to_transverse=mu,normals=q['normal'],spring_thrust_upper=q['component_abs'][0],estimated_peak_section_VM=max(z['nominal_vm_sampled'] for z in r)))
 nom=solve(table(),[-14.75,-10.21,-10.21],0,0)[0]
 # Only the two flaring tangential side flanks can react inward pull
 # in an unbonded, open-to-bore zero-friction conformal socket.
 slope=.9/5.76;h=9.935-sqrt((9.70*cos(pi/96))**2-1.70**2);A=2*1.20*h*slope
 return dict(label='exploratory',radial_separation=lim,relieved_mu0_FE=[run(z,'relieved') for z in [.24,.15,.095]],
  dry_axial_contact_sensitivity=rx,frame_joint=dict(inward_pull_N=nom[3],max_positive_radial_projected_side_area_mm2=A,mu0_contact_pressure_necessary_MPa=nom[3]/A,outer_barrel_ligament_min_radial_mm=10.90*cos(pi/96)-hypot(9.985,1.70),nominal_root_force_N=(-nom[3:5]).tolist(),nominal_root_twist_Nmm=abs(nom[4])*(9.70-3.64),socket_clearance_per_side_vs_radial_slack_ratio=1/slope,fastener_or_bond_rating=None),
  scope='Alternative R1.51 housing x±.60, central R.782 x±.20, conical .09 axial blend to R.852 end relief. Open ends stay clear if radial center error incl loaded motion plus rod tilt/curvature, housing strain, runout/tolerance are within limit. Eq uses nominal center gap .032 plus .60 tan(theta)+.75(sec(theta)-1)+additional error < .102. Supplied beta for working contact NORMAL, not pose command. Cone slope .07/.09 can add axial reaction; do NOT use .23 alone if loaded working normal tilts. Native FE loads straight land only, not conical-edge contact. Mortise bound optimistic: ideally conformal side flanks over entire .385 mm maximum penetration, no gap, friction or anchors; projection bound from flared side normals; no credit for a positive fastener. Required peak normal pressure not von Mises or allowable. Remaining roof ligament is geometry, not bending/shear or fatigue strength.')
if __name__=='__main__':print(json.dumps(main(),indent=2))
