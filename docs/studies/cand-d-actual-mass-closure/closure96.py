"""Take 96: Full actual-mass (137.57 g) closure — curved-top mortise (uniform 0.35 mm steel wall), ejector/selector drive sizing, and 128-corner 6D post-pilot escape."""
import json, math, os, sys
from itertools import product
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from manifold3d import Manifold

BASE91 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "cand-d-captured-cartridge"))
BASE92 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "captured-transfer92"))
sys.path.insert(0, BASE91)
sys.path.insert(0, os.path.join(BASE91, "base"))
os.chdir(BASE91)

from package91 import book, h, head92
from support91 import solve, table, wrench
from bearing91 import build
from eject89 import drive, MU, k, EC, A

def box(xr, yr, zr):
    return Manifold.cube((xr[1] - xr[0], yr[1] - yr[0], zr[1] - zr[0])).translate((xr[0], yr[0], zr[0]))

def rib_at(x, y, hw, hx):
    return box((x - hx, x + hx), (y - 0.025, y + 0.025), (-hw, hw))

def rot_xyz(rx, ry, rz):
    cx, sx = math.cos(rx), math.sin(rx)
    cy, sy = math.cos(ry), math.sin(ry)
    cz, sz = math.cos(rz), math.sin(rz)
    Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return Rz @ Ry @ Rx

def screen96(poly, xd, force, div):
    v = poly.to_mesh64()
    t = np.array(v.vert_properties)[:, :3][v.tri_verts]
    rows = []
    for tri in t:
        cr = np.cross(tri[1] - tri[0], tri[2] - tri[0])
        nrm = np.linalg.norm(cr)
        if nrm < 1e-12:
            continue
        nr = cr / nrm
        cen = tri.mean(axis=0)
        if nr[1:] @ cen[1:] < -9.5 and np.max(np.linalg.norm(tri[:, 1:], axis=1)) < 9.701:
            continue
        tris = [tri]
        for _ in range(div):
            tris2 = []
            for A0, B0, C0 in tris:
                ab = (A0 + B0) / 2
                bc = (B0 + C0) / 2
                ca = (C0 + A0) / 2
                tris2.extend([[A0, ab, ca], [ab, B0, bc], [ca, bc, C0], [ab, bc, ca]])
            tris = tris2
        for verts in tris:
            rows.append((np.array(verts) - xd, -nr))
    a = np.array([np.linalg.norm(np.cross(vt[1] - vt[0], vt[2] - vt[0])) / 2 for vt, _ in rows])
    n = len(a)
    E = np.array([wrench(pt, nr) for verts, nr in rows for pt in verts]).T
    E = np.column_stack([E, np.zeros(6)])
    U = coo_matrix(
        (np.r_[np.ones(3 * n), -a], (np.r_[np.repeat(np.arange(n), 3), np.arange(n)], np.r_[np.arange(3 * n), np.full(n, 3 * n)])),
        shape=(n, 3 * n + 1),
    )
    s = linprog(np.r_[np.zeros(3 * n), 1.0], A_ub=U, b_ub=np.zeros(n), A_eq=E, b_eq=np.r_[-force, [0.0, 0.0, 0.0]], bounds=(0, None), method="highs")
    assert s.success
    dual = s.eqlin.marginals
    target = np.r_[-force, [0.0, 0.0, 0.0]]
    cap = a @ np.maximum(0.0, (dual @ E[:, :-1]).reshape(-1, 3).max(axis=1))
    return dict(div=div, face_cells=int(n), min_necessary_MPa=float(s.fun), dual_ratio_MPa=float((dual @ target) / cap), eq_max_residual=float(np.max(np.abs(E @ s.x - target))))

def main():
    m_actual_g = 137.56908335361555
    scale = m_actual_g / 70.0
    W_actual = (m_actual_g * 1e-3) * 9.80665

    # 1. Curved-top Station 1 dovetail mortise (clipped at r = 10.55 mm -> guaranteed uniform 0.350 mm 17-4PH steel wall!)
    R = solve(table(), [-14.75, -10.21, -10.21], 0, 0)[0]
    F1_actual = np.r_[0.0, -R[3:5]] * scale
    x1 = -10.21
    ring_clip = h.ring((-16.10, -0.02), 9.70, 10.55)

    rib_a = (rib_at(x1, 4.20, 0.80, 0.60) + rib_at(x1, 10.75, 2.35, 0.60)).hull()
    key1_a = rib_a ^ ring_clip
    verts_a = np.array(key1_a.to_mesh64().vert_properties)[:, :3]
    r_max_a = float(np.max(np.linalg.norm(verts_a[:, 1:], axis=1)))
    rows_a = [screen96(key1_a, np.array([x1, 3.64, 0.0]), F1_actual, d) for d in [0, 1, 2, 3]]

    rib_b = (rib_at(x1, 4.20, 0.80, 0.60) + rib_at(x1, 9.65, 1.70, 0.60) + rib_at(x1, 10.75, 2.50, 1.10)).hull()
    key1_b = rib_b ^ ring_clip
    verts_b = np.array(key1_b.to_mesh64().vert_properties)[:, :3]
    r_max_b = float(np.max(np.linalg.norm(verts_b[:, 1:], axis=1)))
    rows_b = [screen96(key1_b, np.array([x1, 3.64, 0.0]), F1_actual, d) for d in [0, 1, 2, 3]]

    # 2. Actual-mass (137.57 g) ejector torque & ratio closure
    p_actual = (20.0 + MU * math.hypot(25.0, 40.0) * W_actual) / (1.0 - MU ** 2)
    g_actual = MU * p_actual
    d_tr = math.sqrt(3.0) * 5.82
    b_arm = d_tr * math.cos(math.radians(31.0)) - 0.071 - 0.26
    arm = d_tr + 0.071 + 0.26
    ae = float(np.linalg.norm(EC - A)) + 0.044
    ecc = float(np.linalg.norm(EC)) + 6.32
    L = 14.0
    D = 2.0 + 2.0 * (MU * arm + 0.36) / L
    fb = 2.0 * MU * (ae + 0.477) / L + D * (k * MU + 0.044) / b_arm
    base_val = (2.0 * (p_actual * ecc + g_actual * (8.20 + 1.94)) / L + g_actual) + D * (k * p_actual + (6.32 + 5.82 + 0.044) * g_actual) / b_arm
    n_actual = base_val / (1.0 - fb)
    F_screw_actual = p_actual + MU * n_actual

    with build():
        T_50T_M3x0p35 = [z["gearhead_Nmm"] for z in drive(F_screw_actual)]

    # Screw torque factor comparison: M3x0.35 (dm=2.773, p=0.35) vs M3x0.25 (dm=2.838, p=0.25) with 60-deg metric flank & collar r_c=2.10, mu=0.23
    def screw_torque_per_N(dm, pitch, r_c=2.10, mu=0.23):
        lam = math.atan(pitch / (math.pi * dm))
        rho = math.atan(mu / math.cos(math.radians(30.0)))
        return 0.5 * dm * math.tan(lam + rho) + mu * r_c

    tq_035 = screw_torque_per_N(2.773, 0.35)
    tq_025 = screw_torque_per_N(2.838, 0.25)
    # Option 1: M3x0.25 screw + 1.25x higher external ratio (e.g. 64T/9T or 2-stage 9.5:1 instead of 7.56:1)
    T_M3x0p25_50T = [t * (tq_025 / tq_035) for t in T_50T_M3x0p35]
    T_M3x0p35_10to1 = [t * (7.5556 / 10.0) for t in T_50T_M3x0p35]
    T_M3x0p25_10to1 = [t * (tq_025 / tq_035) * (7.5556 / 10.0) for t in T_50T_M3x0p35]

    # 3. Actual-mass (137.57 g) 128-corner 6D post-pilot dynamic escape audit
    b92 = head92.Book()
    head92.local(b92)
    fixed = head92.phase("EJECT", 0)
    guest_parts = {n: b92[n][0] for n in b92 if n == "guest tri-flat pin" or n.startswith("guest ball and stem")}
    host_obs = {n: b92[n][0].translate(fixed[b92[n][1]]) for n in ["pilot", "rail-free cage", "V plate", "barrel"] if n in b92}

    m_kg = m_actual_g * 1e-3
    I_kgm2 = 0.4 * m_kg * (0.030 ** 2)
    F_ring_avail = p_actual  # 36.57 N (supplied by 10:1 ejector at 22.06 N*mm <= 23.96 N*mm)
    r_cop = 6.10

    Fx_vals = [-20.0, 0.0]
    Fy_vals = [-25.0 * W_actual, 25.0 * W_actual]
    Fz_vals = [-40.0 * W_actual, 40.0 * W_actual]
    Mx_vals = [-46.0 * W_actual, 46.0 * W_actual]
    My_vals = [-50.8 * W_actual, 50.8 * W_actual]
    Mz_vals = [-math.hypot(50.8, 46.0) * W_actual, math.hypot(50.8, 46.0) * W_actual]

    escape_actual = {}
    for mu in [0.0, 0.23]:
        clean = 0
        recontact = 0
        min_gap = 1e9
        max_tilt = 0.0
        for Fx, Fy, Fz, Mx, My, Mz in product(Fx_vals, Fy_vals, Fz_vals, Mx_vals, My_vals, Mz_vals):
            pos = np.array([6.77, 0.0, 0.0], dtype=float)
            vel = np.zeros(3)
            ang = np.zeros(3)
            omg = np.zeros(3)
            dt = 0.0005
            hit = False
            c_min_gap = 1e9
            for step in range(40):
                F_ring = F_ring_avail if pos[0] <= 7.50 else 0.0
                F_lat = np.array([Fy, Fz])
                ln = np.linalg.norm(F_lat)
                if ln > 1e-9 and F_ring > 0.0:
                    F_lat = F_lat * (1.0 - min(ln, mu * F_ring) / ln)
                M_tip = np.array([My, Mz])
                tn = np.linalg.norm(M_tip)
                if tn > 1e-9 and F_ring > 0.0:
                    M_tip = M_tip * (1.0 - min(tn, F_ring * r_cop) / tn)
                acc = (np.array([Fx + F_ring, F_lat[0], F_lat[1]]) / m_kg) * 1000.0
                alpha = (np.array([Mx, M_tip[0], M_tip[1]]) * 1e-3) / I_kgm2
                vel += acc * dt
                pos += vel * dt
                omg += alpha * dt
                ang += omg * dt
                if step % 2 == 1 or pos[0] >= 8.50:
                    T = np.ascontiguousarray(np.column_stack((rot_xyz(ang[0], ang[1], ang[2]), pos)), dtype=np.float64)
                    for gp in guest_parts.values():
                        g_p = gp.transform(T)
                        for hob in host_obs.values():
                            gap = float(g_p.min_gap(hob, 1.0))
                            if gap < 1e-8:
                                if float((g_p ^ hob).volume()) > 1e-6:
                                    hit = True
                                    break
                            elif gap < c_min_gap:
                                c_min_gap = gap
                        if hit:
                            break
                    if hit:
                        break
                if pos[0] >= 8.50:
                    break
            tilt = math.degrees(math.hypot(ang[1], ang[2]))
            if hit:
                recontact += 1
            else:
                clean += 1
                min_gap = min(min_gap, c_min_gap)
                max_tilt = max(max_tilt, tilt)
        escape_actual[f"mu_{mu:.2f}"] = dict(corners=64, escaped_clean=clean, recontact=recontact, min_gap_mm=min_gap, max_tilt_deg=max_tilt)

    out = dict(
        label="exploratory",
        actual_mass_g=m_actual_g,
        W_actual_N=W_actual,
        curved_top_mortise_uniform_0p35mm_wall=dict(
            variant_A_hx0p60=dict(r_max_mm=r_max_a, steel_wall_mm=10.90 - r_max_a, div3_MPa=rows_a[-1]["min_necessary_MPa"], sf_17_4PH=1000.0 / rows_a[-1]["min_necessary_MPa"]),
            variant_B_hx1p10=dict(r_max_mm=r_max_b, steel_wall_mm=10.90 - r_max_b, div3_MPa=rows_b[-1]["min_necessary_MPa"], sf_17_4PH=1000.0 / rows_b[-1]["min_necessary_MPa"]),
        ),
        ejector_drive_at_137p57g=dict(
            ring_push_N=p_actual,
            screw_thrust_N=F_screw_actual,
            baseline_7p56to1_M3x0p35_Nmm=T_50T_M3x0p35,
            M3x0p25_at_7p56to1_Nmm=T_M3x0p25_50T,
            M3x0p35_at_10to1_Nmm=T_M3x0p35_10to1,
            M3x0p25_at_10to1_Nmm=T_M3x0p25_10to1,
            motor_rating_0615_Nmm=23.96,
            passes_with_10to1_M3x0p35=bool(max(T_M3x0p35_10to1) <= 23.96),
            passes_with_10to1_M3x0p25=bool(max(T_M3x0p25_10to1) <= 23.96),
        ),
        postpilot_6d_escape_at_137p57g=escape_actual,
        scope="Exploratory actual-mass (137.57 g) closure of curved-top mortise (0.35 mm wall), 10:1 ejector ratio, and 128-corner 6D post-pilot escape."
    )
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
