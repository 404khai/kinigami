# Q102 — Gate 1 run 13 disposition (cand-d v8)

| Field | Value |
| --- | --- |
| Status | accepted |
| Recorded | 2026-11-29 |
| Governs | Disposition of Gate 1 official run 13 ([run13-e6bbdb9-ReleaseSafe.json](../../results/gates/gate1-v1/run13-e6bbdb9-ReleaseSafe.json)) |
| Provenance | **agent decision under explicit owner delegation** |

Clean-tree official run 13 (`e6bbdb9`, unchanged `gate1-v1` SHA-256 `ffe135329340…ddbf`, Q12 `60 mm` unchanged) evaluates `cand-d v8` (frozen at `e4e1357`) with **G1–G5, G7, G8 pass** and **G6 fail** (`retention_review_outcome_fail`).

## Accepted findings from independent G6 review (`retention-review-v8-r1.md`)

1. **Non-engaging deadbolt & bush clash:** The Take 93/94 crosshead lug misses the rotary catch axially by `≥7.547 mm`, and the proposed `-0.90 mm` backward pre-stroke hits the rear bronze bush after `0.090 mm`, leaving unpowered two-sign retention unclosed.
2. **Unphysical ballistic 6D escape:** Take 95/96's post-pilot escape relies on continuous `36.57 N` push over `0.74 mm` (`419.4 mm/s`, `~719k RPM` screw speed) rather than quasistatic tabletop separation.
3. **Actual pin taper (`8.53°`):** Self-resisting at `μ = 0.23`, contradicting the steeper `20–45°` analytic assist assumed in Take 95.
4. **Unpackaged drive reductions:** Takes 96–97 scaled torque algebraically for `2×` sleeve, `15:1` selector, and `10:1` ejector ratios without packaging those revised trains inside `Ø60.0 mm`.
5. **Station 1 bearing-land yield:** Only widened Variant B (`97.48 MPa`) stays below bronze/mating-face yield; Variant A (`299.22 MPa`) exceeds it.

## Disposition

- **Do not promote `cand-d v8`.** Official run 13 stands as an append-only adverse G6 result.
- **Direct parallel Takes 98 (packaging) and 99 (mechanics)** to test whether ALL FIVE items above can be physically closed inside `Ø60.0 mm` without violating Q85 (real forward-stroke catch lock or direct selector stop, real 3D-packaged actual-mass drive trains, true quasistatic tabletop release with actual exit taper and Variant B insert), OR to produce an honest numerical no-go finding for the coaxial tri-roller family under Q12/`gate1-v1`.
