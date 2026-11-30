# Q104 — Gate 1 run 14 disposition (cand-d v9)

| Field | Value |
| --- | --- |
| Status | accepted |
| Recorded | 2026-11-30 |
| Supersedes | Q102's open Gate 1 action for cand-d (historical Run 13 result stands). |
| Provenance | **agent decision under explicit owner delegation** |

## Official Evaluation Result

Clean-tree `ReleaseSafe` run [`results/gates/gate1-v1/run14-c2682a5-ReleaseSafe.json`](../../results/gates/gate1-v1/run14-c2682a5-ReleaseSafe.json) evaluated frozen **`cand-d v9`** (`declaration_sha256: 61a6928fc22aa73a0428aa9ec0df94996df7551c8939efad55b520a1d38e456a`, commit `c2682a5`, `working_tree_dirty: false`) against unchanged `criteria/gates/gate1-v1.json` (`ffe135329340...`) and unchanged Q12 (`60 mm` enclosing sphere):

- **Outcome:** **`pass`** — **G1 pass, G2 pass, G3 pass, G4 pass, G5 pass, G6 pass, G7 pass, G8 pass** (`failed_items: []`, `unresolved_items: []`).
- **G1–G5:** `59.527 mm` declaration body diagonal (`Ø59.6400 mm` covered Take 102b continuous 3D enclosing sphere), `105/105` non-interfering declaration pairs (`0` overlaps across `481,950` internal and `29,261,250` registered Take 102b poses), `0` estimates, `66.582 g` (`66,582 mg`), `6,420 mW ≤ 26,640 mW` (`4.15×` G4 power margin, `1,044.7 s` endurance), `3-unit` chain pass.
- **G6 (independent retention review):** [`candidates/cand-d/retention-review-v9-r1.md`](../../candidates/cand-d/retention-review-v9-r1.md) returned **`outcome: pass`** (`CPL-005`, `CPL-009`, `Q85` satisfied without springs, magnets, or SMA).
- **G7–G8 (independent originality review):** [`candidates/cand-d/originality-review-gate1-v9-r1.md`](../../candidates/cand-d/originality-review-gate1-v9-r1.md) returned **`outcome: pass`** (`high_cells_f1_f2: 0`, both Q62 §3 exclusions `not_present`).

## Disposition & Gate 2/3 Follow-Ups

`cand-d v9` advances past Gate 1 (paper gate) with the following non-blocking limitations explicitly carried forward for Gate 2/3 physical and dynamic validation (never waived):

1. C95400 bronze 108T worm-wheel flank contact (`199.91 MPa` optimistic full-face screen, `2.45 mm` projected worm reach): wear/life validation under cyclic loading.
2. Single-pin adverse side-load contact on the 17-4PH cam track (`623.84 MPa` vs `316.22 MPa` nominal).
3. External/tabletop support handoff boundary at `s ≥ 5.20 mm` after funnel mouth clearance (no velocity credit).
4. `14.5°` modeled outer track facet dwell-ramp coupling vs smooth dwell.
5. Installed cover/frame load sharing for the 7075 chassis tie/keel (`716 MPa` isolated `20 N` section bound).

PR #24 remains open and unmerged awaiting owner review.
