"""Separate the trunnion clearance envelope from the loaded three-way DRAW stack."""
from math import *
import json
from pathlib import Path
from front85 import G0,G1,K
def main():
    e=json.loads(Path('clear85.json').read_text())['analytic']['normal_error']
    # Upper normal signed distance eta from roller-center curve in [-.026,0].
    # Straight graph with circular blends; smallest inner offset arc radius=.34.
    # The .50 journal is separated from the -.56 offset even at the deepest eta.
    xmin=-4.245-.025;xmax=-4.245+.245+.025+4.60
    y0=G0-.026;y1=G1
    # Nominal 45-deg fixed shoulder is x+y = c0; distance from roller center
    # to it minus R1.50; datum chosen by frozen contact geometry.
    c0=3.85-5.26066017177982
    def tail(x,y):return (x+y-c0)/sqrt(2)-1.50
    return dict(label='exploratory',center_u_mm=[xmin,xmax],center_y_mm=[y0,y1],
        dx_within_slot_range=[-.025,.025],normal_eta_range=[-.026,0],
        after_pose_form_budget=dict(lower_lift=.56-.50-.026-e,
            side_roof=8.05-y1-.50-e,central_land_to_journal=1.50-.50-e,
            rear_window=xmin-.50+6.20-e,front_bridge=1.255-xmax-.50-e,
            cap_wall_t=3.90-3.84-.045-.004-.004,
            slot_clear_halfwidth=.525-.50-.004-2*3.40*sin(radians(.10)/2)),
        draw_wall_upper_land_tail_gap=tail(-4.220,G0),
        centered_corridor_draw_tail_gap=tail(-4.245,y0),
        centered_stack_negative_guest_x_shift_just_to_clear=.051,
        corresponding_V_face_normal_interference=.051*cos(radians(65)),
        strict_clearance_for_independent_skew_at_simultaneous_loaded_contacts=False)
if __name__=='__main__':print(json.dumps(main(),indent=2))
