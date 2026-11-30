# Gate 1 paper-gate run 1

- Report: `run1-b1d0a81-ReleaseSafe.json` (code revision `b1d0a81`, `working_tree_dirty: false`, ReleaseSafe, Zig 0.17.0, aarch64-macos)
- Criteria: `criteria/gates/gate1-v1.json`, sha256 `ffe135329340…ddbf` (matches `criteria/REGISTER.md`)
- Label: **exploratory**. The paper gate is **not feasibility evidence**. It screens declarations on paper; it validates no mechanism, solver or physical behaviour.
- Note: the report prints `protocol_revision 1`. Q63 (rev. 2) clarifies the protocol; the evaluator output was not changed.

## Outcome

| Candidate | Overall | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cand-a v1 | **unresolved** | pass | pass | unresolved | pass | pass | unresolved | pass | pass |
| cand-b v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |
| cand-c v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |

**Survivors: none.** A candidate proceeds only if every item passes. Unresolved is not a pass.

## Values

| | cand-a | cand-b | cand-c |
| --- | --- | --- | --- |
| G1 stowed diameter (limit 60 mm) | 59.060 mm | 55.498 mm | 59.000 mm |
| G4 declared mass | 39.814 g | 34.559 g | 60.656 g |
| G4 peak power / limit | 2861 / 19425 mW | 9594 / 13875 mW | 6298 / 49950 mW |
| G4 average power | 160 mW | 195 mW | 436 mW |
| Endurance (reported only, no threshold) | 29137.5 s | 17076.9 s | 9165.1 s |
| G2 pairs tested | 153 | 66 | 91 |
| G5 | supported at roll 0° | no supported chain (rolls 0°, 180°) | no supported chain (rolls 0°, 90°, 180°, 270°) |

Power margin = limit minus peak: cand-a 16564 mW, cand-b 4281 mW, cand-c 43652 mW. Endurance is `mJ / mW` (seconds) per Q63; it does not enter the outcome.
cand-a's stowed diameter has only 0.94 mm of margin to the limit.

## Unresolved items

- **G3 (all three):** the mass, dimension or power basis of many components is flagged as estimate. Per-component reasons are in the JSON. cand-a: controller, kick-driver, release SMA wires, unresolved-bucket. cand-b: latch-mech, sma-wire, pogo-block, controller, boost, shells, wiring. cand-c: shell halves, controller, motor-driver, head-servo, head-ram and tail-socket cartridges, chassis-frame, pole hardware.
- **G6 (all three):** independent retention review is `unresolved`; the dossiers do not size the retention and alignment features.
- **G7 (cand-b, cand-c):** originality review `unresolved`. **G8** is `review_incomplete` for the same candidates.

## Candidates and reasons (kept per SEL-007)

### cand-a (family A, hexagonal tumbler): unresolved
No failed item. Blocked by G3 estimates and G6. G7/G8 pass, with moderate cells against M-Blocks and 3D M-Blocks, and a newly found hexagonal electrohydraulic module reference rated provisionally.
Revision would need: (1) replace the estimate bases in G3 with evidence; (2) size the ball-lock, spring preload, release-wire force balance, cone angle, chamfer and tolerances, and estimate the capture window; (3) state the tumbling axis and show chain alignment through a step; (4) resolve the rigid key-and-lock versus chain-bending conflict (Q31); (5) re-review locomotion and visual ratings once designed. A coupler change needs a new version and a fresh review.

### cand-b (family B): fail
G5 fails: no mating roll gives a supported chain, in the dossier's own stowed pose. Also unresolved on G3, G6, G7, G8.
Revision would need: (1) a geometry or pose where a chain is statically supported at some roll; (2) the missing groove, hook, spring, funnel and friction dimensions and a capacity estimate for the 1.5 mm PA12 walls; (3) address CONRO D2 (rated high, SMA-released spring latch) by changing the release principle or recording a rationale; add CONRO to the corpus by decision record; (4) G3 estimates; (5) an r2 originality review reading the primary papers for M-TRAN, PolyBot, CKBot, SuperBot, Sambot and CONRO.

### cand-c (family C, pendulum sphere): fail
G5 fails at all four rolls tested. Also unresolved on G3, G6, G7, G8.
Revision would need: (1) a geometry where a chain is supported at some roll; (2) jaw, throat, spring rate, preload, retention force, funnel angle and capture window; servo retraction force and a mechanism for the 9 mm ram stroke; (3) differentiate from pendulum spheres (PenduMorph, Rotundus, Sphero/BB-8, SnailBot, MOPARAS), reading the Rotundus patent and PenduMorph paper, since D1 vs Rotundus could reach high and fail rule 2; (4) re-rate visual identity once finish exists; (5) add the new references to the corpus by decision record; (6) G3 estimates.

## Problems found

- The report states protocol revision 1 although Q63 made revision 2 current.
- Reviews for cand-a use corpus summaries and search results for some references; primary sources were not all read, so some ratings are provisional.

# Gate 1 paper-gate run 2

- Report: `run2-3e3d63b-ReleaseSafe.json` (code revision `3e3d63b`, `working_tree_dirty: false`, ReleaseSafe, Zig 0.17.0, aarch64-macos)
- Criteria: unchanged `criteria/gates/gate1-v1.json`, sha256 `ffe135329340…ddbf`. Protocol rev. 2 (Q63); the report still prints `protocol_revision 1` (Q64 §4).
- Candidates: cand-a **v2** (Q66; v1 kept as `declaration-v1.json`, Q65). cand-b v1 and cand-c v1 are re-evaluated unchanged.
- Order: candidate `5624161` → reviews `3e3d63b` → this evaluation. Label: **exploratory**. This is not feasibility evidence.

| Candidate | Overall | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cand-a v2 | **unresolved** | pass | pass | pass | pass | pass | unresolved | pass | pass |
| cand-b v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |
| cand-c v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |

**Survivors: none.**

cand-a v2 values:

| Item | Value |
| --- | --- |
| G1 | D = 58.181 mm against the 60 mm limit, margin 1.819 mm (v1: 0.94 mm). The sphere is set by the hexagon corners |
| G2 | 1326 pairs tested, no interference |
| G3 | every component cited, no estimate basis (v1: 13 flags) |
| G4 | mass 36.550 g. Peak 8899 mW against a 19 425 mW limit, margin 10 526 mW. Average 2684 mW. Endurance 1737 s, reported only |
| G5 | supported at roll 0° |
| G7, G8 | originality pass with two single highs, both D2: CONRO (Q64-C21) and PolyBot (C12), for SMA-released latches on grooved pins |
| G6 | retention review **unresolved**. The toggle's over-centre geometry and spring direction are not defined, and whether it is bistable or monostable is not settled. The tension path leaves about 0.1 mm of PA12 wall. The puck bearing is not declared |

cand-b and cand-c results are identical to run 1.

Revision needs for a v3 of cand-a are listed in `candidates/cand-a/retention-review-v2-r1.md` §6 and in Q67.

# Gate 1 paper-gate run 3

- Report: `run3-447dc70-ReleaseSafe.json` (code revision `447dc70`, `working_tree_dirty: false`, ReleaseSafe).
- Criteria: unchanged `gate1-v1`, sha256 `ffe135329340…ddbf`.
- Candidates: cand-a **v3** (Q68). v2 is preserved as `declaration-v2.json`. cand-b v1 and cand-c v1 are unchanged.
- Order: candidate `6fc276b` → reviews `447dc70` → this evaluation.
- Label: **exploratory**.

| Candidate | Overall | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cand-a v3 | **fail** | pass | pass | pass | pass | pass | **fail** | pass | pass |
| cand-b v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |
| cand-c v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |

**Survivors: none.**

cand-a v3 values:
- **G1:** D 58.181 mm, margin 1.819 mm.
- **G2:** 2145 pairs tested, no interference.
- **G4:** 41.849 g. Peak 4807 mW against a 19 425 mW limit. Average 2899 mW.
- **G7, G8:** pass. The only high cell is Roombots D2 (over-centre lock principle). CONRO and PolyBot D2 dropped to moderate.
- **G6:** the retention review **fails**. The roll-in channel is cut on the mirror-image arc. A peg on the common axis enters at B's opposite bottom vertex and travels the lower arc about the pivot vertex. The declared slots, from the mid-height vertices over the top, are never on that path. The same error is in v2 (its review missed it).
- **Retention mechanism:** the keeper four-bar, the tension path and the stops are reproduced by the reviewer and supported on paper.

# Gate 1 paper-gate run 4

- Report: `run4-e5c6521-ReleaseSafe.json` (code revision `e5c6521`, `working_tree_dirty: false`, ReleaseSafe).
- Criteria: unchanged `gate1-v1`, sha256 `ffe135329340…ddbf`.
- Candidates: cand-a **v4** (Q70). v3 is preserved as `declaration-v3.json`. cand-b and cand-c are unchanged.
- Order: candidate `b03ffbd` → reviews `e5c6521` → this evaluation.
- Label: **exploratory**.

| Candidate | Overall | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cand-a v4 | **unresolved** | pass | pass | pass | pass | pass | unresolved | pass | pass |
| cand-b v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |
| cand-c v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |

**Survivors: none.**

cand-a v4 values:
- **G1:** D 58.181 mm, margin 1.819 mm.
- **G2:** 2775 pairs tested, no interference.
- **G4:** 41.741 g. Peak 4807 mW against a 19 425 mW limit.
- **G5:** supported at evaluator roll 180°, which is a physical relative roll of 0 under the shortest-arc mating convention (Q70 §3).
- **G7, G8:** pass. The single high is Roombots D2.
- **G6:** the retention review is **unresolved**, not fail.
  - **Corrected and reproduced:** the roll-in kinematics are correct, and the four-bar, torsion and release figures were reproduced by the reviewer.
  - **Unsupported:** class f is applied to a pivot, stops and crank axis that sit in PA12; at ±0.3 mm the stroke falls to 4.41 mm against 4.6 mm needed.
  - **Unsupported:** closure depends on a 0.05 mm vertical stack that ignores the SLS height tolerance of both units.
  - **Unsupported:** the windows are stated at the slot, not at the jaw.
  - **Unsupported:** the flat thrust washer allows only about 3° of yaw under tension.

# Gate 1 paper-gate run 5

- Report: `run5-93b3aa3-ReleaseSafe.json` (clean tree `93b3aa3`, ReleaseSafe).
- Criteria: unchanged `gate1-v1`, sha256 `ffe135329340…ddbf`.
- Candidates: cand-a **v5** (Q72). v4 is preserved as `declaration-v4.json`. cand-b and cand-c are unchanged.
- Order: candidate `f13f8b8` → reviews `93b3aa3` → this evaluation.
- Label: **exploratory**.

| Candidate | Overall | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cand-a v5 | **fail** | pass | pass | pass | pass | pass | **fail** | pass | pass |
| cand-b v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |
| cand-c v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |

**Survivors: none.**

cand-a v5 values:
- **G1:** D 58.181 mm.
- **G2:** 2926 pairs tested, no interference.
- **G4:** 42.905 g. Peak 4807 mW against a 19 425 mW limit.
- **G7, G8:** pass, with the single high Roombots D2.
- **G6:** the retention review **fails**.
  - **Torsion has no carrier:** once the vertical free play exceeds 0.62 mm (43% of the declared 0.05–1.05 mm), the declared torsion load is carried by nothing.
  - **Jaw window too small:** the open-jaw window at the class-f minimum stroke is 0.087 mm (the dossier said 0.104), below the declared ±0.35 mm stack.
  - **What still holds:** tension retention, the machined frame, the four-bar margins and the cylindrical thrust are supported.

# Gate 1 paper-gate run 6

- Report: `run6-efe5163-ReleaseSafe.json` (clean tree `efe5163`, ReleaseSafe, Zig 0.17.0).
- Criteria: unchanged `gate1-v1`, sha256 `ffe135329340…ddbf`.
- Candidates: new **cand-d v1** (Family B, Q85). cand-a v5, cand-b v1 and cand-c v1 are unchanged.
- Order: Q85 `de5855c` → candidate `0625127` → reviews `efe5163` → this evaluation.
- Label: **exploratory**.

| Candidate | Overall | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cand-a v5 | **fail** | pass | pass | pass | pass | pass | **fail** | pass | pass |
| cand-b v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |
| cand-c v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |
| cand-d v1 | **unresolved** | pass | pass | pass | pass | pass | unresolved | pass | pass |

**Survivors: none.**

cand-d v1 values:
- **G1:** D 58.862 mm.
- **G2:** 496 pairs tested, no interference.
- **G4:** 30.247 g. Peak 3937 mW against a 19 425 mW limit. Endurance 1749 s, reported only.
- **G5:** a three-unit chain is supported at roll 0°.
- **G7, G8:** pass. No high cell, 15 moderate cells, both exclusions not present.
- **G6:** the retention review is **unresolved**.
  - **What holds:** the self-locking lock stage, its friction margins (2.86 dry, 1.91 oiled), the tension carrier, and the lateral and roll windows. The reviewer reproduced all of them.
  - **Mount not buildable:** the cartridge is held by M1.6 screws in a 0.8 mm lip.
  - **Torsion no-slip:** holds at one corner only. It depends on motor-constant, face-friction and r_eff assumptions, and on load combinations.
  - **Missing parts:** no sleeve rear retainer and no open hard stop.
  - **Release:** the 1.30 margin assumes 3.6 V at the motor.
  - **Alignment:** joint-angle error and tilt are not in the alignment stack.
  - **Citation error:** the "bronze on steel dry 0.35" value is not on the cited page. The lead confirmed this from the raw page.

# Gate 1 paper-gate run 7

- Report: `run7-40c4860-ReleaseSafe.json` (clean tree `40c4860`, ReleaseSafe).
- Criteria: unchanged `gate1-v1`, sha256 `ffe135329340…ddbf`.
- Candidates: cand-d **v2** (Q87). v1 is preserved as `declaration-v1.json`. Others are unchanged.
- Order: Q87 `e4ec1cb` → candidate `f10f85c` → reviews `40c4860` → this evaluation.
- Label: **exploratory**.

| Candidate | Overall | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cand-a v5 | **fail** | pass | pass | pass | pass | pass | **fail** | pass | pass |
| cand-b v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |
| cand-c v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |
| cand-d v2 | **unresolved** | pass | pass | pass | pass | pass | unresolved | pass | pass |

**Survivors: none.**

cand-d v2 values:
- **G1:** D 58.862 mm.
- **G2:** 595 pairs, no interference.
- **G4:** 31.109 g, peak 3937 mW.
- **G7, G8:** pass. No high cell, 20 moderate cells.
- **G6:** the retention review is **unresolved**.
  - **Closed:** v1 items 3 and 5–9.
  - **Ears not joined:** the declared geometry does not join the mounting ears to the housing.
  - **Mount lever:** the in-plane bending lever at the mount is wrong.
  - **Phase tolerance:** the tooth-to-slot phase tolerance is not derived.
  - **Preload:** F_p has no lower bound.
  - **Minor:** the PTFE notch, the Hirth area lost to the slots, and the pilot sequence margin.

# Gate 1 paper-gate run 8

- Report: `run8-d03f7c3-ReleaseSafe.json` (clean tree `d03f7c3`, ReleaseSafe).
- Criteria: unchanged `gate1-v1`, sha256 `ffe135329340…ddbf`.
- Candidates: cand-d **v3** (Q89). v2 is preserved as `declaration-v2.json`. Others are unchanged.
- Order: Q89 `766191b` → candidate `095545c` → reviews `d03f7c3` → this evaluation.
- Label: **exploratory**.

| Candidate | Overall | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cand-a v5 | **fail** | pass | pass | pass | pass | pass | **fail** | pass | pass |
| cand-b v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |
| cand-c v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |
| cand-d v3 | **unresolved** | pass | pass | pass | pass | pass | unresolved | pass | pass |

**Survivors: none.**

cand-d v3 values:
- **G1:** D 58.862 mm.
- **G2:** 630 pairs, no interference.
- **G4:** 31.103 g.
- **G7, G8:** pass. No high cell, 21 moderate cells; the reviewer read Belke and Paik in full.
- **G6:** the retention review is **unresolved**, with no contradiction.
  - **What holds:** the friction-wedge retention is accepted, and the head mount reproduces.
  - **Tail stud mount:** it threads into PA12 and is not sized.
  - **Plate joints:** the plate-to-shell joints are not located.
  - **Slot lash:** stated at the wrong radius. The seated clearance is about 0.65°, not 1.39°.
  - **Tooth meshing:** not shown at the lower-bound motor torque.
  - **Reference planes:** not declared.

# Gate 1 paper-gate run 9

- Report: `run9-dbb2dc4-ReleaseSafe.json` (clean tree `dbb2dc4`, ReleaseSafe).
- Criteria: unchanged `gate1-v1`, sha256 `ffe135329340…ddbf`.
- Candidates: cand-d **v4** (Q91). v3 is preserved as `declaration-v3.json`. Others are unchanged.
- Order: Q91 `6642f0a` → candidate `42031d1` → reviews `dbb2dc4` → this evaluation.
- Label: **exploratory**.

| Candidate | Overall | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cand-a v5 | **fail** | pass | pass | pass | pass | pass | **fail** | pass | pass |
| cand-b v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |
| cand-c v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |
| cand-d v4 | **unresolved** | pass | pass | pass | pass | pass | unresolved | pass | pass |

**Survivors: none.**

cand-d v4 values:
- **G1:** D 58.862 mm.
- **G2:** 741 pairs, no interference.
- **G4:** 31.222 g.
- **G7, G8:** pass. No high cell, 21 moderate cells.
- **G6:** the retention review is **unresolved**, with no contradiction.
  - **What holds:** the fully seated joint carries every declared load, and the v3 items are closed.
  - **Partial seat:** the fallback covers pitch only. Roll and yaw residuals at the lower-bound motor torque can take the seat out of the lock stage.
  - **Undeclared parts:** no coupler motor mount, and no cell-voltage sense.
  - **Hinge ear:** it crosses the inner wall without a declared notch.
  - **Errors:** the plate model, the pilot margin at the crest plane, the assembly sequence, and an unverifiable PA 2200 source.

# Gate 1 paper-gate run 10

- Report: [run10-cac007e-ReleaseSafe.json](run10-cac007e-ReleaseSafe.json), clean tree `cac007e`, ReleaseSafe, pinned Zig 0.17.0. Label: **exploratory**.
- Criteria: unchanged `gate1-v1`, sha256 `ffe135329340…ddbf`. Q93 `eeead8f` → candidate `f8c1c99` → independent reviews `cac007e` → this evaluation. [Disposition: Q94](../../../docs/decisions/Q094-gate1-run10-disposition.md).

| Candidate | Overall | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cand-a v5 | **fail** | pass | pass | pass | pass | pass | **fail** | pass | pass |
| cand-b v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |
| cand-c v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |
| cand-d v5 | **fail** | pass | pass | pass | pass | pass | **fail** | pass | pass |

**Survivors: none.** cand-d measures 59.133 mm; its 1,081 box pairs have no interference. Mass 31.181 g; 3,939 mW peak versus 19,425 mW available. The G6 failure is a physical contradiction: the 4.10 mm collar bore cannot fit the 7.00 mm housing tube. Adverse-pose seating, release under fixed loads and the gearhead bond also remain open. Q61 records one non-fictional high (Beckhoff, D2), no fictional highs, and neither exclusion.

# Gate 1 paper-gate run 11

- Report: [run11-2b8ea96-ReleaseSafe.json](run11-2b8ea96-ReleaseSafe.json), clean tree `2b8ea96`, ReleaseSafe, pinned Zig 0.17.0. Label: **exploratory**.
- Unchanged `gate1-v1` SHA-256 `ffe135329340…ddbf`. Q95/Q96 → frozen candidate `bf5af8a` → independent reviews `2b8ea96` → this evaluation. [Disposition: Q97](../../../docs/decisions/Q097-gate1-run11-disposition.md).

| Candidate | Overall | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cand-a v5 | **fail** | pass | pass | pass | pass | pass | **fail** | pass | pass |
| cand-b v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |
| cand-c v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |
| cand-d v6 | **fail** | pass | pass | pass | pass | pass | **fail** | pass | pass |

**Survivors: none.** The 59.357 mm, 45.541 g candidate fits the paper envelope. A physically assembled rear support and nominal two-contact release do not establish release from a partial lock. Its one-lug dry/mixed torque screens are 86.19/99.13 N·mm versus 49.03 rated. The declaration disclaims bounded independent release and the independent retention review fails. The independent Q61 review passes despite three non-fictional coupler-concept highs on three different references; no F1/F2 high and neither family exclusion.


# Gate 1 paper-gate run 12

- Report: [run12-a0833e3-ReleaseSafe.json](run12-a0833e3-ReleaseSafe.json), clean tree `a0833e3`, ReleaseSafe, pinned Zig 0.17.0. Label: **exploratory**.
- Unchanged `gate1-v1` SHA-256 `ffe135329340…ddbf`. Q99 → frozen candidate `a82f52c` → fresh independent reviews `a0833e3` → this evaluation. [Disposition: Q100](../../../docs/decisions/Q100-gate1-run12-disposition.md).

| Candidate | Overall | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cand-a v5 | **fail** | pass | pass | pass | pass | pass | **fail** | pass | pass |
| cand-b v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |
| cand-c v1 | **fail** | pass | pass | unresolved | pass | **fail** | unresolved | unresolved | unresolved |
| cand-d v7 | **fail** | pass | pass | pass | pass | pass | **fail** | pass | pass |

**Survivors: none.** Cand-d v7: D 57.868 mm; 2,145 box pairs clear, mass 46.534 g; peak 9,635 mW against 26,640 mW source. The head's adverse ejection screen gives 1.20 N against 2.45 N required before internal drag at the 50 g design load. The declaration disclaims bounded independent release. The independent Q61 review passes, including its explicit comparison to CONRO's eject sequence and industrial tool changers; zero fictional highs and neither exclusion.

# Gate 1 paper-gate run 13

- Report: [run13-e6bbdb9-ReleaseSafe.json](run13-e6bbdb9-ReleaseSafe.json), clean tree `e6bbdb9`, ReleaseSafe, pinned Zig 0.17.0. Label: **exploratory**.
- Unchanged `gate1-v1` SHA-256 `ffe135329340…ddbf`. Q101 → frozen candidate `e4e1357` → fresh independent reviews `e6bbdb9` → this evaluation. [Disposition: Q102](../../../docs/decisions/Q102-gate1-run13-disposition.md).

| Candidate | Overall | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cand-d v8 | **fail** | pass | pass | pass | pass | pass | **fail** | pass | pass |

**Survivors: none.** Cand-d v8: D 59.527 mm; 171 box pairs clear; mass 137.569 g; peak 14,250 mW against 26,640 mW source (1.87× margin); independent Q61/Q62 originality review passes (0 F1/F2 highs, both exclusions not_present). Independent G6 retention review (`retention-review-v8-r1.md`) fails on five concrete physical items: (1) Take 93/94 deadbolt lug misses the rotary catch axially by ≥7.547 mm and its -0.90 mm backward pre-stroke hits the bronze bush after 0.090 mm; (2) Take 95/96 ballistic 6D escape implies unphysical screw speed (~719k RPM) rather than quasistatic tabletop release; (3) actual guest pin taper (8.53°) is self-resisting at μ=0.23; (4) Takes 96–97 drive reductions (2× sleeve, 15:1 selector, 10:1 ejector) were algebraically scaled rather than packaged in 3D; and (5) Variant A mortise pressure (299.22 MPa) exceeds mating bronze yield (Variant B 97.48 MPa stays below).
| Run 14 | `c2682a5` | `ReleaseSafe` | `cand-d` v9 (`61a6928fc22a`) | **pass (G1–G8)** | [run14-c2682a5-ReleaseSafe.json](run14-c2682a5-ReleaseSafe.json) |
