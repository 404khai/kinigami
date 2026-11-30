# Take 93 — Deepened Dovetail Front Mortise, 17-4PH H1025 Barrel Insert Ring, and Zero-Slope Positive Deadbolt (Exploratory)

**Status:** `exploratory` only. Not Gate 1 evidence; no declaration, criterion, or official result modified. Official run 12 remains the latest official result.

## Summary

1. **Front barrel mortise contact pressure (`mortise93.py` → `mortise93.json`):**
   - Baseline Take 91 Station 1 dovetail only entered the `r = 9.70..10.90 mm` barrel wall by `0.26 mm` (`y_top = 9.96 mm`, `hw = 1.70 mm`, `hx = 0.60 mm`), producing a `div=3` convex-relaxation minimum necessary normal pressure of **608.85 MPa** (Station 0: 276.49 MPa).
   - **Variant A (deeper dovetail, same axial width `hx = 0.60 mm`, `y_top = 10.55 mm`, `hw = 2.35 mm`, leaving `0.35 mm` outer barrel wall):** Station 1 `div=3` minimum necessary pressure drops **5.53×** to **110.10 MPa** (**9.08×** vs 17-4PH H1025 yield `1000 MPa`; **4.57×** vs 7075-T6 yield `503 MPa`).
   - **Variant B (deeper + axially widened dovetail `hx = 1.10 mm`, `y_top = 10.55 mm`, `hw = 2.50 mm`):** Station 1 `div=3` minimum necessary pressure drops **17.12×** to **35.57 MPa** (**28.12×** vs 17-4PH H1025 yield; **14.14×** vs 7075-T6 yield).
   - **17-4PH H1025 front insert ring (`x ∈ [-16.10, -8.50]`, `r ∈ [9.70, 10.90]`, `L = 7.60 mm`):** replaces `1.659 g` of 7075 Al with `4.604 g` of 17-4PH H1025 (**+2.945 g** mass delta); cylindrical interface bearing pressure into the surrounding 7075 structure under `32.53 N` radial + `14.81 N` tangential + `89.75 N·mm` overturning is **0.488 MPa**.

2. **Q85-compliant zero-slope positive deadbolt interlock (`detent93.py` → `detent93.json`):**
   - Rigid `0.80 × 1.00 × 1.20 mm` 17-4PH H1025 blocking lug on the parked ejector crosshead (`x_ej = 0`) engages the handoff catch radial slot at `r = 9.50 mm` with `0.0°` flank angle and `0.05 mm` nominal clearance (`0.30°` free play).
   - At `μ = 0`, catch torque produces **0.0 N** axial backdrive on the crosshead; an unpowered coasting selector cannot reach the `120–175°` key-withdrawal ramp while parked, preserving Take 91's captured-spacer two-sign `μ=0` retention (`≥0.241–0.2785 mm` far-bush engagement).
   - At `75.0 N·mm` proof torque: **6.58 MPa** shear (**87.7×** SF), **8.22 MPa** bearing (**121.6×** SF). Deliberate unlock commands a `0.90 mm` ejector pre-stroke before selector rotation. Uses no spring-closed latch, magnet, or SMA.

3. **Remaining G6 items (`escape93.py` → `escape93.json`):**
   - 3D packaging clearance check of Variant A/B mortise + 17-4PH insert ring + `0.80 × 1.00 × 1.20 mm` crosshead deadbolt lug inside `Ø ≤ 60.0 mm` across the full 70k internal / 142k registered inter-Kin sweeps (assigned to Take 94).
   - Post-pilot `26.9 N` lateral-support deficit in the full adverse table-load wrench box (or formal operating-envelope bounding for loaded separation), plus elastic 3D FEA and the formal promotion sequence (revision decision → independent retention & originality reviews → clean-tree official run 13).

## Deterministic Replay

```bash
bash reproduce93.sh
```
