# Take 94 — steel barrel insert and parked release catch

**Result: exploratory.** The widened insert fits and clears a **2× yield comparison in three prescribed-load meshes**, not an installed strength test. **Reject the proposed crosshead deadbolt as a power-off lock:** its flank never meets the catch and its release stroke intersects fixed stock. The frozen design is not ready for a Gate.

Independent Graft `keyed-saddle`, based strictly on Take 92 (`5faafd56b0176612f2e0dc335721aa0ad7729531`). The Take 93 mortise and detent definitions are copied under `upstream93/` from `093c12338471cd4f34cd403cd2e4ec212795392f`. They are reference comparisons, not findings from this installed model. This archive is **not** the previously archived Take 94 (`e2a38ee`); it neither changes that history nor supersedes an owner decision. No commit, push, PR, Gate, acceptance run or candidate promotion.

## Front joint: where the load goes

The master applies 32.53 N radially outward and 14.81 N tangentially at x = −10.21, r = 3.64 mm. The latter produces 89.75 N·mm about the r = 9.70 mm land. The equilibrium equations use the force at the rod line: adding the same moment again would double count it.

| Geometry or test | Result | Interpretation |
|---|---:|---|
| Take 93 flat heads, corners vs R10.90 outer stock | A: 0.0670 mm; B: 0.0335 mm radial wall | A 0.35 mm centerline depth is not a 0.35 mm wall at a flat corner. B also contains a sleeve vertex by 0.346 mm and a cage vertex by 0.0325 mm in legal test poses. |
| Packaged variant | Head widens from x±0.60 near r = 9.60 to x±1.10 near the OD; 5.00 mm maximum nominal width, clipped to R10.55 | Curved head retains ≥0.34981 mm polygon-normal wall. Local sleeve pocket spans its full relative travel. Station/sleeve, station/cage and station/draw-driver lower gaps: 0.0500, 0.1300 and 0.0179 mm. |
| Steel/bronze mortise pressure, finest LP | 17.58 MPa necessary; 18.68 MPa realizable with prescribed uniform patches | These bracket a static allocation for one wrench, **not** the installed pressure field or von Mises stress. Take 93’s flat-head A/B bounds were 110.10/35.57 MPa. |
| Steel→aluminum interface | 8.94 MPa uniform patch solution over 36 active patches | Four broad rectangular tenons at 45°, 135°, 225°, 315°, backed by actual 7075 channel walls. No pressure credited to a nonexistent outer concentric shell. The upstream 0.488 MPa scalar average cannot establish a moment reaction. |
| H1025 linear tetrahedra | 369.53 / 306.56 / 337.55 MPa | Provisional 1000 MPa yield divided by worst sampled stress = **2.706×**. |
| 7075-T6 linear tetrahedra | 47.58 / 44.32 / 55.52 MPa | Provisional 503 MPa yield divided by worst sampled stress = **9.059×**. |

The H1025 rear ring replaces actual barrel stock at x=[−16.10,−8.50], r=[9.70,10.90] mm. Four integral fingers extend to x=−5.30, with nominal 0.58 × 3.84 mm sections clipped to the barrel. Four relieved axial draw-screw envelopes retain the axial assembly concept. Their preload, thread strength and tool engagement were **not** assumed to carry the transverse proof load. Bronze master, steel insert and aluminum shoulder remain distinct materials.

A narrow-finger control reached **695.57 MPa steel (1.44×)** at the finest tested mesh. Broadening the fingers removed that particular over-threshold result; it did not produce a convergence bound. The final meshes have 12,276/23,751/40,439 steel and 15,117/26,119/43,803 aluminum tetrahedra. Steel uses balanced prescribed tractions and six rigid-mode constraints; the receiver uses an ideal clamp at three mounting bands. Real clearances, edge pressure, dry/reversed loads on all guides, fastener restraint, impact, material certification and fatigue remain outstanding. The isolated front witness is not a mass-scaled maximum. **Next structural test:** coupled unilateral contact in the actual restrained assembly, with measured fit, edge radii and both load senses.

## Power loss: the flank has nothing to bear on

The stipulated 0.80 × 1.00 × 1.20 mm zero-slope lug cannot be credited from its force diagram alone. A trial at body radius 9.50 mm through 72 clock positions found interference at every sampled clock. A relocated lug with a finite connection to the parked crosshead is included in the mass and whole-stock ledgers. It is **not** at the remote catch pivot: its nearest x is still **7.547 mm** from the dog at every catch angle. At the latched pose actual 3D separation is 15.955 mm. Neither 0.30° lost motion nor the Take 93 proof-torque result applies across that gap.

- With the lug parked, the selector has no stop from the lug at the **121°** start of pilot withdrawal. With the spacer still captured at the tested datum, first pilot/pill contact is **125.740°**. Further forced penetration is not reachable.
- The catch is an independent coordinate. With the guard free, dog rotation, keeper lift and spacer withdrawal admit a both-clear path without crosshead movement. This is a kinematic counterexample to a positive block, **not** a prediction of spontaneous motion, elapsed time or final coast angle.
- Retraction by −0.90 mm is not a legal cure. Crosshead/bush interference starts at about −0.090 mm and reaches **3.756 mm³**. At −0.90 mm the crosshead also overlaps a yaw knuckle by **0.339 mm³**, and the ejector overlaps each pilot web by **0.138 mm³**. One PARK, zero-yaw witness suffices to reject that commanded path.
- A separate diagnostic wheel and Ø0.172 mm pin directly at the dog do produce finite blocking contact at **2.498°**, but the 0.32 mm lever implies 234 N and about **10.09 GPa** nominal single shear at 75 N·mm. No actuator or captive pin carrier was installed. This alternative is neither in the mass ledger nor a replacement safety claim.

No spring-closed latch, magnet or SMA was introduced. **Next power-off test:** install a catch-end lock with an adequate physical moment arm and its own positively retained release coordinate. First show actual flank overlap and a clear deliberate extraction path for the entire assembly; then test both release directions, power-cut coast and shock, independently of selector commands.

## Package and service

| Check | Result (nominal unless noted) |
|---|---|
| Covered sphere | Ø59.989588 mm upper, Ø59.868 mm simultaneous lower; only 0.010412 mm diameter reserve, not an as-built allowance. |
| 50 rigid cage corridors | 50/50 pass with the inherited motion/error budgets. Least remaining 0.00002206 mm, not loaded alignment. |
| Retained minimum gaps | Stop cam/sector 0.500000; draw yoke/shell 0.194516; bridge/case 0.444467; own flange/screw 0.350000; crosshead/yaw shaft 1.940000; audited nonworking drive supports ≥0.060000 mm. |
| Primary/flange | 0.057408 mm, no common volume at q=−0.360 mm; not evidence of seating/preload. |
| Lids and assembled M18 | Both 12 mm lid pulls clear apart from seating. In the assembled-stock service sequence, the cartridge moves 36 mm; M18 final axial exit gap 13.72 mm, nut/skirt gap 3.38 mm after 12 turns. Puller, extraction-group members and fixed obstructions included. Not proof of threaded assembly force, clamp or tool life. |
| Sensors and guides | Four reserved heads with 0.200 mm axial gap and clear zero-pose probe volumes. Primary/pilot near/far gaps about 0.0801/0.0800 mm; 14 mm guide span retained. Not a force measurement or sensor calibration. |
| Mass | 134.618513 → **137.698961 g (+3.080448 g)**. The notched steel insert adds 4.685089 g; displaced barrel subtracts 1.739874 g, net **+2.945216 g** vs +2.945184 g ideal continuous ring. Four screws +0.097081, bronze master +0.039176, bolt and crosshead net +0.007346, sleeve relief −0.008372 g. Trial density and catalog ledger, not a measured mass limit. |
| Static support and drive | Remaining projected support margin 3.26656 mm on level feet. Two 98 N bearings still fit. Fixed-input comparisons give 15.290 N·mm at 35 N and 23.205 N·mm at 53.482 N. **Do not carry these forward as a whole-Kin drive margin.** With ledger weight in the inherited single-pilot/single-ring level force-box bound, screw thrust ≤67.51 N gives torque upper screens 29.21/28.89 N·mm vs 23.96. This loses a certificate, not proof of a stall or universal torque requirement. |

## Collision coverage

**383 modeled parts** (Take 92: 377). The insert, four screws and lug increase both the unordered internal pair count and the ordered registered two-Kin count.

- **Internal: 73,153 pairs.** 70,157 axis-bound separated, 2,365 finite-envelope separated; 631 contact/unresolved referrals. The moving narrow ledger proves 248 strict gaps, leaves 26 unseparated in independent motion space, and names 29 working or phase-constrained pairs. Rigid construction interfaces are accounted for separately. Power-off/pre-stroke counterexamples above are not nominal operating paths. **No whole-Kin zero-collision proof.**
- **Registered alignment: 146,689 ordered pairs.** 201 survive broad phase: 151 further bounded, 46 interface rows (seven intentional contacts, maximum checked overlap 0), four exterior referrals closed by the yaw study. **No unintended registered collision found.** Arbitrary off-axis approach, elastic deflections and out-of-sequence travel are not included.

## Reproduce and inspect

On Linux with Python 3.10, g++, `taskset` and `sha256sum`, install the pinned Python packages and run in the extracted directory:

```sh
python3 -m venv .venv && . .venv/bin/activate
python -m pip install -r requirements84.txt
bash replay94.sh
sha256sum -c SHA256SUMS
```

Alternatively use `bash check-clean94.sh` with the packages already available; it removes all declared generated outputs in a temporary copy, runs the wrapper and checks hashes. `manifest94.json` enumerates the generated files and their independent clean hashes. The local geometry model, signed drive calculations, tetrahedral/pressure scripts and failed controls are included. `upstream91/`, `upstream93/`, `take92-reference/` and the historic inputs are frozen comparison material, not newly generated Take 94 results. To repeat the narrow-tenon sensitivity, use a separate copy of the study, replace the three root scripts by their versions in `control94/`, and run the joint and elastic scripts single-threaded there. Do not mix those outputs with the frozen broad-tenon replay.

**Clean replay:** all 39 generated JSON files were absent at startup, regenerated by the wrapper, and matched the other frozen result set byte for byte. The checksum list covers 153 archive files, excluding itself.
