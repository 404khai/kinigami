"""Take 93: Deepened/widened dovetail Station 1 mortise + 17-4PH H1025 steel barrel insert ring."""
import json, math, sys, os
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from manifold3d import Manifold

BASE91 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "cand-d-captured-cartridge"))
sys.path.insert(0, BASE91)
os.chdir(BASE91)
from package91 import book, h
from support91 import solve, table, wrench

def box(xr, yr, zr):
    return Manifold.cube((xr[1] - xr[0], yr[1] - yr[0], zr[1] - zr[0])).translate((xr[0], yr[0], zr[0]))

def rib_at(x, y, hw, hx):
    return box((x - hx, x + hx), (y - 0.025, y + 0.025), (-hw, hw))

def screen93(poly, xd, force, div):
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
            for A, B, C in tris:
                ab = (A + B) / 2
                bc = (B + C) / 2
                ca = (C + A) / 2
                tris2.extend([[A, ab, ca], [ab, B, bc], [ca, bc, C], [ab, bc, ca]])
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
    assert s.success, f"LP failed: {s.message}"
    dual = s.eqlin.marginals
    target = np.r_[-force, [0.0, 0.0, 0.0]]
    cap = a @ np.maximum(0.0, (dual @ E[:, :-1]).reshape(-1, 3).max(axis=1))
    return dict(
        div=div,
        face_cells=int(n),
        feasible=bool(s.success),
        min_necessary_MPa=float(s.fun),
        dual_ratio_MPa=float((dual @ target) / cap),
        eq_max_residual=float(np.max(np.abs(E @ s.x - target))),
    )

def main():
    b = book()
    barrel_ring = h.ring((-16.10, -0.02), 9.70, 10.90)
    R = solve(table(), [-14.75, -10.21, -10.21], 0, 0)[0]

    base_stations = []
    for j, x in enumerate([-14.75, -10.21]):
        key = b["cage ground station " + str(j)][0] ^ barrel_ring
        F = np.r_[0.0, -R[1 + 2 * j : 3 + 2 * j]]
        rows = [screen93(key, np.array([x, 3.64, 0.0]), F, k) for k in [0, 1, 2, 3]]
        base_stations.append(dict(station=j, x=x, seat_volume=float(key.volume()), div3_MPa=rows[-1]["min_necessary_MPa"], rows=rows))

    x1 = -10.21
    F1 = np.r_[0.0, -R[3:5]]

    # Variant A: Deeper dovetail rib to y=10.55 (0.85 mm into barrel ring, 0.35 mm steel outer wall), same axial width hx=0.60, hw=2.35
    rib_deep = (rib_at(x1, 4.20, 0.80, 0.60) + rib_at(x1, 10.55, 2.35, 0.60)).hull()
    key1_deep = rib_deep ^ barrel_ring
    deep_rows = [screen93(key1_deep, np.array([x1, 3.64, 0.0]), F1, k) for k in [0, 1, 2, 3]]

    # Variant B: Deeper + axially widened dovetail rib to y=10.55, hx=1.10 (2.20 mm axial span inside ring), hw=2.50
    rib_wide = (rib_at(x1, 4.20, 0.80, 0.60) + rib_at(x1, 9.65, 1.70, 0.60) + rib_at(x1, 10.55, 2.50, 1.10)).hull()
    key1_wide = rib_wide ^ barrel_ring
    wide_rows = [screen93(key1_wide, np.array([x1, 3.64, 0.0]), F1, k) for k in [0, 1, 2, 3]]

    # 17-4PH H1025 steel front insert ring: x in [-16.10, -8.50] (L=7.60 mm), r in [9.70, 10.90]
    L_ring = 7.60
    r_in, r_out = 9.70, 10.90
    vol_ring_mm3 = math.pi * (r_out**2 - r_in**2) * L_ring
    mass_steel_g = vol_ring_mm3 * 7.80e-3
    mass_al_g = vol_ring_mm3 * 2.81e-3
    mass_delta_g = mass_steel_g - mass_al_g

    F_rad, F_tan, M_ov = 32.53, 14.81, 89.75
    p_radial_mean = math.hypot(F_rad, F_tan) / (2.0 * r_out * L_ring)
    p_moment_peak = (6.0 * M_ov) / (math.pi * r_out * (L_ring**2))
    p_interface_upper_MPa = p_radial_mean + p_moment_peak

    Sy_17_4PH = 1000.0
    Sy_7075 = 503.0

    out = dict(
        label="exploratory",
        baseline_div3_MPa=[base_stations[0]["div3_MPa"], base_stations[1]["div3_MPa"]],
        station1_deep_dovetail=dict(
            params=dict(x_center=x1, y_top=10.55, hw_top=2.35, hx_top=0.60),
            seat_volume_mm3=float(key1_deep.volume()),
            div3_min_necessary_MPa=deep_rows[-1]["min_necessary_MPa"],
            ratio_vs_17_4PH_H1025_yield=Sy_17_4PH / deep_rows[-1]["min_necessary_MPa"],
            ratio_vs_7075_T6_yield=Sy_7075 / deep_rows[-1]["min_necessary_MPa"],
            rows=deep_rows,
        ),
        station1_deep_wide_dovetail=dict(
            params=dict(x_center=x1, y_top=10.55, hw_top=2.50, hx_top=1.10),
            seat_volume_mm3=float(key1_wide.volume()),
            div3_min_necessary_MPa=wide_rows[-1]["min_necessary_MPa"],
            ratio_vs_17_4PH_H1025_yield=Sy_17_4PH / wide_rows[-1]["min_necessary_MPa"],
            ratio_vs_7075_T6_yield=Sy_7075 / wide_rows[-1]["min_necessary_MPa"],
            rows=wide_rows,
        ),
        steel_insert_ring=dict(
            material="17-4PH H1025",
            Sy_MPa=Sy_17_4PH,
            x_range_mm=[-16.10, -8.50],
            r_range_mm=[r_in, r_out],
            volume_mm3=vol_ring_mm3,
            mass_steel_g=mass_steel_g,
            mass_al_replaced_g=mass_al_g,
            mass_delta_g=mass_delta_g,
            outer_7075_interface_pressure_MPa=p_interface_upper_MPa,
            outer_7075_yield_margin=Sy_7075 / p_interface_upper_MPa,
        ),
        scope="Exploratory convex-relaxation mortise lower bound + cylindrical steel-to-7075 interface sizing; not a full elastic 3D FEA or fatigue qualification."
    )
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
