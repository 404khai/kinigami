# cand-d v9 Dossier — 2-Motor Desmodromic Concentric-Dwell 3-Dog + 45° Open-Funnel Coupler

- **Candidate:** `cand-d`, **version 9** (Family B), governing decision [Q103](../../docs/decisions/Q103-cand-d-v9-desmodromic-3dog.md)
- **Supporting studies:**
  - Take 100 (`docs/studies/cand-d-desmodromic-3dog/`, `883ba8c`): architectural baseline
  - Take 101a/101b (`docs/studies/desmodromic-mechanics101a/`, `docs/studies/desmodromic-pack101b/`, `7b08990`): first adversarial audit
  - Take 102b (`docs/studies/desmodromic-clean102b/`, `634ef2a`): full 3D covered package cleanup (**45/45 hashes verified**, 12 JSONs + 3D scene byte-identical)
  - Take 102a (`docs/studies/desmodromic-verify102a/`, `634ef2a`): independent adversarial mechanics audit on the final `66.582 g` Take 102b solids (**11/11 outputs byte-identical**)

## Summary of Verified Metrics

| Metric | Value | Requirement / Target | Source |
| --- | --- | --- | --- |
| Covered 3D enclosing sphere | **Ø59.6400 mm** (continuous single sphere) | `≤ 60.0 mm` (Q12 / G1) | Take 102b `package.json` |
| Declaration body diagonal | **59.528 mm** | `≤ 60.0 mm` (G1) | `gen_declaration.py` |
| Modeled Kin mass | **66.582 g** (`66,582 mg`) | Derived from solid CAD ledger (G3) | Take 102b `package.json` |
| Internal / registered collisions | **0 / 481,950** internal; **0 / 29,261,250** registered | 0 overlaps (G2 / G5) | Take 102b `internal.json`, `registered.json`, `registered_continuous.json` |
| Assembly & service | Both covers pull clear; cell/cradle/leads out; pinless fork inserts axially into completed rotor | Reversible assembly & service (G2) | Take 102b `pulls.json`, `sequence.py` |
| G4 simultaneous peak power | **6,420 mW** (2x 0615 + MCU/sensors) | `≤ 26,640 mW` LiPo (**4.15×**) | `gen_declaration.py` |
| Power-off retention | 3x radial 17-4PH dogs on `-3°` undercut shoulder + 17-4PH closed-track cam (0.055 mm PARK stop) + 108:1 self-locking worm (31/31 phases lock for `μ = 0.12–0.23`, `μ_req ≤ 0.1065`) | Passive unpowered hold, no springs/magnets/SMA (Q85 / G6) | Take 102a `retention102.json`, `mesh102.json` |
| Loaded unlock torque | **58.89 / 78.85 N·mm** (6-axis dry); **409.41 N·mm** (adverse side-load) | `≤ 607.52 N·mm` worm output (**7.7×–10.3×** / **1.48×**) | Take 102a `unlock102.json` |
| Assigned-load FE peaks | Slot lip **38.10 MPa**, dog **54.77 MPa**, shoulder **14.19 MPa**, frame sector **23.99 MPa** | 17-4PH H1025 `1000 MPa` / 7075 `503 MPa` (`>18×`) | Take 102a `fe102.json`, Take 102b `mechanics.json` |
| Pin/track contact | **316.22 MPa** nominal; **623.84 MPa** single-pin adverse side-load | 17-4PH H1025 `1000 MPa` | Take 102a `stress102.json` |
| Bronze 108T worm-wheel flank | **199.91 MPa** (optimistic full 6 mm face; 2.45 mm projected worm reach) | Below C95400 `221 MPa` tensile yield & `~450–550 MPa` AGMA contact allowable; above `0.5×Sy = 110.5 MPa` screen | Take 102a `stress102.json`, Take 102b `mechanics.json` |
| Separation path | Centered sweep clears through **5.45 mm**; `45°` open funnel self-releases (`+0.5445 N/N`) & prevents bore wedging | Explicit external/tabletop support required after tip clears mouth at `5.20 mm` (no velocity credit) | Take 102a `exit102.json`, `handoff102.json` |
