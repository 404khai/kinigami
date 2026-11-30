# Take 100 — 2-motor desmodromic concentric-dwell 3-dog + 45° open-funnel coupler (exploratory)

**Status:** Exploratory study (does not modify declarations, criteria, or official Gate 1 results; Official Run 13 remains latest).

## Motivation

Takes 98–99 showed that the 5-motor `137.7 g` coaxial tri-roller route cannot close G6 inside `Ø60.0 mm` without violating quasistatic tabletop separation (`59.10 N` unsupported lateral load after pilot exit), `μ=0` retention (`2.697` free screw turns), actual-mass drive ratings, and Variant B bronze/steel FE margins. Take 100 evaluates a clean 2-motor architectural pivot:

- **2 motors total** (`2× 0615/06-1`, `23.96 N·mm` rated): one coupler worm drive + one yaw drive → actual packaged mass drops from `137.7 g` to **`66.841 g`** (`W = 0.6555 N`), cutting tabletop loads by `2.06×`.
- **Passive power-off retention (Q11, CPL-009, Q85 — no springs, no magnets, no SMA):**
  - 3 radial 17-4PH H1025 locking dogs engage `1.30 mm` radially behind a `0°` flat steel shoulder on the guest stud (`R_head = 6.80 mm`), driven positively in both lock and unlock directions by a 3-fold symmetric C95400 Al-bronze **desmodromic cam ring**.
  - Over `θ ∈ [0°, 15°]`, the cam ring provides an exact concentric circular dwell (`dr/dθ = 0` identically): any 6D guest wrench produces **`0.0 N·mm`** torque on the cam ring even at `μ = 0`, and 3-fold symmetry puts the ring CoM on its rotation axis (`0.0 N·mm` gravity/linear-accel torque).
  - The cam ring OD carries `Z_2 = 108` worm teeth (`m = 0.25 mm`) driven by a single-start 17-4PH steel worm (`d_1 = 3.0 mm`, lead angle `λ = 4.764° < arctan(0.12) = 6.843°`), which is geometrically self-locking under both lubricated (`μ = 0.12`) and dry (`μ = 0.23`) friction.
- **Loaded unlock & quasistatic 45° open-funnel separation:**
  - Dry worm + miter drive delivers `T_cam_avail = 607.52 N·mm` vs `84.07 N·mm` required for worst-case loaded dog retraction (**`7.23×` margin**).
  - Over `θ ∈ [45°, 90°]`, the central ejector advances `5.50 mm` (`54.40 N` available vs `27.11 N` required for `20 N` axial compression + dry bore drag from the full `30.92 N` lateral tabletop load → **`2.01×` margin**), exiting through a `45°` open funnel (`+0.5445 N/N` positive self-release, never self-resisting).

## Summary of deterministic Take 100 results (`take100.json`)

| Metric | Value | Limit / Reference |
| --- | --- | --- |
| Actual packaged mass | `66.841 g` (`0.6555 N`) | — |
| Max enclosing sphere (`±15°` yaw) | **`Ø49.053 mm`** | `≤ 60.0 mm` (Q12, `10.95 mm` margin) |
| All-pairs 3D overlaps (`6` phases, `816` pairs) | **`0.000000 mm³`** | `0` |
| Registered two-Kin yaw overlaps (`-15°, 0°, +15°`) | **`0.000000 mm³`** | `0` |
| `μ = 0` guest-wrench cam torque on dwell | `0.0 N·mm` | `0` |
| Worm self-locking (`λ = 4.764°`) | `true` (`μ = 0.12` & `0.23`) | `λ < arctan(μ)` |
| Loaded dog retraction margin (dry) | **`7.23×`** (`607.52 / 84.07 N·mm`) | `≥ 1.0×` |
| Loaded ejection force margin (dry) | **`2.01×`** (`54.40 / 27.11 N`) | `≥ 1.0×` |
| `45°` open-funnel self-release | `+0.5445 N/N` | `> 0` |
| Yaw drive margin (1-unit cantilever) | **`9.11×`** (`230.02 / 25.24 N·mm`) | `≥ 1.0×` |
| Stress screens (17-4PH / C95400) | `2.08` / `2.71` / `49.84 MPa` | `480.7×` / `81.5×` / `4.4×` yield |
| G4 simultaneous peak power | **`6,420 mW`** | `≤ 26,640 mW` (`4.15×` margin) |

## Limitations (to be audited in Take 101)

- This is an exploratory 3D packaging and first-order mechanics screen; it does **not** include 3D finite-element contact stress, full 6D eccentric-cocking/tilted-guest bore clearance during the `0..3.40 mm` ejection phase, explicit miter-to-motor shaft/housing supports, or service-extraction paths. Independent adversarial Take 101 audits are required before any v9 revision decision.

## Reproduction

```sh
./reproduce100.sh
```
