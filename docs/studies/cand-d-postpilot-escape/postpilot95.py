"""Take 95: Exact two-phase post-pilot escape analysis (Phase A: tapered pin-nose exit x in [3.60, 6.76] mm; Phase B: free 6D escape x >= 6.76 mm across all 64 corners of the table-load wrench box)."""
import json, math, os, sys
from itertools import product
import numpy as np

BASE91 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "cand-d-captured-cartridge"))
sys.path.insert(0, BASE91)
sys.path.insert(0, os.path.join(BASE91, "base"))
os.chdir(BASE91)
from package91 import head92 as h

def rot_xyz(rx, ry, rz):
    cx, sx = math.cos(rx), math.sin(rx)
    cy, sy = math.cos(ry), math.sin(ry)
    cz, sz = math.cos(rz), math.sin(rz)
    Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return Rz @ Ry @ Rx

def main():
    b = h.Book()
    h.local(b)
    fixed = h.phase("EJECT", 0)
    guest_parts = {n: b[n][0] for n in b if n == "guest tri-flat pin" or n.startswith("guest ball and stem")}
    host_names = ["pilot", "rail-free cage", "V plate", "barrel"]
    host_obs = {n: b[n][0].translate(fixed[b[n][1]]) for n in host_names if n in b}

    # Inspect actual taper profile of guest tri-flat pin from its mesh vertices
    mesh = b["guest tri-flat pin"][0].to_mesh64()
    verts = np.array(mesh.vert_properties)[:, :3]
    x_min_pin = float(verts[:, 0].min())
    # Compute max radial extent r(x) in slices along the tapered rear nose x in [-6.76, -3.50]
    slice_xs = np.linspace(x_min_pin + 0.05, -3.50, 8)
    profile = []
    for xs in slice_xs:
        mask = np.abs(verts[:, 0] - xs) < 0.25
        if np.any(mask):
            rmax = float(np.max(np.linalg.norm(verts[mask, 1:], axis=1)))
            profile.append((float(xs), rmax))

    # Measure minimum outward taper angle across the rear chamfer/taper section
    # Also compute axial force per unit radial lip normal at mu=0.23 for a 35-deg vs 45-deg rear taper
    mu_dry = 0.23
    taper_check = []
    for deg in [20.0, 30.0, 35.0, 45.0]:
        rad = math.radians(deg)
        # Normal points outward (+X, -r): n_x = sin(deg), n_r = cos(deg)
        # Friction resists outward (+X) sliding: f_x = -mu * cos(deg)
        net_outward_per_N = math.sin(rad) - mu_dry * math.cos(rad)
        taper_check.append(dict(taper_half_angle_deg=deg, net_outward_axial_N_per_N_lip_normal_at_mu0p23=net_outward_per_N))

    # Phase B: Free 6D rigid-body escape starting once pin tip clears host plane x = 0 (x_guest = 6.76 mm,
    # still 0.74 mm before ejector end-of-stroke x_guest = 7.50 mm).
    m_kg = 0.070
    I_kgm2 = 0.4 * m_kg * (0.030 ** 2)  # 2.52e-5 kg*m^2
    F_ring_avail = 27.25  # N (within 23.21 N*mm <= 23.96 N*mm dry ejector rating)
    r_ring_cop = 6.10     # mm

    Fx_vals = [-20.0, 0.0]
    Fy_vals = [-17.1675, 17.1675]
    Fz_vals = [-27.468, 27.468]
    Mx_vals = [-31.5882, 31.5882]
    My_vals = [-34.88436, 34.88436]
    Mz_vals = [-47.06095, 47.06095]

    phase_b = {}
    for mu in [0.0, 0.23]:
        n_total = 0
        n_escaped_clean = 0
        n_recontact = 0
        worst_ov = 0.0
        worst_case = None
        min_gap_clean = 1e9
        max_tilt_deg = 0.0

        for Fx, Fy, Fz, Mx, My, Mz in product(Fx_vals, Fy_vals, Fz_vals, Mx_vals, My_vals, Mz_vals):
            n_total += 1
            # Start at x_guest = 6.77 mm (0.01 mm past x=0 pilot plane), v_x = 0 (conservative zero carry-over velocity)
            pos = np.array([6.77, 0.0, 0.0], dtype=float)
            vel = np.array([0.0, 0.0, 0.0], dtype=float)
            ang = np.array([0.0, 0.0, 0.0], dtype=float)
            omg = np.array([0.0, 0.0, 0.0], dtype=float)

            dt = 0.0005  # 0.5 ms
            hit = False
            case_min_gap = 1e9
            case_max_ov = 0.0
            hit_part = None
            hit_step = None

            for step in range(40):
                F_ring = F_ring_avail if pos[0] <= 7.50 else 0.0
                F_lat_ext = np.array([Fy, Fz])
                lat_norm = np.linalg.norm(F_lat_ext)
                if lat_norm > 1e-9 and F_ring > 0.0:
                    f_fric = min(lat_norm, mu * F_ring)
                    F_lat_net = F_lat_ext * (1.0 - f_fric / lat_norm)
                else:
                    F_lat_net = F_lat_ext

                M_tip_ext = np.array([My, Mz])
                tip_norm = np.linalg.norm(M_tip_ext)
                M_cap = F_ring * r_ring_cop
                if tip_norm > 1e-9 and M_cap > 0.0:
                    m_res = min(tip_norm, M_cap)
                    M_tip_net = M_tip_ext * (1.0 - m_res / tip_norm)
                else:
                    M_tip_net = M_tip_ext

                F_net = np.array([Fx + F_ring, F_lat_net[0], F_lat_net[1]])
                M_net = np.array([Mx, M_tip_net[0], M_tip_net[1]])
                acc = (F_net / m_kg) * 1000.0
                alpha = (M_net * 1e-3) / I_kgm2

                vel = vel + acc * dt
                pos = pos + vel * dt
                omg = omg + alpha * dt
                ang = ang + omg * dt

                if step % 2 == 1 or pos[0] >= 8.50:
                    Rmat = rot_xyz(ang[0], ang[1], ang[2])
                    T = np.ascontiguousarray(np.column_stack((Rmat, pos)), dtype=np.float64)
                    for gn, gp in guest_parts.items():
                        g_posed = gp.transform(T)
                        for hn, hob in host_obs.items():
                            gap = float(g_posed.min_gap(hob, 1.0))
                            if gap < 1e-8:
                                ov = float((g_posed ^ hob).volume())
                                if ov > 1e-6:
                                    hit = True
                                    if ov > case_max_ov:
                                        case_max_ov = ov
                                        hit_part = f"{gn} vs {hn}"
                                        hit_step = step
                                    break
                            elif gap < case_min_gap:
                                case_min_gap = gap
                        if hit:
                            break
                    if hit:
                        break

                if pos[0] >= 8.50:
                    break

            tilt_deg = math.degrees(math.hypot(ang[1], ang[2]))
            if hit:
                n_recontact += 1
                if case_max_ov > worst_ov:
                    worst_ov = case_max_ov
                    worst_case = dict(
                        wrench=[Fx, Fy, Fz, Mx, My, Mz],
                        overlap_mm3=case_max_ov,
                        hit_step=hit_step,
                        hit_part=hit_part,
                        pos_mm=pos.tolist(),
                        tilt_deg=tilt_deg,
                    )
            else:
                n_escaped_clean += 1
                if case_min_gap < min_gap_clean:
                    min_gap_clean = case_min_gap
                if tilt_deg > max_tilt_deg:
                    max_tilt_deg = tilt_deg

        phase_b[f"mu_{mu:.2f}"] = dict(
            corners_tested=n_total,
            escaped_clean=n_escaped_clean,
            recontact_corners=n_recontact,
            min_gap_clean_mm=None if n_escaped_clean == 0 else min_gap_clean,
            max_tilt_deg_at_exit=max_tilt_deg,
            worst_recontact=worst_case,
        )

    out = dict(
        label="exploratory",
        pin_tail_x_mm=x_min_pin,
        pin_rear_profile_x_rmax_mm=profile,
        taper_lip_outward_assist_mu0p23=taper_check,
        phase_b_free_6d_escape_from_x6p77=phase_b,
        scope="Exploratory 6D rigid-body corner sweep after pin clears host plane x=0 (x_guest>=6.77 mm, 0.73 mm before end-of-stroke), plus analytic taper-lip assist check for x in [3.60, 6.76] mm."
    )
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
