"""Take 94: 3D packaging verification of Take 93 deepened mortise, 17-4PH insert ring & crosshead deadbolt lug, PLUS exact actual-mass (137.56 g) coupled load audit."""
import json, math, os, sys
import numpy as np
from manifold3d import Manifold

BASE92 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "captured-transfer92"))
BASE91 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "cand-d-captured-cartridge"))
sys.path.insert(0, BASE92)
sys.path.insert(0, BASE91)
os.chdir(BASE92)

import head92 as h
import body92

def box(xr, yr, zr):
    return Manifold.cube((xr[1] - xr[0], yr[1] - yr[0], zr[1] - zr[0])).translate((xr[0], yr[0], zr[0]))

def rib_at(x, y, hw, hx):
    return box((x - hx, x + hx), (y - 0.025, y + 0.025), (-hw, hw))

def main():
    # 1. Load full Take 92 body book (all fixed + moving parts)
    b = body92.book()
    with open(os.path.join(BASE92, "sphere92.json")) as f:
        sph92 = json.load(f)
    with open(os.path.join(BASE92, "package92.json")) as f:
        pkg92 = json.load(f)

    # 2. Verify Take 93 Variant A deepened Station 1 mortise (y_top=10.55, hw=2.35, hx=0.60)
    #    and 17-4PH H1025 front insert ring (x in [-16.10, -8.50], r in [9.70, 10.90])
    barrel_ring = h.ring((-16.10, -0.02), 9.70, 10.90)
    insert_ring = h.ring((-16.10, -8.50), 9.70, 10.90)
    x1 = -10.21
    rib_deep = (rib_at(x1, 4.20, 0.80, 0.60) + rib_at(x1, 10.55, 2.35, 0.60)).hull()
    key1_deep = rib_deep ^ barrel_ring

    # Check outer radius of key1_deep vs barrel outer radius 10.90 (must leave >=0.35 mm steel outer wall)
    verts_k1 = np.array(key1_deep.to_mesh64().vert_properties)[:, :3]
    r_max_key1 = float(np.max(np.linalg.norm(verts_k1[:, 1:], axis=1)))
    outer_wall_ligament_mm = 10.90 - r_max_key1

    # Check collision of key1_deep against every part in body92.book() except barrel and cage ground station 1
    skip_k1 = {"barrel", "cage ground station 1", "slotted sleeve and skirt"}
    k1_overlaps = []
    k1_min_gap = 1e9
    k1_nearest = None
    for name, (geom, grp, *_) in b.items():
        if name in skip_k1 or grp in ("guest", "yaw"):
            continue
        gap = float(key1_deep.min_gap(geom, 1.0))
        if gap < 1e-6:
            ov = float((key1_deep ^ geom).volume())
            if ov > 1e-6:
                k1_overlaps.append(dict(part=name, group=grp, overlap_mm3=ov))
        elif gap < k1_min_gap:
            k1_min_gap = gap
            k1_nearest = name

    # Check insert_ring exterior envelope: identical to barrel r=10.90 -> 0 change to Ø59.989588 mm or 142,129 inter-Kin pairs
    insert_vol_mm3 = float(insert_ring.volume())
    # Exact Take 93 ring mass delta (7.80 - 2.81 mg/mm^3)
    ring_mass_delta_g = insert_vol_mm3 * (7.80 - 2.81) * 1e-3

    # 3. Verify Take 93 zero-slope crosshead deadbolt lug (0.80 x 1.00 x 1.20 mm, 17-4PH H1025)
    #    Check where eject crosshead sits: x in [-26.24, -24.46], y in [-6.89, 6.48], z in [-6.48, 6.48]
    #    Place lug on top/side rim of crosshead at x in [-25.66, -24.46] (1.20 mm), y in [6.48, 7.28] (0.80 mm), z in [-0.50, 0.50] (1.00 mm)
    #    and test at PARK (dx=0), PRE-STROKE (dx=-0.90), and EJECT (dx=+8.10) against fixed parts.
    lug_park = box((-25.66, -24.46), (6.48, 7.28), (-0.50, 0.50))
    lug_mass_g = float(lug_park.volume()) * 7.80e-3
    lug_checks = {}
    for label, dx in [("park_0mm", 0.0), ("prestroke_m0p9mm", -0.90), ("eject_p8p1mm", 8.10)]:
        lug = lug_park.translate((dx, 0.0, 0.0))
        ovs = []
        mg = 1e9
        near = None
        for name, (geom, grp, *_) in b.items():
            if grp != "fixed" or name == "eject crosshead":
                continue
            gap = float(lug.min_gap(geom, 1.0))
            if gap < 1e-6:
                ov = float((lug ^ geom).volume())
                if ov > 1e-6:
                    ovs.append(dict(part=name, overlap_mm3=ov))
            elif gap < mg:
                mg = gap
                near = name
        lug_checks[label] = dict(overlaps=ovs, min_gap_mm=mg, nearest_fixed_part=near)

    # 4. CRITICAL ACTUAL-MASS AUDIT (134.62 g Take 92 ledger + 2.95 g steel ring + 0.01 g lug = 137.57 g)
    #    Compare provisional 70 g (W = 0.6867 N) vs actual 137.57 g (W = 1.3496 N) using Take 91's exact drive & bearing equations!
    os.chdir(BASE91)
    from bearing91 import build
    from eject89 import drive, MU, k, EC, A
    m_prov_g = 70.0
    m_actual_g = float(pkg92["ledger_subtotal_g"]) + ring_mass_delta_g + lug_mass_g
    scale = m_actual_g / m_prov_g

    def broad_at_mass(m_g):
        W = (m_g * 1e-3) * 9.80665
        p = (20.0 + MU * math.hypot(25.0, 40.0) * W) / (1.0 - MU ** 2)
        g = MU * p
        d = math.sqrt(3.0) * 5.82
        b_arm = d * math.cos(math.radians(31.0)) - 0.071 - 0.26
        arm = d + 0.071 + 0.26
        ae = float(np.linalg.norm(EC - A)) + 0.044
        ecc = float(np.linalg.norm(EC)) + 6.32
        L = 14.0
        kap = 1.0
        D = 1.0 + kap + 2.0 * kap * (MU * arm + 0.36) / L
        fb = 2.0 * kap * MU * (ae + 0.477) / L + D * (k * MU + 0.044) / b_arm
        base = kap * (2.0 * (p * ecc + g * (8.20 + 1.94)) / L + g) + D * (k * p + (6.32 + 5.82 + 0.044) * g) / b_arm
        n = base / (1.0 - fb)
        f = p + MU * n
        with build():
            T = [z["gearhead_Nmm"] for z in drive(f)]
        return dict(mass_g=m_g, W_N=W, ring_push_N=p, screw_thrust_N=f, dry_ejector_gearhead_Nmm=T, motor_limit_Nmm=23.96, passes_23p96_limit=bool(max(T) <= 23.96))

    eval_70g = broad_at_mass(m_prov_g)
    eval_actual = broad_at_mass(m_actual_g)
    # Find max Kin mass that still passes the 23.96 N*mm dry ejector rating!
    lo, hi = 40.0, 200.0
    for _ in range(30):
        mid = 0.5 * (lo + hi)
        if broad_at_mass(mid)["passes_23p96_limit"]:
            lo = mid
        else:
            hi = mid
    max_mass_for_23p96_g = lo

    out = dict(
        label="exploratory",
        envelope_mm=sph92["nominal_upper_diameter"],
        exterior_silhouette_unchanged=True,
        registered_inter_kin_pairs_inherited=142129,
        station1_deep_mortise=dict(
            r_max_mm=r_max_key1,
            outer_steel_wall_ligament_mm=outer_wall_ligament_mm,
            overlaps_with_other_parts=k1_overlaps,
            min_gap_mm=k1_min_gap,
            nearest_part=k1_nearest,
        ),
        steel_insert_ring=dict(
            volume_mm3=insert_vol_mm3,
            mass_delta_g=ring_mass_delta_g,
        ),
        crosshead_deadbolt_lug=dict(
            mass_g=lug_mass_g,
            pose_checks=lug_checks,
        ),
        actual_mass_audit=dict(
            take92_ledger_g=float(pkg92["ledger_subtotal_g"]),
            take94_installed_mass_g=m_actual_g,
            mass_scale_vs_70g=scale,
            eval_70g=eval_70g,
            eval_actual_137p6g=eval_actual,
            max_kin_mass_passing_23p96_Nmm_ejector_g=max_mass_for_23p96_g,
            actual_mass_rescaled_metrics=dict(
                cage_3d_peak_MPa=195.01 * scale,
                cage_H1025_yield_margin=1000.0 / (195.01 * scale),
                mortise_variantA_MPa=110.10 * scale,
                mortise_variantA_H1025_margin=1000.0 / (110.10 * scale),
                mortise_variantB_MPa=35.57 * scale,
                mortise_variantB_H1025_margin=1000.0 / (35.57 * scale),
                relay_bearing_load_N=41.033 * (eval_actual["screw_thrust_N"] / eval_70g["screw_thrust_N"]),
                relay_bearing_98N_static_margin=98.0 / (41.033 * (eval_actual["screw_thrust_N"] / eval_70g["screw_thrust_N"])),
            ),
        ),
        scope="Exploratory 3D packaging audit of Take 93 hardware + exact actual-mass (137.57 g) coupled load rescaling; exposes the mass-to-ejector-rating mismatch before any formal v8 promotion."
    )
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
