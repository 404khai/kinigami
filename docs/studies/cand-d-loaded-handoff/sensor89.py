"""Provisional component-level optical readout/error allocation. µm converted to mm."""
from math import *
import json
def main():
 R=13.5; rf=12.20;rc=12.34;n=800;coarse=20
 pf=2*pi*rf/n;pc=2*pi*rc/coarse;pd=2*pi*R/n
 # Two-channel quadrature of normalized reflective tracks. Errors are bounded
 # per component after subtraction of offset and scaling by measured contrast.
 def ph(err):return asin(sqrt(2)*err)
 fine_q=R*ph(.04)/n;coarse_q=R*ph(.03)/coarse
 allocated=dict(fine_phase=fine_q,hole_to_pattern_calibration=.0030,relative_radial_runout=.0020,
  readhead_seat_and_tilt=.0017,thermoelastic_local_twist=.0015,interpolation_calibration=.0008,
  latency_and_post_sample_drift=.00175)
 total=sum(allocated.values());E=.012;assert total<E
 guard=json.load(open('base/readiness87.json'))['acceptance_bands']
 # Width of registration ambiguity for independent coarse absolute phase
 # includes per-hole track clock mapping, noise and mechanical error.
 diff=coarse_q+.012+fine_q
 # Tolerance chain for absolute axial probe measurement from local flange
 # and far-bush datum. This is a design target NOT a demonstrated measurement.
 ex=sum([.004,.004,.005,.004,.003])
 return dict(label='exploratory',fine=dict(r=rf,periods=n,pitch=pf,head_angle_deg=360*6.25/n,
    error_normalized_IQ=.04,phase_error_rad=ph(.04),max_q_error=fine_q),
   coarse=dict(r=rc,periods=coarse,pitch=pc,head_angle_deg=360/(4*coarse),period_alias_margin_q=pd/2-diff),
   limits=dict(total_q_error=total,budget_q=E,allocation=allocated,dog_station_angle_deg=degrees(E/R),
    phase_windows={k:v['indicated_safe_mm'] for k,v in guard.items()},
    selected_fine_spot_diam=.025,head_OD=.60,rod_lens_OD=.35,proposed_optical_standoff=[.15,.25],
    clip_cut_radial_gap_to_inner_track=rf-.025/2-(11.50+.58),
    max_capture_to_motion_latency_ms_at_1_NUT_deg_s=1000*.00175/(R*radians(1))),
   pin_depth=dict(error_mm=ex,components_mm={'datum':.004,'edge':.004,'threshold':.005,'thermal':.004,'motion':.003},
    pos_from_full_seat=True,per_pin_indicated_full_at_most=.12-ex,per_pin_indicated_clear_at_least=2.50+ex,
    far_bush_engagement_at_full_min=.37-.12,flange_gap_at_clear_min=2.50-2.42,
    independent_channels='Direct pin flags, two normally-dark coded optical slots at the seat and clear ends per pin; proof pulse, transitions, inhibit neither/both. Separate far-bush occupancy check if pin fracture is credible.'),
   as5311=dict(absolute_step_mm=.000488,INL_ideal_magnet_25C_mm=.0056,over_temp_ideal_mm=.010,
      ideal_temp_INL_at_R13p5_if_R12=.010*R/12,warning='Pole-pair phase, not absolute hole location. Resolution and typical RMS are not installed absolute error.'),
   packaging_90=dict(fine_clocks=[206,208.8125],coarse_clocks=[229,233.5],head_xy_gap_fine=2*rf*sin(radians(2.8125/2))-.60,
    face_to_head_nominal=.20,radial_track_width_trial=.090,radial_margin_0p025_spot=(.090-.025)/2,
    target='Two concentric sinusoidal reflectance bands calibrated on the actual hole flange. Simultaneous source-modulated IQ. 20-fold absolute modulo one hole pitch; cannot identify hole number without extra unique index. Reacquire only when actual bolts physically safe.'),
   benchmark_thru_beam=dict(part='Panasonic FT-E13',head_body_diam=3,body_length=15,sleeve_diam=.25,sleeve_length=5,
    beam_diam=.125,cable_bend_Rmin=2,highspeed_range=2,installed=False,
    note='0.125 beam is not 0.020 axial accuracy. Proposed paired slits/mask or calibrated threshold; this full catalog head does NOT fit a 0.60 OD by 1.3 reservation.'),
   proposed_pin_readout=dict(each_pin='Independent seat & clear binary proof-light channels, flags cut into actual pin, not fork. Additional far-bush tip occupancy through relieved optical port. No credit if fractured segment can spoof either state.',
    witness_gap_mm=.28,flag_thickness_mm=.08,each_tip_to_flag_face_mm=.10,slit_trial_mm=.025,
    benchmark_threshold_regression='Scan each true depth against gauge under both biases, side load, full runout, dirt, both motion senses. Require measured edge shift <=.005 including optical response; otherwise shrink acceptance or inhibit. Characterize fiber/electronics/returns.'),
   fault_behavior=['Inhibit pilot insertion unless actual primary is seated and flange is in insertion band. Inhibit primary withdrawal until pilot seats and take-up is mechanically witnessed.',
    'Motion before/after checked against index and both pin-clear/seat sensors. Stale, low contrast, inconsistent pitch, jam, broken shaft or partial pin: withdraw neither; de-energize via independent cutoff and require positive capture.',
    'Independent isolation for welded drive; neither firmware nor photometry restrains an unpowered, all-clear rotor. Drift after inhibit remains a mechanical requirement.'],
   hardware_credit=False)
if __name__=='__main__':print(json.dumps(main(),indent=2,allow_nan=False))
