"""Independent data for registered dog sequence and conditional budgets; no sensor or load validation."""
from survey86 import *
from selector85 import bound
def main():
 b=book();m=pose(b,'LOCK',0,0);sec=yz(13.50,CAMANG+18)-yz(.410,CAMANG+108)
 cases=[('negative seat',0,-.36),('insert stop',30.5,-.36),('full stop depth',59.,-.36),('center stop',59.,0.),('retract primary',89.,0.),('primary clear',117.,0.),('back off',117.,-.20),('retract stop',146.5,-.20),('both clear',176.,-.20)]
 seq=[];sweep=[]
 for label,theta,q in cases:
  p=pose(b,'LOCK',0,0,selector=theta);nu=p['rotating hollow nut'].rotate([degrees(asin(q/13.5)),0,0])
  seq.append(dict(stage=label,selector_angle=theta,actual_q_hypothesis=q,nut_deg=degrees(asin(q/13.5)),pin_nose_x=[-20.32+camstroke(theta,g) for g in ['spin','stop']],positive_depth_flag_gap=p['stop depth flag'].min_gap(p['stop depth datum'],3.),dog_and_stop_intersections=[max(0.,(p[n]^nu).volume()) for n in ['sleeve index pin','stop pilot']]))
 for th in np.linspace(-73.,176.,250):
  p=pose(b,'LOCK',0,0,selector=th);vals=[]
  for g,cam in [('spin','sleeve closed cam'),('stop','stop closed cam'),('dpin','draw closed cam')]:
   for n,k in [(g+' follower',cam),(g+' slider shoe',cam),(g+' return fork','selector 0615/06-1'),(g+' slider shoe',g+' cam follower guide 0'),(g+' slider shoe',g+' cam follower guide 1')]:
    vals.append(round(max(0.,(p[n]^p[k]).volume()),8))
  sweep.append([th,vals])
 eta=.84;T=45*17.675/2*tan(atan(.5/(pi*17.675))+atan(.23/cos(pi/6)))+9
 ring=T/(102/14*eta**2);sel={}
 # At most one planet carries all tangential force. No circulation/preload bound measured.
 # Sun stationary/carrier bushes; bound full max speed on both as a conservative total.
 for g in ['primary','pilot']:
  for d in [2.,12.942]:
   c=bound(g,.23,.46,dwell=d,W=1.9,l1=2.15);tc=c['upper_Nmm']
   coef=.23*(.55+2*.39*8/15)/(1.12*cos(radians(20)))
   gh=(tc/(5*eta**2)+.30)/(1-coef)
   sel[g+' dormant '+str(d)]=dict(cam=c,sun_required_Nmm=gh,gearhead_margin_Nmm=25-gh,minimum_motor_gearhead_efficiency=gh/(.156*256),planet_journal_and_sun_loss_coefficient=coef,additional_mesh_loss_each=1-eta,independent_input_drag_Nmm=.30,one_planet_max_tooth_normal_N=gh/(1.12*cos(radians(20))))
 fxy=23.63
 dump('handoff86.json',dict(label='exploratory',stages=seq,selector_1deg_rows=sweep,selector_rows_order='for each primary, stop, draw: follower/cam, shoe/cam, fork/motor, shoe/left and right C-way',angular_grid_windows_mm=[[-.46,-.25],[-.17,.12],[-.235,-.185]],hypothesized_q_read_accuracy_mm=.012,fully_seated_q_uncertainty_mm=[-.0711,.0711],max_seat_normal_N=fxy,stop_projected_bearing_full_flange_MPa=fxy/(1.50*2),rear_bush_nominal_tip_engagement_mm=.37,main=dict(thread_output_including_reserves_Nmm=T,gearhead_Nmm=ring,continuous=25,rated_motor_times_best_gearbox_efficiency_Nmm=.156*256*.60,min_internal_efficiency=ring/(.156*256)),selector=sel,limitations=['Direct-on-nut scale and pilot shoulder/flag locate separate datums; scale, readout, torque load-path support and elastic error have no characterized instrument. Do not withdraw either pin if witness or supported torque is absent.','Provisional collar pressure eccentricity <=.15 mm, pad self-stress, pin drag, bearing losses, dormant load and efficiency are NOT installed upper bounds. No guaranteed gearhead duty, mid-sequence backdrive containment or positive holding on loss of drive. Tiny module teeth, 16T undercut, unequal load and carrier-pin stress unqualified.','Dry draw-track extraction and worst angular disturbance are not certified. Main drive must hold q through actual nose clearance, not through a fixed dwell.']))
if __name__=='__main__':main()
