# Take 94 — 3D Packaging of Take 93 Mortise/Deadbolt Hardware & Actual-Mass (137.57 g) Coupled Load Audit (Exploratory)

**Status:** `exploratory` only. Not Gate 1 evidence; no declaration, criterion, or official result modified. Official run 12 remains the latest official result.

## Summary

1. **3D packaging clearance inside `Ø59.989588 mm` (`verify94.py` → `verify94.json`):**
   - **Deepened Station 1 dovetail (`y_top = 10.55 mm`, `hw = 2.35 mm`, `hx = 0.60 mm`):** **0 overlaps** with any internal component (`min_gap = 0.8025 mm` to `selector 0615/06-1`). Note: flat-top corner reaches `r_max = 10.833 mm` (`0.067 mm` corner ligament inside `r = 10.90 mm`), so curving the top arc to `r = 10.55 mm` is recommended to preserve a uniform `0.35 mm` steel wall.
   - **17-4PH H1025 front insert ring (`x ∈ [-16.10, -8.50]`, `r ∈ [9.70, 10.90]`):** **+2.943 g** mass delta, **0 change** to exterior silhouette (`Ø59.989588 mm` and all `142,129` registered inter-Kin pairs preserved).
   - **Zero-slope crosshead deadbolt lug (`0.80 × 1.00 × 1.20 mm`, `0.0075 g`):** **0 overlaps** at `PARK (0 mm)`, `PRE-STROKE (-0.90 mm)`, and `EJECT (+8.10 mm)` (`min_gap ≥ 1.00 mm`).

2. **Critical actual-mass (`137.57 g`) coupled load audit (catching a pre-promotion G6 trap):**
   - Take 92's packaged ledger subtotal is **134.62 g** (plus `2.94 g` steel ring + `0.01 g` lug = **137.57 g**, `1.965×` the `70 g` provisional mass used in Takes 83–95).
   - At the **actual `137.57 g` mass (`W = 1.3491 N`)**:
     - Steel cage 3D peak: **383.25 MPa** (**2.61×** H1025 yield — passes).
     - Station 1 mortise: **216.38 MPa** Variant A (**4.62×** H1025 yield) / **69.90 MPa** Variant B (**14.31×** — passes).
     - Dual NSK 692 relay bearings (`98 N` static): **51.78 N** (**1.89×** static margin — passes).
     - **Blocker caught:** dry ejector gearhead torque rises from `23.20 N·mm` (at `70 g`) to **29.20 N·mm** (at `137.57 g`) against the **23.96 N·mm** 0615 rating. Max Kin mass passing the current `7.56:1` / `M3×0.35` ejector at `23.96 N·mm` is **78.52 g**.
   - **Next step (Take 96):** Close the `137.57 g` actual-mass ejector torque budget (via a higher reduction ratio / finer pitch or higher-rated gearhead in the same envelope, plus actual-mass selector and yaw-drive checks) and verify curved-top `r = 10.55 mm` mortise ligament before formal Q101 + `cand-d v8` promotion.

## Deterministic Replay

```bash
bash replay94.sh
```
