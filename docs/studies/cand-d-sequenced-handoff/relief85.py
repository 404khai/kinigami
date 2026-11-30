"""Optional paired aft taper and lower cheek relief; analytic support, not a jam test."""
from math import *
import json
from pathlib import Path
def main():
    th=radians(8);c=cos(radians(40));s=sin(radians(40))
    def head(x):return min(4.30,4.30+.15*(x+5.60))
    # Rotate a transverse plane normal about any transverse axis: axial component
    # <=sin(th), transverse component perturbation <=1-cos(th) (Rodrigues).
    xknots=(-6.761,-5.60,.70,.73)
    vals=[head(x)+abs(.70-x)*sin(th)+4.6*(1-cos(th)) for x in xknots]
    gap=5.25-max(vals);bump=.010+2*4.60*sin(radians(.10)/2)+.004
    u=max(json.loads((Path('base')/'retention83.json').read_text())['extra_020']['station_disp'][6:])
    # Stock left BELOW the capsule bottom (.525 R) at one side of a cheek.
    def ligament(t):return 4.89-.525-max(4.25,(5.25-s*t)/c)
    return dict(label='exploratory',support_knots_mm=dict(zip(xknots,vals)),support_max_mm=max(vals),
        min_cheek_or_arm_gap=gap,after_roll_shift_form=gap-bump,allowable_total_form_roll_shift=gap,
        lower_ligament_mm={str(t):ligament(t) for t in (2.90,3.04,3.10,3.20,3.28)},
        min_abs_t_for_untrimmed_floor=(5.25-c*4.25)/s,
        aft_taper_shoulder_axial_keepout=-5.260661-u-.15-(-5.60),
        rear_centerline_plane_margin=head(-6.761)-4.60*c,
        other_parts_unchecked=['roller','pilot','V seats','eject ring/guest flange','neighbor body'],
        plate_front_to_x_swept_min=(.70-7.461-4.6*sin(th)) - (-8.205))
if __name__=='__main__':print(json.dumps(main(),indent=2))
