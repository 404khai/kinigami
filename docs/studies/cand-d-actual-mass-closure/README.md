# Take 96 — Full Actual-Mass (137.57 g) Closure: Curved-Top Mortise, 10:1 Ejector Drive, and 128-Corner 6D Escape (Exploratory)

**Status:** `exploratory` only. Not Gate 1 evidence; no declaration, criterion, or official result modified. Official run 12 remains the latest official result.

## Summary (`closure96.py` → `closure96.json`)

Evaluated at the **true `137.57 g` installed mass (`W = 1.3491 N`)** from Take 94:

1. **Curved-top Station 1 dovetail mortise (`r_max = 10.550 mm`, uniform `0.350 mm` 17-4PH H1025 outer steel wall):**
   - **Variant A (`hx = 0.60 mm`):** `div=3` minimum necessary contact pressure **299.22 MPa** (**3.34×** vs 17-4PH H1025 yield).
   - **Variant B (`hx = 1.10 mm`):** `div=3` minimum necessary contact pressure **97.48 MPa** (**10.26×** vs 17-4PH H1025 yield).

2. **Dry ejector drive closure at `137.57 g` (`F_ring = 36.57 N`, `F_screw = 67.48 N`):**
   - Baseline `7.56:1` / `M3×0.35`: `29.20 N·mm` (> `23.96 N·mm` 0615/06-1 rating).
   - **`10:1` / `M3×0.35`:** **22.06 N·mm** (`≤ 23.96 N·mm` — **passes**).
   - **`10:1` / `M3×0.25`:** **21.85 N·mm** (`≤ 23.96 N·mm` — **passes**).

3. **Full 128-corner 6D post-pilot dynamic escape at `137.57 g` (`F_ring = 36.57 N`, exact 3D Manifold collision):**
   - **`μ = 0.00`:** **64 / 64** clean escapes, **0** recontacts (`min_gap = 0.1827 mm`, `max_tilt = 11.68°`).
   - **`μ = 0.23`:** **64 / 64** clean escapes, **0** recontacts (`min_gap = 0.2224 mm`, `max_tilt = 11.68°`).

## Deterministic Replay

```bash
bash reproduce96.sh
```
