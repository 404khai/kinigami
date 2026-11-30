# Q103 — Adopt 2-motor desmodromic concentric-dwell 3-dog + 45° open-funnel coupler in cand-d v9

| Field | Value |
| --- | --- |
| Status | accepted revision direction; not a gate verdict |
| Recorded | 2026-11-30 |
| Supersedes | Q101's 5-motor coaxial tri-roller architecture for cand-d v9 only; Q101 and Q102's adverse run 13 result stand. |
| Provenance | **agent decision under explicit owner delegation** |

Following [Q102](Q102-gate1-run13-disposition.md), which kept G6 failed on cand-d v8 after official Run 13, parallel Takes 98–99 (`411b640`) established that the 5-motor `137.7 g` deep-bore coaxial tri-roller family fails packaged quasistatic separation (`59.10 N` unsupported lateral load after pilot exit), `μ = 0` retention (`2.697` free screw turns clear the forward key), actual-mass drive bounds, and Variant B stress screens.

Takes 100, 101a/101b, and 102a/102b (`883ba8c`, `7b08990`, `634ef2a`) therefore redesigned the Kin around a lighter **2-motor desmodromic concentric-dwell 3-dog + 45° open-funnel coupler** inside Q12's unchanged `60 mm` enclosing sphere. This decision promotes that cleaned architecture to **cand-d v9**:

1. **Mass, envelope, collisions, and service (Take 102b, `docs/studies/desmodromic-clean102b/`):**
   - Full covered 3D package fits inside **`Ø59.6400 mm ≤ 60.0 mm`** (continuous single enclosing sphere across all poses) at **`66.582 g`** modeled mass (less than half of v8's `137.57 g`).
   - **Zero (`0`) detected overlaps** across **`481,950` internal** and **`29,261,250` registered two-Kin** pair-poses (with continuous registered verification).
   - **Full reversible assembly and service:** both PA12 outer covers pull clear, the cell/cradle/leads remove cleanly, and the pinless ejector fork inserts axially into the completed rotor followed by both radial follower pins.
2. **Passive power-off retention without springs, magnets, or SMA (Q85; Take 102a, `docs/studies/desmodromic-verify102a/`):**
   - Three radial 17-4PH H1025 locking dogs engage a **`-3°` undercut guest locking shoulder** (remains inward-facing even at `1°` adverse dog tilt).
   - A 17-4PH H1025 **closed-track desmodromic cam plate** stops dog radial motion after `0.055 mm` at PARK (well before the `1.30 mm` shoulder clearance), with a smooth concentric dwell (`dr/dθ = 0`) transmitting zero ideal backdrive torque.
   - A **`108:1` single-start worm drive** (`m = 0.25 mm`, `d1 = 3.0 mm`, `λ = 4.764°`) admits static self-locking in both torque directions across all `31/31` sampled phases for `μ = 0.12–0.23` (highest required friction `μ_req = 0.1065`). No lock at `μ = 0` is claimed.
3. **Bounded loaded unlock, ejection, and G4 power margin (Takes 100, 102a, 102b):**
   - Dry six-axis contact dog-retraction torque is **`58.89 / 78.85 N·mm`** (adverse signed-tripod side-load **`409.41 N·mm`**) against **`607.52 N·mm`** nominal worm output (**`7.7×–10.3×`** nominal / **`1.48×`** adverse torque margin).
   - Two Faulhaber 0615/06-1 actuators (coupler + yaw) plus electronics draw **`6,420 mW`** simultaneous peak against the 1S 240 mAh 30C LiPo's **`26,640 mW`** continuous output (**`4.15×`** G4 power margin).
   - The `45°` open funnel provides positive self-release (`sin 45° − μ cos 45° = +0.5445 N/N` at `μ = 0.23`), centered sweep clears through `5.45 mm`, and the flange cannot wedge between opposite bore walls.
4. **Explicitly declared limitations and non-claims (no silent waivers):**
   - **C95400 bronze worm-wheel flank contact:** optimistic full-face Hertzian flank screen is **`199.91 MPa`** (below C95400's `221 MPa` tensile yield and typical `~450–550 MPa` AGMA contact allowable, but above a `0.5 × Sy = 110.5 MPa` screen; only `2.45 mm` of projected width lies within worm reach). Single-pin adverse side-load contact on the 17-4PH track screens at `623.84 MPa` (`316.22 MPa` nominal vs `1000 MPa` H1025 yield); assigned-load FE peaks on slot lip (`38.10 MPa`), dog (`54.77 MPa`), shoulder (`14.19 MPa`), and frame sector (`23.99 MPa`) all carry `>18×` yield margin.
   - **Terminal separation boundary condition (`≥ 5.20 mm`):** at `5.20 mm` the centered guest tip clears the host funnel mouth; under `20 N` compression the pusher-only state lacks `26.20 N` lateral (or `7.04 N·mm` roll) support. No ballistic or velocity credit is claimed; independent external/tabletop support must carry the guest wrench once mouth contact ends.
   - **Chassis keel FE:** isolated 1 N keel check did not converge cleanly due to local corner stress concentration; installed cover/frame load sharing remains to be validated in Gate 2/3.
   - **Gate status:** Q103 freezes cand-d v9 for fresh independent G6 retention and G7/G8 originality reviews prior to clean-tree Official Gate 1 Run 14. Q12 (`60 mm`), Q85, and `gate1-v1` remain unchanged.
