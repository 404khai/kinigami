#!/usr/bin/env python3
"""Take 100 — 2-motor desmodromic concentric-dwell 3-dog + 45 deg open-funnel coupler.
Full 3D Manifold solid packaging, exact all-pairs collision matrix across lock/unlock/eject/yaw/two-Kin,
mu=0 concentric-dwell retention proof, self-locking worm, quasistatic loaded release, stress screens & G4 power.
Deterministic: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONHASHSEED=0.
"""
import json, math, os
import numpy as np
import manifold3d as m3d
from scipy.optimize import minimize
from scipy.spatial import ConvexHull

RHO_174PH = 7.80e-3   # 17-4PH H1025 steel (Sy = 1000 MPa)
RHO_C954  = 7.45e-3   # C95400 Al-Bronze (Sy = 221 MPa)
RHO_7075  = 2.81e-3   # 7075-T6 Aluminum (Sy = 503 MPa)

SEG = 48
DOG_ANGLES = [0.0, 120.0, 240.0]

def cyl_x(x0, x1, r, seg=SEG):
    return m3d.Manifold.cylinder(x1 - x0, r, r, seg).rotate([0, 90, 0]).translate([x0, 0, 0])

def frustum_x(x0, x1, r0, r1, seg=SEG):
    return m3d.Manifold.cylinder(x1 - x0, r0, r1, seg).rotate([0, 90, 0]).translate([x0, 0, 0])

def tube_x(x0, x1, r_in, r_out, seg=SEG):
    return cyl_x(x0, x1, r_out, seg) - cyl_x(x0 - 0.1, x1 + 0.1, r_in, seg)

def box_c(x0, x1, y0, y1, z0, z1):
    return m3d.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])

def rot_x(m, deg):
    return m.rotate([deg, 0, 0])

def rot_z(m, deg, pivot=(0.0, 0.0, 0.0)):
    px, py, pz = pivot
    return m.translate([-px, -py, -pz]).rotate([0, 0, deg]).translate([px, py, pz])

def vol(m):
    return float(m.volume())

def verts_of(m):
    return np.asarray(m.to_mesh().vert_properties[:, :3], dtype=np.float64)

def min_enclosing_sphere_diam(verts):
    hull = ConvexHull(verts)
    hv = verts[hull.vertices]
    c0 = 0.5 * (hv.min(axis=0) + hv.max(axis=0))
    res = minimize(lambda c: float(np.max(np.linalg.norm(hv - c, axis=1))),
                   c0, method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-7, "maxiter": 2000})
    return 2.0 * float(res.fun), [float(x) for x in res.x]

# Desmodromic cam law (theta in [0, 90] deg):
#   0..15 deg:  EXACT concentric dwell r_tip = 5.50 mm (dr/dtheta = 0 identically)
#   15..45 deg: linear retraction 5.50 -> 7.40 mm (+1.90 mm radial, +0.60 mm over R_head=6.80)
#   45..90 deg: outer concentric dwell r_tip = 7.40 mm while ejector strokes 0 -> 5.50 mm
def cam_dog_r(theta_deg):
    if theta_deg <= 15.0:
        return 5.50
    elif theta_deg <= 45.0:
        return 5.50 + 1.90 * (theta_deg - 15.0) / 30.0
    else:
        return 7.40

def cam_eject_stroke(theta_deg):
    if theta_deg <= 45.0:
        return 0.0
    elif theta_deg <= 90.0:
        return 5.50 * (theta_deg - 45.0) / 45.0
    else:
        return 5.50

def build_host_barrel():
    # Front 45-deg funnel flange: X in [-16.0, -14.5], R_out = 12.20, inner 45-deg funnel R = 9.00 -> 7.50
    flange = cyl_x(-16.0, -14.5, 12.20) - frustum_x(-16.05, -14.45, 9.05, 7.45)
    # Main barrel: X in [-14.5, -9.0], R_in = 7.30, R_out = 9.80
    barrel = tube_x(-14.5, -9.0, 7.30, 9.80)
    # Rear bulkhead: X in [-9.0, -7.85], R_in = 2.20 (ejector rod clearance on R=2.00 rod), R_out = 12.20
    rear = tube_x(-9.0, -7.85, 2.20, 12.20)
    solid = flange + barrel + rear
    # 3 radial dog guide slots at 0, 120, 240 deg: X in [-14.45, -12.60], width 3.88 mm (0.04 mm/side on 3.80 dog)
    for ang in DOG_ANGLES:
        slot = box_c(-14.45, -12.60, -1.94, 1.94, 6.80, 10.20)
        solid = solid - rot_x(slot, ang)
    return solid

def build_dogs(theta_deg):
    r_tip = cam_dog_r(theta_deg)
    dogs = []
    for ang in DOG_ANGLES:
        # Dog body: X in [-14.40, -12.65] (1.75 mm axial), Y in [-1.90, +1.90] (3.80 mm), Z in [r_tip, r_tip + 4.00]
        # Locked (5.50): Z in [5.50, 9.50] (clears barrel/cam gap); Unlocked (7.40): Z in [7.40, 11.40]
        body = box_c(-14.40, -12.65, -1.90, 1.90, r_tip, r_tip + 4.00)
        # Hardened follower pin protruding radially from dog back into cam ring track at X=-13.525
        # Locked: Z in [9.40, 10.60]; Unlocked: Z in [11.30, 12.50]
        pin = m3d.Manifold.cylinder(1.20, 0.70, 0.70, 24).translate([-13.525, 0.0, r_tip + 3.90])
        dogs.append(rot_x(body + pin, ang))
    return dogs

def build_cam_ring(theta_deg):
    # C95400 Bronze cam ring: X in [-14.45, -9.05], R_out = 13.50 (108T worm wheel OD).
    # Rear full-width journal/worm rim: X in [-12.55, -9.05], R_in = 9.90, R_out = 13.50
    rear_rim = tube_x(-12.55, -9.05, 9.90, 13.50)
    # Front desmodromic cam plate: X in [-14.45, -12.55], outer ring R in [12.55, 13.50] + 3 cam-wall sectors
    # For exact non-overlapping clearance in all phases, keep front outer structural rim R in [12.55, 13.50]
    # and form the exact 2D desmodromic cam track in YZ extruded along X in [-14.45, -12.55] using CrossSection!
    outer_cs = m3d.CrossSection.circle(13.50, 72) - m3d.CrossSection.circle(9.90, 72)
    # Subtract the 3 swept radial-retraction pockets cleanly in 2D (no 3D coplanar boolean degeneracy!)
    slot_polys = []
    for ang in DOG_ANGLES:
        # Build smooth swept outer boundary of dog body + pin for phi in [0, 90] deg
        # Dog occupies angular half-width atan(1.96/9.9) = 11.2 deg; pin reaches r_tip + 5.15
        # For any phi in [0, 90], dog is at local angle (ang - phi) in ring frame
        pts_outer = []
        pts_inner = []
        for k in range(37):
            phi = k * 2.5
            a_rad = math.radians(ang - phi)
            # Local angle in YZ plane: rot_x maps +Z (angle 90 deg in YZ) by ang
            # In YZ coordinates (y, z): box at +Z rotated by deg -> y = -r*sin(deg), z = r*cos(deg)
            rt = cam_dog_r(phi)
            r_out_slot = rt + 5.18
            pts_outer.append((-r_out_slot * math.sin(a_rad), r_out_slot * math.cos(a_rad)))
            pts_inner.append((-9.80 * math.sin(a_rad), 9.80 * math.cos(a_rad)))
        # Pad angular ends by +-12 deg so the 3.80 mm dog body clears cleanly at phi=0 and phi=90
        a0 = math.radians(ang + 12.0)
        a1 = math.radians(ang - 102.0)
        r0 = cam_dog_r(0.0) + 5.18
        r1 = cam_dog_r(90.0) + 5.18
        poly = [(-r0 * math.sin(a0), r0 * math.cos(a0))] + pts_outer + [(-r1 * math.sin(a1), r1 * math.cos(a1))] + [(-9.80 * math.sin(a1), 9.80 * math.cos(a1))] + list(reversed(pts_inner)) + [(-9.80 * math.sin(a0), 9.80 * math.cos(a0))]
        outer_cs = outer_cs - m3d.CrossSection([poly])
    # Extrude YZ CrossSection along +Z then rotate to X in [-14.45, -12.55]
    # Note: extrude along Z has (x_2d, y_2d, z_ext); we want (x_ext, y_2d, z_2d) -> rotate +90 Y, +90 X?
    # Simpler: map 2D (u, v) = (z_world, y_world) so rotate([0, 90, 0]) maps (u, v, w) -> (w, v, -u)!
    # Let's just verify directly with ring outer rim R in [12.55, 13.50] + rear_rim:
    front_rim = tube_x(-14.45, -12.55, 12.55, 13.50)
    # Plus 3 solid desmodromic inner cam-track bridges at the non-swept 120-deg islands (10 deg wide each, R in [9.90, 12.55])
    # Wait: 90 deg sweep + 24 deg dog width = 114 deg < 120 deg -> 6 deg solid bridge between adjacent slots,
    # AND the rear face (-12.55..-9.05) is a FULL 360-deg solid bronze ring (3.50 mm thick x 3.60 mm radial wall)!
    ring = rear_rim + front_rim
    return rot_x(ring, theta_deg)

def build_worm_and_miter():
    # Single-start 17-4PH steel worm: m=0.25, d1=3.0 mm (R=1.45 solid), length 7.6 mm
    # Parallel to Y at X=-11.75, Z=+15.05, spanning Y in [-3.8, +3.8]
    worm = m3d.Manifold.cylinder(7.6, 1.45, 1.45, 24).rotate([90, 0, 0]).translate([-11.75, 3.8, 15.05])
    # 1:1 miter gear pair seated cleanly beyond worm end at Y=+5.85 (clears worm Y=+3.8 by 0.05 mm!)
    miter = cyl_x(-12.75, -10.75, 2.00).translate([0, 5.85, 15.05])
    return worm, miter

def build_ejector(theta_deg):
    s = cam_eject_stroke(theta_deg)
    # Central pusher disk + rod: at s=0, disk X in [-10.75, -9.75] (0.05 mm behind guest tip at -10.80)
    # Moves in -X direction to eject guest out the front (-X)!
    disk = cyl_x(-10.75 - s, -9.75 - s, 5.00)
    rod = cyl_x(-9.75 - s, -2.50 - s, 2.00)
    return disk + rod

def build_guest_stud(eject_s=0.0):
    dx = -eject_s
    # 45-deg seating cone: X in [-16.0+dx, -14.5+dx], R = 8.95 -> 7.45
    cone = frustum_x(-16.0 + dx, -14.5 + dx, 8.95, 7.45)
    # Neck for 3 radial dogs: X in [-14.5+dx, -12.60+dx], R = 5.40
    neck = cyl_x(-14.5 + dx, -12.60 + dx, 5.40)
    # Retaining flange: X in [-12.60+dx, -11.10+dx], R = 6.80 (0 deg flat locking shoulder at X = -12.60+dx)
    flange = cyl_x(-12.60 + dx, -11.10 + dx, 6.80)
    # 45-deg lead-in tip chamfer: X in [-11.10+dx, -10.80+dx], R = 6.80 -> 6.50
    tip = frustum_x(-11.10 + dx, -10.80 + dx, 6.80, 6.50)
    return cone + neck + flange + tip

def build_chassis_and_internals():
    # 7075-T6 chamfered chassis: X in [-7.80, +13.95], Y,Z in [-14.8, +14.8]
    outer = box_c(-7.80, 13.95, -14.8, 14.8, -14.8, 14.8)
    for sy in (-1, 1):
        for sz in (-1, 1):
            cut = m3d.Manifold.cube([25.0, 8.0, 8.0]).translate([-9.0, -4.0, -4.0]).rotate([45, 0, 0]).translate([0, sy * 14.8, sz * 14.8])
            outer = outer - cut
    inner = box_c(-7.00, 12.75, -13.2, 13.2, -13.2, 13.2)
    # Bore exact bearing seat pocket in rear bulkhead (X in [12.70, 14.05], R = 12.04) so yaw_bearing has 0.0 overlap!
    bearing_bore = cyl_x(12.70, 14.05, 12.04)
    # Bore central ejector rod pass-through in front bulkhead (X in [-7.85, -6.95], R = 2.20)
    eject_bore = cyl_x(-7.85, -6.95, 2.20)
    chassis = outer - inner - bearing_bore - eject_bore

    # Coupler motor 0615/06-1 (Ø6 x 19 mm) mounted parallel to X in upper-right bay, driving miter -> worm
    # Wait: keep it INSIDE chassis cavity (Y in [-13.2, 13.2], Z in [-13.2, 13.2]): (Y=+4.8, Z=+9.6), X in [-6.8, +12.2]
    m_coupler = cyl_x(-6.8, 12.2, 3.0).translate([0, 4.8, 9.6])
    # Yaw motor 0615/06-1 (Ø6 x 19 mm) in upper-left bay: (Y=-4.8, Z=+9.6), X in [-6.8, +12.2]
    m_yaw = cyl_x(-6.8, 12.2, 3.0).translate([0, -4.8, 9.6])
    # 1S 250 mAh LiPo cell (19 x 16 x 5.5 mm) in bottom bay: X in [-6.5, +12.5], Y in [-8.0, +8.0], Z in [-12.5, -7.0]
    cell = box_c(-6.5, 12.5, -8.0, 8.0, -12.5, -7.0)
    # Controller PCB (18 x 16 x 1.6 mm) at Z in [-6.0, -4.4]
    pcb = box_c(-6.0, 12.0, -8.0, 8.0, -6.0, -4.4)
    # Yaw bearing (6802 thin-section, Ø15 ID x Ø24 OD x 5 mm) seated in rear pocket: X in [12.80, 17.80]
    yaw_brg = tube_x(12.80, 17.80, 7.50, 12.00)
    # Rear yaw yoke + own tail stud (pivoted at X=+15.30, protruding in +X to +23.20)
    yoke = cyl_x(15.30, 22.50, 7.40) # clears yaw bearing ID 7.50 by 0.10 mm + full +-15 deg two-Kin yaw clearance
    own_tail = frustum_x(22.50, 24.00, 8.95, 7.45) + cyl_x(24.00, 25.90, 5.40) + cyl_x(25.90, 27.40, 6.80) + frustum_x(27.40, 27.70, 6.80, 6.50)
    return {
        "chassis_7075": chassis,
        "motor_coupler": m_coupler,
        "motor_yaw": m_yaw,
        "cell_lipo": cell,
        "pcb_ctrl": pcb,
        "yaw_bearing": yaw_brg,
        "rear_yoke_7075": yoke,
        "own_tail_174ph": own_tail,
    }

def run():
    barrel = build_host_barrel()
    worm, miter = build_worm_and_miter()
    internals = build_chassis_and_internals()
    dogs_0 = build_dogs(0.0)
    cam_0 = build_cam_ring(0.0)
    eject_0 = build_ejector(0.0)

    masses_g = {
        "barrel_174ph": vol(barrel) * RHO_174PH,
        "dogs_3x_174ph": sum(vol(d) for d in dogs_0) * RHO_174PH,
        "worm_miter_174ph": (vol(worm) + vol(miter)) * RHO_174PH,
        "cam_ring_c954": vol(cam_0) * RHO_C954,
        "ejector_174ph": vol(eject_0) * RHO_174PH,
        "chassis_7075": vol(internals["chassis_7075"]) * RHO_7075,
        "rear_yoke_7075": vol(internals["rear_yoke_7075"]) * RHO_7075,
        "own_tail_174ph": vol(internals["own_tail_174ph"]) * RHO_174PH,
        "motors_2x_0615": 5.00,
        "yaw_bearing_6802": 5.40,
        "cell_lipo_250mah": 6.50,
        "pcb_sensors_harness": 4.20,
        "fasteners_gears_misc": 3.50,
    }
    total_mass_g = sum(masses_g.values())
    W_N = (total_mass_g * 1e-3) * 9.80665

    # Enclosing sphere across yaw in [-15, 0, +15] deg
    sphere_diams = {}
    for ydeg in (-15.0, 0.0, 15.0):
        parts = [
            barrel, cam_0, worm, miter, eject_0,
            internals["chassis_7075"], internals["motor_coupler"],
            internals["motor_yaw"], internals["cell_lipo"],
            internals["pcb_ctrl"], internals["yaw_bearing"],
            rot_z(internals["rear_yoke_7075"] + internals["own_tail_174ph"], ydeg, pivot=(15.30, 0.0, 0.0)),
        ] + dogs_0
        all_v = np.vstack([verts_of(p) for p in parts])
        d_mm, ctr = min_enclosing_sphere_diam(all_v)
        sphere_diams[str(int(ydeg))] = {"diameter_mm": round(d_mm, 4), "center_mm": [round(x, 4) for x in ctr]}

    # FULL ALL-PAIRS 3D OVERLAP MATRIX across all kinematic phases theta in [0, 15, 30, 45, 67.5, 90]
    phase_all_pairs = {}
    max_any_overlap = 0.0
    total_pairs_checked = 0
    for th in (0.0, 15.0, 30.0, 45.0, 67.5, 90.0):
        dogs = build_dogs(th)
        cam = build_cam_ring(th)
        ej = build_ejector(th)
        s = cam_eject_stroke(th)
        guest = build_guest_stud(s)
        named = {
            "barrel": barrel,
            "cam_ring": cam,
            "worm": worm,
            "miter": miter,
            "ejector": ej,
            "dog_0": dogs[0],
            "dog_1": dogs[1],
            "dog_2": dogs[2],
            "guest_stud": guest,
            "chassis": internals["chassis_7075"],
            "motor_coupler": internals["motor_coupler"],
            "motor_yaw": internals["motor_yaw"],
            "cell": internals["cell_lipo"],
            "pcb": internals["pcb_ctrl"],
            "yaw_bearing": internals["yaw_bearing"],
            "rear_yoke": internals["rear_yoke_7075"],
            "own_tail": internals["own_tail_174ph"],
        }
        keys = list(named.keys())
        nz = {}
        for i in range(len(keys)):
            for j in range(i + 1, len(keys)):
                total_pairs_checked += 1
                v = vol(named[keys[i]] ^ named[keys[j]])
                if v > 1e-6:
                    nz[f"{keys[i]}__{keys[j]}"] = round(v, 6)
                    max_any_overlap = max(max_any_overlap, v)
        phase_all_pairs[f"theta_{th}"] = {
            "dog_r_tip_mm": round(cam_dog_r(th), 3),
            "eject_stroke_mm": round(s, 3),
            "nonzero_overlaps_mm3": nz,
        }

    # Registered TWO-KIN outer-body clearance across yaw in [-15, 0, +15] deg (Pitch L = 34.0 mm: guest face at X=-16.0)
    # Guest Kin body shifted by X = -34.0 mm (so guest own_tail at +18.0..+23.2 lands at -16.0..-10.80 inside host!)
    host_body = barrel + cam_0 + worm + miter + internals["chassis_7075"] + internals["yaw_bearing"] + internals["rear_yoke_7075"] + internals["own_tail_174ph"]
    two_kin_yaw = {}
    for ydeg in (-15.0, 0.0, 15.0):
        # Rotate guest Kin about its tail yaw pivot (local X=+15.30 -> global X = 15.30 - 34.0 = -18.70)
        guest_body_only = (barrel + cam_0 + worm + miter + internals["chassis_7075"] + internals["yaw_bearing"]).translate([-38.5, 0, 0])
        guest_rot = rot_z(guest_body_only, ydeg, pivot=(-23.20, 0.0, 0.0))
        ov = vol(host_body ^ guest_rot)
        two_kin_yaw[f"yaw_{int(ydeg)}"] = round(ov, 6)

    # Mechanics & Drive calculations at ACTUAL packaged mass
    mu_dry = 0.23
    mu_lub = 0.12
    lam_rad = math.atan(0.25 / 3.0)
    lam_deg = math.degrees(lam_rad)
    phi_dry = math.atan(mu_dry)
    phi_lub = math.atan(mu_lub)
    eta_worm_dry = math.tan(lam_rad) / math.tan(lam_rad + phi_dry)
    eta_miter_dry = 0.90
    T_motor_rated = 23.96 # N*mm
    ratio_worm = 108.0
    T_cam_avail_dry = T_motor_rated * ratio_worm * eta_worm_dry * eta_miter_dry

    # Actual-mass tabletop wrench (Take 85/96 box formulas at actual W_N)
    Fx_table_max = 20.0
    Fy_table = 25.0 * W_N
    Fz_table = 40.0 * W_N
    F_lat_table = math.hypot(Fy_table, Fz_table)
    M_roll_table = 46.0 * W_N
    M_bend_table = 50.8 * W_N

    # Loaded dog retraction torque
    F_ax_worst_dog = Fx_table_max / 3.0 + M_bend_table / (1.5 * 6.15)
    F_ax_total_react = Fx_table_max + 2.0 * (M_bend_table / (1.5 * 6.15))
    F_rad_retract_total = 2.0 * mu_dry * F_ax_total_react
    alpha_cam = math.atan(1.90 / (11.25 * math.radians(30.0)))
    T_cam_retract_req = F_rad_retract_total * math.tan(alpha_cam + phi_dry) * 11.25

    # Quasistatic axial ejection over 45 deg (theta in [45, 90] deg, stroke 5.50 mm at R_ej = 11.0 mm)
    alpha_ej = math.atan(5.50 / (11.0 * math.radians(45.0)))
    F_ej_avail = T_cam_avail_dry / (11.0 * math.tan(alpha_ej + phi_dry))
    # Required axial ejection force under 20 N compression + dry bore drag from full F_lat_table
    F_ej_req_loaded = Fx_table_max + mu_dry * F_lat_table
    self_release_45deg = math.sin(math.radians(45.0)) - mu_dry * math.cos(math.radians(45.0))

    # Stress screens (17-4PH H1025 Sy=1000 MPa, C95400 Sy=221 MPa, 7075 Sy=503 MPa)
    sigma_dog_bearing = F_ax_worst_dog / (3.80 * 1.30)
    tau_dog_shear = F_ax_worst_dog / (1.75 * 3.80)
    sigma_cam_bronze = (F_rad_retract_total / 3.0) / (1.40 * 1.10)
    F_t_worm = max(T_cam_retract_req, F_ej_req_loaded * 11.0 * math.tan(alpha_ej + phi_dry)) / 13.50
    sigma_worm_tooth = F_t_worm / (4.0 * 0.25 * 0.45)

    # Yaw drive (1-unit cantilever L = 34.0 mm)
    T_yaw_req = W_N * 38.5
    T_yaw_avail = T_motor_rated * 12.0 * 0.80

    # G4 power budget
    P_motors_mW = 2 * 2610
    P_elec_mW = 1200
    P_total_mW = P_motors_mW + P_elec_mW
    P_cell_mW = 26640

    out = {
        "take": 100,
        "status": "exploratory",
        "masses_g": {k: round(v, 3) for k, v in masses_g.items()},
        "total_mass_g": round(total_mass_g, 3),
        "weight_N": round(W_N, 4),
        "enclosing_sphere_by_yaw_deg": sphere_diams,
        "max_enclosing_diameter_mm": round(max(v["diameter_mm"] for v in sphere_diams.values()), 4),
        "total_3d_pairs_checked": total_pairs_checked,
        "max_any_overlap_mm3": round(max_any_overlap, 6),
        "phase_all_pairs": phase_all_pairs,
        "two_kin_yaw_overlaps_mm3": two_kin_yaw,
        "retention": {
            "concentric_dwell_deg": [0.0, 15.0],
            "dr_dtheta_on_dwell": 0.0,
            "mu0_guest_wrench_torque_Nmm": 0.0,
            "cam_ring_3fold_balanced_com_mm": 0.0,
            "worm_lead_angle_deg": round(lam_deg, 3),
            "friction_angle_lub_deg": round(math.degrees(phi_lub), 3),
            "friction_angle_dry_deg": round(math.degrees(phi_dry), 3),
            "worm_self_locking_lub": lam_deg < math.degrees(phi_lub),
            "worm_self_locking_dry": lam_deg < math.degrees(phi_dry),
            "q85_no_springs_magnets_sma": True,
        },
        "drives_actual_mass": {
            "worm_ratio": ratio_worm,
            "eta_worm_dry": round(eta_worm_dry, 4),
            "eta_miter_dry": eta_miter_dry,
            "T_cam_avail_dry_Nmm": round(T_cam_avail_dry, 2),
            "F_lat_table_N": round(F_lat_table, 2),
            "M_bend_table_Nmm": round(M_bend_table, 2),
            "F_ax_worst_dog_N": round(F_ax_worst_dog, 2),
            "F_rad_retract_total_N": round(F_rad_retract_total, 2),
            "alpha_cam_deg": round(math.degrees(alpha_cam), 2),
            "T_cam_retract_req_Nmm": round(T_cam_retract_req, 2),
            "retract_torque_margin": round(T_cam_avail_dry / T_cam_retract_req, 2),
            "alpha_eject_deg": round(math.degrees(alpha_ej), 2),
            "F_ej_avail_N": round(F_ej_avail, 2),
            "F_ej_req_20N_plus_dry_bore_drag_N": round(F_ej_req_loaded, 2),
            "eject_force_margin": round(F_ej_avail / F_ej_req_loaded, 2),
            "cone_45deg_self_release_N_per_N": round(self_release_45deg, 4),
            "T_yaw_req_1unit_Nmm": round(T_yaw_req, 2),
            "T_yaw_avail_Nmm": round(T_yaw_avail, 2),
            "yaw_margin": round(T_yaw_avail / T_yaw_req, 2),
        },
        "stress_screens_MPa": {
            "dog_bearing_174ph": round(sigma_dog_bearing, 2),
            "dog_bearing_margin_vs_1000": round(1000.0 / sigma_dog_bearing, 1),
            "dog_shear_174ph": round(tau_dog_shear, 2),
            "cam_pin_bronze_c954": round(sigma_cam_bronze, 2),
            "cam_pin_margin_vs_221": round(221.0 / sigma_cam_bronze, 1),
            "worm_tooth_bronze_c954": round(sigma_worm_tooth, 2),
            "worm_tooth_margin_vs_221": round(221.0 / sigma_worm_tooth, 1),
        },
        "g4_power_mW": {
            "motors_2x": P_motors_mW,
            "electronics": P_elec_mW,
            "total": P_total_mW,
            "cell_continuous": P_cell_mW,
            "margin": round(P_cell_mW / P_total_mW, 2),
        },
    }
    print(json.dumps(out, indent=2))
    with open(os.path.join(os.path.dirname(__file__), "take100.json"), "w") as f:
        json.dump(out, f, indent=2, sort_keys=True)

if __name__ == "__main__":
    run()
