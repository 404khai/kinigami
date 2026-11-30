# cand-d v8 Dossier — Centered Coaxial Tri-Roller Coupler with Positive Deadbolt (Q101)

| Field | Value |
| --- | --- |
| Candidate | `cand-d` v8 (Family B) |
| Governing decision | [Q101](../../docs/decisions/Q101-cand-d-v8-coaxial-tri-roller.md) |
| Enclosing sphere (Q12) | `59.527 mm` declaration envelope; `Ø59.9896 mm` covered 3D mesh (Takes 92/94) `≤ 60.000 mm` |
| Installed mass | `137,569 mg` (`137.569 g`, `W = 1.3491 N`) |
| G4 peak power | `14,250 mW` all-simultaneous peak vs `26,640 mW` (`1S 240 mAh 30C` LiPo, `1.87×` margin) |
| Previous version preserved | [`declaration-v7.json`](declaration-v7.json), [`dossier-v7.md`](dossier-v7.md), run 12 untouched |

## 1. Architecture & Mechanical Evidence Chain (Takes 83–97)

All calculations are archived with deterministic replay scripts and `SHA256SUMS`:

1. **Centered coaxial M18 sleeve & tri-roller cage (Takes 83, 85, 91, 92, 94):**
   - Centered keyed M18 coaxial ring-nut (`e = 0`) eliminates the eccentric sleeve cocking identified in Take 82; extracts cleanly with both outer clamshells installed (Takes 88/92).
   - Rebuilt 17-4PH H1025 steel cage ([Take 91](../../docs/studies/cand-d-captured-cartridge/README.md)): `195.01 MPa` peak at `70 g`, `383.25 MPa` scaled at `137.57 g` (`2.61×` H1025 yield), `50/50` rigid skewed trunnion corridors clear, R3 crowned toes `0.872 GPa` aligned (Take 85).
   - Full 3D CAD mesh clearance sweep ([Take 92](../../docs/studies/captured-transfer92/report92.md)): `70,876` internal pairs and `142,129` registered inter-Kin pairs audited inside `Ø59.9896 mm` with zero unintended collisions; primary pin/flange clears by `0.0574 mm`.

2. **Curved-top deepened Station 1 mortise & 17-4PH front insert ring (Takes 93, 94, 96):**
   - Replaces the over-stressed 7075 Al front mortise (`608.85 MPa` in Take 91) with a `7.60 mm` 17-4PH H1025 front insert ring (`x ∈ [-16.10, -8.50]` local, `r ∈ [9.70, 10.90] mm`, `+2.943 g`, `0.488 MPa` outer 7075 interface) and a curved-top deepened dovetail mortise (`r_max = 10.550 mm`, uniform `0.350 mm` outer steel wall).
   - At full `137.57 g` load ([Take 96](../../docs/studies/cand-d-actual-mass-closure/README.md)): `div=3` minimum necessary contact pressure is `299.22 MPa` (Variant A, `hx = 0.60 mm`, `3.34×` H1025 yield) or `97.48 MPa` (Variant B, `hx = 1.10 mm`, `10.26×` H1025 yield). Zero overlaps with all audited internal components (`min_gap = 0.8025 mm` to selector motor, [Take 94](../../docs/studies/captured-transfer94/README.md)).

3. **Power-off passive retention & Q85-compliant positive deadbolt (Takes 91, 93, 94):**
   - Captured handoff spacer retains `≥0.241–0.2785 mm` far-bush engagement on at least one pin and blocks both residual-torque signs at `μ = 0` before deliberate release (Take 91).
   - Zero-slope (`0.0°` flank) 17-4PH H1025 blocking lug (`0.80 × 1.00 × 1.20 mm`, `+0.0075 g`) on the parked ejector crosshead physically prevents unpowered selector/catch coasting into the withdrawal ramp: `0.0 N` modeled `μ = 0` axial backdrive, `0.30°` free play, `6.58 MPa` shear (`87.7×` SF) and `8.22 MPa` bearing (`121.6×` SF) at `75 N·mm` proof torque ([Take 93](../../docs/studies/cand-d-mortise-detent/README.md)). Zero overlaps at PARK, PRE-STROKE (`0.90 mm`), and EJECT (`min_gap ≥ 1.00 mm`, Take 94). No spring-closed latch, magnet, or SMA is used.

4. **Actual-mass (`137.57 g`) loaded release, drives, & 128-corner 6D post-pilot escape (Takes 95, 96, 97):**
   - Dual NSK 692 relay bearings (`C0 = 98 N` each): `51.78 N` peak radial load at `137.57 g` (`1.89×` static margin, Take 94).
   - Every drive stays within the Faulhaber `0615/06-1` `23.96 N·mm` continuous rating at `137.57 g` ([Take 96](../../docs/studies/cand-d-actual-mass-closure/README.md), [Take 97](../../docs/studies/cand-d-full-drive-power/README.md)):
     - Sleeve (`2×` ratio): `17.44 / 21.80 / 17.83 N·mm` (service / table / fault)
     - Selector (`15:1`): `13.24 / 17.41 / 19.28 N·mm` (rolling / plain / all-mesh)
     - Ejector (`10:1`): `22.06 N·mm` (`M3×0.35`) / `21.85 N·mm` (`M3×0.25`)
     - Yaw (`102:9`): `217.24 N·mm` output vs `11.14 N·mm` tabletop yaw and `51.27 N·mm` 1-unit cantilever lift (`4.24×` margin)
   - Post-pilot 6D escape ([Take 95](../../docs/studies/cand-d-postpilot-escape/README.md), [Take 96](../../docs/studies/cand-d-actual-mass-closure/README.md)): guest pin remains pilot-guided through `x_guest = 6.76 mm` (`0.74 mm` before ejector end-of-stroke), and all `128/128` corners of the full 6D table-load wrench box (`μ = 0` and `0.23`) at `137.57 g` escape cleanly with zero 3D Manifold mesh recontacts (`min_gap ≥ 0.1827 mm`).

## 2. Honest Limitations & Open Items Beyond Gate 1

- **Declaration box proxy vs 3D mesh:** `declaration.json` uses non-overlapping OBB packaging allocations inside `59.527 mm` for the Gate 1 evaluator; the exact 3D curved/cylindrical mesh clearances live in the archived Manifold studies (Takes 91–96, `Ø59.9896 mm` covered).
- **Rescaled actual-mass stress & drive checks:** Takes 94–97 rescale Take 91/85/88 load bounds by `1.965×` (`137.57 / 70 g`); full 3D elastic FEA of the `0.35 mm` steel insert wall, drive-train gear-tooth bending/contact fatigue, and hardware tolerance stackup remain for post-Gate-1 detail engineering.
- **Post-pilot transition:** Take 96's 128-corner 6D rigid-body sweep starts at `x_guest = 6.77 mm` (just past pilot exit) and pairs with the analytic pilot-guided taper assist for `x_guest < 6.76 mm`.
- **Gate 1 scope:** Paper/numerical feasibility only; no physical prototype, dynamic contact solver validation, or R10 acceptance is claimed.
