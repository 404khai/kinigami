# Kinigami Graft report

## Take 1 — independent v5 retention review

| Field | Record |
|---|---|
| Graft | `retention-v5`, 404khai/kinigami, no worktrees |
| Base | `2ac0a54d6615d915bd22aa85538355b3e237187a` |
| Date / reviewer | 2026-11-20, Devin session 6cb7e8cd7acb4fd9b77647e4006f0b41 (no cand-d authorship) |
| Assignment | Paper review of G6 under Gate 1 protocol §8; no official run or candidate changes |
| Only Graft delta | `candidates/cand-d/retention-review-v5-r1.md` (untracked by design) |
| Verdict | **fail**. The 4.10 mm bore of the ejection collar cannot fit the declared 7.00 mm tube. Neither a mounting land nor another axial support is defined. |
| Open independently of the fail | Adverse-pose seating through the cam transition, tilted-ring seat depth, motor variation under fixed external release load, and applicability of the gearhead-bond data. |
| Final state | Review complete; clean tracked declaration, criteria and scripts. Nothing committed, pushed, integrated or proposed as a PR. No official evaluation. |

### Setup and checks

Commands below use the release binary's directory on PATH. The report, source downloads, source-text regeneration and independent Python arithmetic stayed outside the Graft.

```sh
# From the Root checkout at the stated commit
tools/zig-toolchain.sh
# GitHub release: 404khai/graft v0.2.0, verified local Linux x86_64 archive
# From the archive download directory:
sha256sum -c graft-0.2.0-x86_64-unknown-linux-gnu.tar.gz.sha256
gh attestation verify graft-0.2.0-x86_64-unknown-linux-gnu.tar.gz --repo 404khai/graft

# From the Root
graft init
graft new retention-v5 --from 2ac0a54 --clone-ignored .toolchain
cd "$(graft path retention-v5)"
git rev-parse HEAD
sha256sum candidates/cand-d/declaration.json criteria/gates/gate1-v1.json
p=candidates/cand-d/scripts
# Run the text generator on a scratch copy (it writes beside itself).
python3 ~/Documents/retention-sources/textgen/declaration_text.py
cmp ~/Documents/retention-sources/textgen/declaration_text.json "$p/declaration_text.json"
python3 "$p/gen_declaration.py"     # no --write
python3 "$p/coupler.py"
python3 "$p/joint.py"
python3 ~/Documents/retention-sources/rc.py candidates/cand-d/declaration.json
git diff --exit-code
git status --short --untracked-files=all
```

Pinned Zig 0.17.0; Graft archive SHA-256 `d8450bb807db14cdb8e2b0ad925f78c143c84accf4605a4d17526004cfcc7c86`, with release provenance verified. The binary warned about weak GLIBC_2.39 but both Graft operations succeeded. ext4 lacked reflinks: Graft used copies for the 294 base files and 19,507 toolchain files. No fallback to worktrees.

Declaration SHA-256 `c6baa8dcfbd3de4c5c3ed06fbb9b9d7dfcb1a8cd90738b737816a05736b8897d`; criteria SHA-256 `ffe135329340ca7d3f630a1f14c0dd91616d8ab91e64f0985585eeabb532ddbf`. Scratch text regeneration matched. Generator indicated no box interference across 1,081 pairs; the coupler and joint scripts completed. These are author checks, not an official gate verdict. The review distinguishes reproduced calculations from assumptions and the release fit contradiction.

Raw source checks used HTTP downloads and text extraction/grep; Python pypdf substituted for unavailable pdftotext. Original 3M PDF returned 403; an alternate copy of the manufacturer's TF 1620 sheet confirmed its specific gravity. KHK's web table provided the gear-efficiency range when PDF extraction was incomplete. No further review work is pending in this Graft.


## Take 2 — originality-v5

**Purpose:** independent Gate 1 paper review of cand-d version 5 (G7/G8), 2026-11-20. Reviewer session a03633b0b82544c8a07ac3abf0a68c19. Single reviewer graft; no worktrees or candidate changes. This is a separate take for the lead to combine, not a repository file.

| Field | Record |
|---|---|
| Base | `2ac0a54d6615d915bd22aa85538355b3e237187a` in 404khai/kinigami |
| Graft | `originality-v5`; new from the base, with the ignored verified Zig toolchain copied |
| CLI | [Graft v0.2.0 Linux x86_64 GNU release](https://github.com/404khai/graft/releases/tag/v0.2.0). Compared archive SHA-256 against the release checksum: `d8450bb807db14cdb8e2b0ad925f78c143c84accf4605a4d17526004cfcc7c86`. No independent attestation verification claimed. |
| Root vs graft | Both HEADs equal the base. Root clean; only untracked file in graft: `candidates/cand-d/originality-review-gate1-v5-r1.md`. No commit, push, integration or PR. |
| Result | Q61 paper **pass**, 91 references/rows, 455 dimension assessments, 54 moderate, one high (Beckhoff D2), zero F1/F2 high. Exclusions absent. No G6 finding or official run. |
| Declaration SHA-256 | `c6baa8dcfbd3de4c5c3ed06fbb9b9d7dfcb1a8cd90738b737816a05736b8897d` (unchanged) |
| Review file SHA-256 | `6a4b62490a40fea3cdf0d0c9c21c02e8f57b89d141e26d96df86a703d3c317fd` |

**Commands** (locations simplified; release binary directory on PATH for the Graft calls):

```sh
# In the release download directory
sha256sum -c graft-0.2.0-x86_64-unknown-linux-gnu.tar.gz.sha256
graft --version

# In the existing kinigami checkout
tools/zig-toolchain.sh
git rev-parse HEAD
graft init
graft new originality-v5 --from 2ac0a54 --clone-ignored .toolchain
graft ls
cd "$(graft path originality-v5)"
git rev-parse HEAD
sha256sum candidates/cand-d/declaration.json
cd candidates/cand-d/scripts
python -B coupler.py
python -B joint.py
python -B gen_declaration.py              # diagnostics only; no --write
```

**Review and verification.** Compared declaration/dossier, v4 records, decisions, registered criteria/protocol/corpus and primary reference material. The three diagnostic scripts completed; they locate features, not an official evaluation. Constructed the Q61 record from reviewer notes stored outside the graft. Audited five reasoned and linked cells per row, coverage of every fixed ID, high-cell counts and the unique evaluator keys against the declaration hash/author/version; checked `git status --porcelain` separately in the root and graft.

**Problems:** the release CLI printed a missing weak GLIBC_2.39 version warning but completed init, new, path and list. No toolchain change or build workaround needed. Several publisher downloads failed or timed out; used author-hosted copies, dissertations, DFKI’s live host, indexed primary passages, and the TYCOON authors’ supplemental footage as detailed in the review. No claim of fresh full-text reading for all non-close corpus entries. Official clean-tree evaluation and any landing are for the lead, not this reviewer.

## Take 3 — v6 servo packaging

Assigned to session 25f599250d1141f7a2e9cdd1666469fb, separate `pkg-v6` graft from Q95 (`b8f389b`). Scope: servo/cell/converter layout, geometry generator, mount and fasteners. This assignment is not yet a verified result.

Generator returned. The lead incorporated it in the Take 5 graft and added the new cartridge geometry and captive 304 base nuts. On the resulting **work-in-progress** input, the registered evaluator in scratch reported 58.920 mm, no overlap in 1540 pairs, 40.244 g and 7184 / 26640 mW; G1–G5 passed. This was not an official run or a G6 review.

## Take 4 — v6 cam, preload and release calculation

Assigned to session 709fe37ba624478793647aa3272fb91b, separate `mech-v6` graft from the same Q95. Scope: seating, passive retention, bounded release, spring and load cases. This assignment is not yet a verified result.

## Take 5 — v6 thrust support and drive interface

Lead session f83105eb20a94fb3b9ce36f2d6260868: `graft init`, `graft new rear-thrust-v6 --from b8f389b --clone-ignored .toolchain`, `graft ls`, `graft path rear-thrust-v6`. CLI 0.2.0; ext4 copied instead of reflinking (480.4 MiB), and the weak GLIBC_2.39 warning did not prevent creation. The exact v5 declaration was archived from Git. No worktrees or squash integration. Design in progress; no v6 judgement.

## Take 6 — compare rated servo alternatives, before candidate freeze

Reuse the separate Take 3 packaging graft for a source/dimensional study,
not a new candidate or official run. Compare FEETECH SCS0037/SCS0043
manufacturer ratings and drawings against the revised bearing loads and
actual package. Do not credit a market listing or a stall value as a
moving torque. No new servo implementation before the revision decision.

Take 6 outcome: both alternative drives are rated 49.03 N·mm at 4.8 V. SCS0043 is deeper with no advantage at that rail. After Q96 the packaging graft placed the SCS0037 into a lowered-axis steel cassette; the lead combined its generator with the Take 4 contact analysis and Take 5 H900 cross-dowel cartridge. The final scratch input is 59.357 mm / 45.541 g. Correcting the tool-port projection and preserving all one-sided service loads gives 86.19 dry / 99.13 mixed N·mm breakaway. There is no supported bounded independent release in v6. The 176.5 N·mm catalogue stall point is a **fault diagnostic only**.

## Takes 7 and 8 — frozen v6 reviews

Independent retention and originality sessions will inspect immutable v6 in separate Grafts. They do not author candidate files and receive no requested verdict. The next official result must be from a clean tree after both review records have been committed.

Take 6 source appendix: [package study](docs/studies/cand-d-v6-package.md), including cropped-case limits, diagonal flange screws, side braces, regulator overhead and bench access. The 44.783 g trial included an 8.2 g placeholder. Only the integrated dossier's 45.541 g is the v6 Gate 1 input. After candidate freeze, the independent code review found that the clipped motor envelope was not centred on its bearing axis. The sweep now uses the sector orientation; a 4 μm witness at (0.039,7.999) in the omitted sliver is correctly detected. Frozen declaration bytes unchanged.

## Take 7 — independent v6 G6 retention and pre-alignment review

| Field | Record |
|---|---|
| Graft and base | Fresh `retention-v6` from `bf5af8ab2082fd6ef4c7a77e1753b78c32c42ecf`; target branch `feat/cand-d-coupler-first` |
| Reviewer | 2026-11-20, Devin 6cb7e8cd7acb4fd9b77647e4006f0b41; independent of all three v6 design sessions |
| Scope and only Graft delta | `candidates/cand-d/retention-review-v6-r1.md`, SHA-256 `44982f7fc1211042aae12084758578b9b7f6d20a8b394c230704f7babac73c2f`; external report and scratch calculations are not candidate changes |
| Input integrity | Declaration SHA-256 `620b7fafc2ec1cf4c9ebb4708eeee6e22578eed0ba4190df9c3ab6d9262c944b`; criteria `ffe135329340ca7d3f630a1f14c0dd91616d8ab91e64f0985585eeabb532ddbf` |
| Review | **Fail, exploratory.** The new cross-pinned collar fits on paper. The head's rated torque is 49.03 N·mm; one-lug dry and mixed-friction estimates are 86.19 and 99.13. On steep ejection the guide-drag feedback exceeds one. The explicit false release bound contradicts §8 check 2. This does not prove every physical unit jams. |
| Other limits | Worst combined roll/pitch/yaw draw budget −6.25 N; nominal line contact 384 MPa vs 369 MPa provisional onset. No evidence of physical damage, autonomous capture, or full correction. |
| Closeout | Complete; no pending reviewer action. Tracked files unchanged. No worktree, integration, commit, push, PR, candidate implementation changes or official gate run. |

### Commands and evidence

From the existing registered Kinigami Root (`graft init` was already completed in Take 1):
```sh
git fetch origin feat/cand-d-coupler-first
git rev-parse FETCH_HEAD
tools/zig-toolchain.sh
graft new retention-v6 --from bf5af8a --clone-ignored .toolchain
cd "$(graft path retention-v6)"
git rev-parse HEAD
tools/zig version                   # 0.17.0 from the cloned pinned toolchain
sha256sum candidates/cand-d/declaration.json criteria/gates/gate1-v1.json
p=candidates/cand-d/scripts
a=~/Documents/retention-audit-v6
# Text generator writes beside itself, so run its copy outside the Graft.
python3 "$a/declaration_text.py"
cmp "$a/declaration_text.json" "$p/declaration_text.json"
python3 "$p/gen_declaration.py"     # read-only; never --write
python3 "$p/joint.py"
python3 "$p/rear_drive.py"
python3 "$p/coupler.py"
python3 "$p/coupler.py" --q96-only
python3 "$a/recompute.py" candidates/cand-d/declaration.json
git diff --exit-code
git status --short --untracked-files=all
```

Used the same verified Graft v0.2.0 binary as Take 1. The weak GLIBC_2.39 warning did not prevent creation; ext4 lacks reflinks so Graft used its copy backend, including the pinned compiler. Both FETCH_HEAD and Graft HEAD matched the required commit. Reviewer scratch stayed outside the Graft; the two incidental Python bytecode files created by importing modules were moved there as well. The only status entry is the requested untracked review. The frozen prose regeneration matched, the scripts completed, and the generator reported 2,145 clear pairs. This is not a repeat of the gate evaluator.

For independent arithmetic, the scratch calculation reads declaration masses and box centres and imports no candidate modules. It rebuilt shallow/steep slopes, clock/seat and collar tolerance sums, pin bending/shear, fixed loads, single-lug breakaway and journal/guide feedback. For raw sources, used HTTP responses, PDF text extraction (pypdf), parsed HTML and the original FEETECH p6 figure. FEETECH and Gibbs retries succeeded: SCS0037 PDF SHA-256 `eb8cae5967c52740afd33b7f196d70d4bff2481a43ad279f2d5375098c22e822`. Fresh leadscrew/IT and Vishay requests returned 403; prior raw copies were available. Material/servo values were checked separately from their applicability to the assembly. The frozen candidate and the registered criteria were not changed to produce the result.

Take numbering is the dispatcher's merged sequence. This reviewer supplied Takes 1 and 7; other reviewers' takes are not recreated here.
## Take 8 — originality-v6

2026-11-20 · Independent paper originality review; no design authorship. Reviewer session a03633b0b82544c8a07ac3abf0a68c19. Take number assigned by lead. The previous local Take 1 above was aggregated as Take 2 in the main project report.

| Item | Record |
|---|---|
| Frozen revision | `bf5af8ab2082fd6ef4c7a77e1753b78c32c42ecf`, fetched from `origin/feat/cand-d-coupler-first` into FETCH_HEAD; root working branch and its HEAD were not switched. |
| Graft | Fresh `originality-v6`, from `bf5af8a`, with ignored pinned Zig toolchain copied. Graft v0.2.0 previously checksum-verified. |
| Input | SHA-256 `620b7fafc2ec1cf4c9ebb4708eeee6e22578eed0ba4190df9c3ab6d9262c944b` before/after; v6 lineage author preserved. |
| Scope | Q61, Q62, protocol rev. 1, handoff, registered corpus and additional primary-source search; new full five-dimensional matrix, no candidate or criteria edits. |
| Result | Q61 paper **pass**: 104 reference rows, 520 cells, three high comparisons (all D2 against distinct non-fictional designs: Beckhoff ATRO, TYCOON, US6226068B1 spring-driven bayonet). None against F1/F2; neither exclusion present. No official evaluation or G6 conclusion. |
| Graft delta | Only untracked `candidates/cand-d/originality-review-gate1-v6-r1.md`; SHA-256 `612b16014bdd6d421eb750beb2fe9e728507572a26d0a149ca51651a3a9a415a`. Root working tree clean at `2ac0a54d6615d915bd22aa85538355b3e237187a`. No worktree, graft integrate, commit, push or PR. |

Commands (graft release binary shown as `graft`; diagnostics are nonwriting):
```sh
git fetch origin feat/cand-d-coupler-first
git rev-parse FETCH_HEAD
tools/zig-toolchain.sh
graft new originality-v6 --from bf5af8a --clone-ignored .toolchain
cd "$(graft path originality-v6)"
git rev-parse HEAD
sha256sum candidates/cand-d/declaration.json
cd candidates/cand-d/scripts
python -B joint.py
python -B gen_declaration.py
python -B rear_drive.py
python -B coupler.py --q96-only
```
Verified root and graft status separately via `git status --porcelain`. Checked fixed corpus IDs, references/locators for all moderate and high cells, five linked and reasoned ratings per row, unique parser fields, input hash and lineage author. All search/assembly notes lived outside the graft.

**Problems / limits:** weak GLIBC_2.39 warning and no filesystem reflinks; Graft nevertheless completed its copy, including .toolchain. Reused primary material from the reviewer's evidence archive and added fresh retrievals/searches. Restricted publisher copies (especially TYCOON) were checked via actual indexed primary passages, author material and mirrors; specific limitations are in the review. No final visuals or prototype; no official gate run.

## Take 9 — successor load-path study (not a candidate)

Reuse the Take 4 mechanics Graft, no changes to v6. A directly mated M4×0.5 screw fails to establish a robust preload/reverse window: an example face clutch slips at 6.69–10.95 N·mm vs a required 8.27–9.42 even before one-sector bearing, yaw and failed-start cases. A direct radial scroll removes the long trapped pilot but needs 89.9 N·mm closing under adverse yaw and 49.5 opening even with an assumed 2.5 mm arm, zero trapped preload and 46 g service load. At an adverse 0.5 mm partial arm those estimates reach 333 / 144. These are conditional sizing bounds, not physical stall measurements. Study alternatives with a fixed internal screw, separated centring faces and positively retracting jaws before deciding on another revision.

**Take 9 result.** [Working-load and overload study](docs/studies/cand-d-internal-screw/mechanics.md) and [source](docs/studies/cand-d-internal-screw/take9.py). At 50 g the proposed detent has only 2.3 N between the 103.8 N working demand and 106.1 N minimum release threshold. Seizing a roller raises modeled breakout from 121.0 to 182.4 N. A real force band, positive reset and protected thread are missing. A six-contact equilibrium defeats a clearance-only proof; positive face separation remains open. No candidate edits.

## Take 10 — successor drive and access study (not a candidate)

Reuse the Take 3 package Graft. Check a supported 4:1 epicyclic versus a permanently engaged single internal screw, not a threaded mating face. Verify the actuated assembly, sensors, loaded thrust support and opening travel against the actual cell, board and end plate; do not use the 60 mm envelope alone as a fit certificate. No new candidate generated by this study.

**Take 10 result — retained section, not a freeze.** The [drive/access study](docs/studies/cand-d-internal-screw/package.md) and [script](docs/studies/cand-d-internal-screw/drive_stack.py) replace the earlier 1.10 mm stroke hypothesis. The opposed races, moving nut through the front race and +0.80 mm metal nose give 3.530 mm guaranteed stroke and 59.762 mm containing diameter for the listed parts. The simple one-jaw pin/bridge section fails its bending screens. No hidden use of the tail PCB cavity: the external cassette changes pitch to 50.8 mm. At 46 g the projected allowance for tail, ejector, bidirectional overload mechanism and sensing together is only 2.28 g, not a mass criterion. Reused the package Graft; no additional candidate declaration or gate run.

**Lead synthesis (same rear-thrust-v6 Graft):** [Q98](docs/decisions/Q098-cand-d-internal-screw-study.md) holds the design. The [six-contact witness](docs/studies/cand-d-internal-screw/clearance_witness.py) also shows why dropping preload in favour of deliberate clearance does not by itself bound the one-jaw reaction. The model balances nonzero internal forces at zero external wrench. It is not proof a physical unit jams. Full studies, sources and next discriminating measurements are [here](docs/studies/cand-d-internal-screw/README.md).

## Take 11 — six-coordinate retention and release

New independent-of-packaging design Graft for the Take 4/9 mechanics author, based on 96fcfeb. Q99 replaces the Q98 seven-normal preload clamp with six bilateral, individually clearanced pole constraints. Test the frictional wrench bound, edge transitions and partials, not just the rank of a nominal matrix. This designer cannot independently review v7.

**Take 11 result:** `graft new exact-pairs-v7 --from 96fcfeb --clone-ignored .toolchain` (weak GLIBC warning, ext4 file copies). [Follow-on edge atlas](docs/studies/cand-d-exact-pairs/mechanics.md), not frozen v7: a *longer* cheek, outward-free blade and bounded guide reactions admit a finite mixed-edge bound. With lateral travel around the rim, the resulting 50 g sufficient ejector budget exceeds 9.90 N. Neither that cheek nor the free-leading blade is established by the frozen declaration.

## Take 12 — shutter and positive stripper package

New packaging Graft from 96fcfeb, Take 3/10 design author. Size the output mechanism, captive drive, blade and stripper stroke, assembly access, package bounds and fault loads; no transfer of the Q98 screw result to this topology.

**Take 12 result:** `graft new shutter-v7 --from 96fcfeb --clone-ignored .toolchain` (copy fallback). [Final section including independent pad option](docs/studies/cand-d-shutter/shutter-take12.md). Driving each pad separately at its own lane improves the provisional rated budget from 1.20 N to 4.39 N, still not enough to credit all loaded exits. The 41.824 g subtotal omits guides, sensing and other hardware and is not v7's declared mass.

## Take 13 — integrate six-coordinate shutter and QA

Lead's fresh `reciprocal-v7` Graft from 96fcfeb with ignored pinned toolchain. Graft v0.2.0 copied 318 tracked files and 19,507 toolchain files on ext4; the GLIBC weak-version warning was nonfatal. Q99 precedes the v7 declaration. Archive v6 verbatim (SHA-256 `620b7fafc2ec1cf4c9ebb4708eeee6e22578eed0ba4190df9c3ab6d9262c944b`). No pass before a clean official run.

Take 11 bounded all flat pole normals (including partial subsets, no equal sharing) at R4.65. Residual: edges and guide drag. Take 12's initial fork sweep and common barrel stripper pass their nominal travel checks, but the opposite-pad torque budget fails. Take 13 freezes that actual section, not the *proposed* separate pickup, spring ejectors or three independently driven strippers. Full dossier and separate scripts carry the numerical assumptions and failures. The branch retains Q85: a clearance trial is a recorded deficiency, not a new rule allowing free play.

## Take 14 — frozen v7 independent retention review

Dedicated reviewer Graft from the immutable v7 candidate commit. Review only; no candidate authorship, candidate edits or evaluator changes.

**Take 14 result.** [Retention review](candidates/cand-d/retention-review-v7-r1.md), Graft `take14-retention-v7`, session `f9ea685b9da04d208a10ab16b5d387d2`. At frozen `a82f52c`, independent reproduction and hashes matched, and pinned Zig tests and purity exited 0. G6 **fail**: 1.20 N available in the adverse one-pad case versus 2.45 N needed before internal drag. No candidate edits, commit or official evaluation by the reviewer.

## Take 15 — frozen v7 independent originality review

Separate reviewer Graft from the immutable v7 candidate commit. Q61 corpus, searches and full matrix; no candidate authorship, candidate edits or evaluator changes.

**Take 15 result.** [Fresh Q61 review](candidates/cand-d/originality-review-gate1-v7-r1.md), Graft `originality-v7`, session `742431beae9f465fabd47886a57ac982`. At `a82f52c` the reviewer checked the frozen declaration hash, 126 references, the search log and full five-dimension matrix. Outcome **pass**: six non-fictional highs; no reference high on two dimensions, no F1/F2 high, neither exclusion present. No candidate edits, commit or official evaluation by the reviewer.

## Take 16 — direct drawbolt reaction study

After v7 freeze, fresh `drawbolt-load-study` Graft at a82f52c, mechanics author. Study the *mating* thread instead of the earlier internal screw and retractable jaws. Require actual preload bounds, transverse isolation, thread-end and independent final release. Not part of v7 or its reviews.

## Take 17 — blind-mate drawbolt stack

After v7 freeze, fresh `drawbolt-stack-study` Graft at a82f52c, packaging author. Study actual nut, bearing, runout, sensing, side-load and recovery envelopes. Not a candidate change or an amendment to Q99.

Take 16 direct mating draw study: [source and limits](docs/studies/cand-d-drawbolt/direct.md). Complete flanks can carry preload with rated drive; a tensile 4W remains as the last flank loses its area. Take 13 lead compared [internal screw torque, packaging and edge pressure](docs/studies/cand-d-drawbolt/README.md); no successor is declared.

**Take 16 result:** the [barrel](docs/studies/cand-d-drawbolt/barrel.md) runs off its smooth patch during ordinary partial pitch. [Larger-sphere study](docs/studies/cand-d-drawbolt/cylinders.md): removing one keeper admits 12° where the guided-coupon force budget assumes ≤3°. Neither is a free-release result.

**Take 17 result:** the [linear, rotary and swinging sections](docs/studies/cand-d-drawbolt/drawbolt-take17.md) retain separate dimensions and force budgets. The long screw exceeds the face by 4.07 mm; the short rise exceeds rated torque. A pivot removes a guide but hits the existing rim. The lead's [guard calculation](docs/studies/cand-d-drawbolt/swing.py) does not change that geometry or authorize a freeze.

## Take 18 — central gripper force and release

A fresh `central-grasp-study` Graft from e6b51f9 (mechanics author). Study one central sphere between actively opened jaws; separate capture from three outward-opening bearing seats. No frozen revision or gate result.

The [mechanics study](docs/studies/cand-d-central-grasp/grasp.md) gives a measured-draw window and a zero-tilt one-jaw contact at the open stop. The [thin slot/comb study](docs/studies/cand-d-central-grasp/grille.md) distinguishes fully parked clearance from off-axis side loads during withdrawal. Neither free lead, backed transition nor unconstrained ejection has a complete installed proof.

## Take 19 — central gripper and ejection package

A separate `central-drive-package` Graft from e6b51f9 (packaging author). Check actual drive, jaw take-up, independent push, sensing and access against 60 mm. No candidate edit or official evaluation.

The [package section](docs/studies/cand-d-central-grasp/central-drive-take19.md) keeps a rear-running ejector screw but rejects the original high shaft: the two critical features span 60.194 mm before the rest of the unit. The wider slotted hex needs 4.531 mm radial stroke before cage motion. Neither that package nor the conditional force result is a Gate 1 design.

Follow-up in the same Graft: the [revised rear drive](docs/studies/cand-d-central-grasp/central-drive-rear19.md) intersects the retained joint motor. Four points in the proposed stock alone require a containing diameter of at least 60.939 mm; this rejects that package, not Q12.

## Take 20 — local vacuum transfer package

`vacuum-pose-hold` Graft from c750e18 with the pinned toolchain. [Section and gas/drive budgets](docs/studies/cand-d-pressure-transfer/vacuum-take20.md), [calculator](docs/studies/cand-d-pressure-transfer/vacuum-take20.py). A single stroke can provide the modelled differential for a finite interval. The return shaft collides with the joint motor and the slow cycle needs a tight leak bound. No external air or unpowered structural credit.

## Take 21 — load transfer to an inverted T-bar

`vacuum-fork-study` Graft from c750e18 with the pinned toolchain. [Two-foot latch and load-transfer analysis](docs/studies/cand-d-pressure-transfer/vacuum-fork.md), [calculator](docs/studies/cand-d-pressure-transfer/vacuum-fork.py). The local six-seat calculation has positive reserve with an intact, qualified seal. After the latch aligns with the exit slot, sudden venting leaves no tensile carrier. Distinct from Take 20; the budgets do not certify a single integrated design. No candidate change, review or official run.

## Take 22 — positively retracting button and passive cup

`retracting-button-study` Graft, mechanics author. Test a p5-backed tail against a finite male-nose port, including moving and parked contacts, unilateral button draw, the cut lip and an actual working crown. Do not carry an intact vacuum seal or a nominal centred contact into this study.

## Take 23 — expanding-plug drive and blind receiver

`expanding-plug-drive` Graft from c750e18, package author. Study a mechanically metered cartridge, separate retracting shoes, six alternating V and lock sites, actual swept volume and terminal ejection. Related calculations in the lead integration Graft: [crown](docs/studies/cand-d-expanding-plug/crown.py) and [individual seat loads](docs/studies/cand-d-expanding-plug/supported.py). No replacement candidate has been authorized.

**Take 22 result:** the [finite-collar proof](docs/studies/cand-d-expanding-plug/button.md) shields the cut lip; the last moving contact is still a small-radius blend, not the seated crown. Test the individual port, do not freeze a candidate.

**Take 23 result:** the [drive section](docs/studies/cand-d-expanding-plug/plug-drive-take23.md) has a 0.271 mm lock-land interference, a shared motor/floor volume and no unobstructed grid or split-ring strip. A 66.17 mm two-feature lower bound rejects the proposed aft-floor fix, not the 60 mm class.

## Take 24 — inward buttons around a single tail bulb

Fresh mechanics Graft: reverse the radial direction of the port and replace the costly outer torus with one centrally mounted, rounded mushroom. Check its actual rolling radius, locked and moving contact stresses and finite funnel clearances; do not import Take 22's outer-nose proof.

## Take 25 — central bulb, head-side push and package

Separate packaging Graft: size the passive bulb, powered take-up and central ejector without the Take 23 blind floor. Verify stock and deployment in a mechanically achievable stowed pose; no assumption that changing the pitch solves Q12.

**Take 24 result:** [central bulb and moving bowl](docs/studies/cand-d-inward-bulb/README.md): a Ø24.96 section admits the six working flanks and three rear pads. The deep park clears the local moving wall; the 731 N guide-reaction screen makes the original short straight guide unacceptable without a start-friction bound.

**Take 25 result:** [common cam and terminal study](docs/studies/cand-d-inward-bulb/bulb-drive-take25.py): the long terminal exceeds 60 mm even folded to 15°. The shorter ring collides with the side-wall servo or cell at every clocking in the studied arrangement. Do not treat the two layouts as one.

## Take 26 — integrate the inward bulb, wrench and rocker studies

Lead integration in the `reciprocal-v7` Graft, alongside the existing Take 24/25 mechanics and drive Grafts. [Wrench and force-point certificates](docs/studies/cand-d-inward-bulb/README.md): checked a nine-contact equilibrium with one rear pad unloaded, then recomputed the R18 tangential rocker with independent uncertainties and full friction disks. At 90 g, 32±.8 N per nose, the worst table reserve is 1.800 N in the frictionless existence proof; the frictional strength screen allows a single shoe to carry 192.064 N summed normal force. No v8, review or official result follows from this screen.

**Take 26 follow-up:** [finite swing](docs/studies/cand-d-inward-bulb/mushroom.md) and [bevel package](docs/studies/cand-d-inward-bulb/bulb-drive-take25.py). The 0.02979 opening coefficient cannot bound a partly supported shoe at the light-lead force while the 32 N closure is still applied. Even moving the motors behind the arm leaves the supported axle 0.723 mm inside the next motor. At 35 mm pitch a fixed guide rim and an actual opposite tail ball span 60.268 mm at the shorter 4 mm stroke, independent of chosen sphere centre. Retire this package, not all central bulbs.

## Take 27 — transverse vise surface and paddle

Separate mechanics Graft: replace the stud's undercut, moving buttons and ports with a metal paddle between two transverse jaws. Investigate finite V-groove and paddle faces, sweep, neck, last contact and ejection, including free tilt. Exploratory, not a candidate.

## Take 28 — one platen and positive ejector

Separate packaging Graft: size one transversely driven platen, the opposite fixed jaw and an axial head pusher within the complete stowed unit, including actual structural and electrical components. No credit for the bulb's bearings or actuator positions.

## Take 29 — seated support and release force for the transverse vise

Lead integration in the reciprocal-v7 Graft: test the six V faces and upper pad as a new three-dimensional load path. Distinguish existence of equilibrium, incomplete seating and partial-release force; no universal 60 mm inference.

## Take 30 — integrate the articulated body and adjacent-unit sweep

Lead (reciprocal-v7 Graft), in parallel with the separate surface and actuator Grafts. Place the cell, controller and real joint; screen moving parts **between** units as well as within one unit. The straight 30 mm chain pitch is not itself a swept-clearance proof.

## Take 31 — oblique upper toe and guarded withdrawal

Mechanics Graft: investigate a fixed-direction tapered toe instead of folding a tongue. A flat load face may remain horizontal; side and leading surfaces must recede, and the rear surface needs shielding. Do not assume any cone/sleeve seam is inaccessible.

## Take 32 — oblique ram package

Packaging Graft: replace the wide platen bridge, not the independent ejector, with a supported oblique linear ram. Check the stowed and deployed stock including real guides, drive and neighbouring unit. Independent of whether Take 31 finds a release certificate.

## Take 33 — compatibility of clamp preload with actual contact deflection

Lead integration Graft: bound the seven-contact preload under external service using both equilibrium and relative deflection from the measured closing load. Test an integral spherical top pad separately from the free ball/bed; do not infer contact-force sharing or available torque from the motor current alone.

## Take 34 — terminal force direction rather than a terminal mask

Mechanics Graft: test an arcuate toe which turns the exposed faces into positive-work ejector surfaces as it opens. Preserve the translational toe's real parked-shoulder counterexample. Bound the work of all reachable faces throughout rotation and at the final stop; a stroke angle is not a mask.

## Take 35 — fit and power an arcuate toe

Packaging Graft: check the independent blade and a powered circular toe, including its pivot, guard and moving root, against own structure, deploy and stow. A crank exposed behind a cosmetic cover or a sector sweeping the lower cheek does not count.

## Take 36 — virtual co-motion of a loose tail and the opening upper jaw

Mechanics Graft: test a virtual twist common to the entire jaw and the free tail. Internal contact work cancels without requiring every moving rear surface to assist release. Evaluate actual fixed-deck, table, pusher, axle-friction and stop constraints; distinguish travel from verified complete separation.

[Report](docs/studies/cand-d-transverse-vise/twist.md) · [calculator](docs/studies/cand-d-transverse-vise/twist.py). The upper deck gives at least +0.913 N·mm per N at the aft pivot under the stated bearing model. The finite cheek sides and parked blade can oppose opening. In a free five-Kin chain, weight bounds total floor normal, not the internal squeeze. No independent release or candidate revision is established.

## Take 37 — support an aft-pivot lift without crossing its sweep

Packaging Graft: test an aft pivot near the lower-deck height and a supported moving arm which can nest in a guarded terminal landing. Check whether a fixed shaft, motor and gear train can coexist with its housing, own fork and both neighbours, not just the working pad.

[Package report](docs/studies/cand-d-transverse-vise/aft-drive-take37.md) · [drive](docs/studies/cand-d-transverse-vise/aft-drive-take37.py) · [checks](docs/studies/cand-d-transverse-vise/aft-gear-search-take37.py). At 10° literal co-rotation puts the crown inside the parked blade by .372 mm. Moving the park 1 mm back puts the nut .70 mm into the bevel allocation. The next motor hits the closed jaw at both pitches; the terminal roof hits a side arm. Reject this installation, not Q12.

## Take 38 — withdraw a smooth cross-pin from a passive eye

Mechanics Graft: check the toroidal eye through loaded withdrawal, including tilted-eye binding, the rounded pin end, finite flared walls and port edges. Do not transfer unloaded-stroke or single-contact estimates to uncontrolled partials.

[Mechanics](docs/studies/cand-d-transverse-eye/README.md) · [calculator](docs/studies/cand-d-transverse-eye/eye.py). The fixed flares admit simultaneous barrel and hemisphere contact at 36°. A finite bound needs the whole applied wrench. At the far-journal exit even ideal near-face fixity allows the pin to reach the port at 32.03 N. An empty port has positive axial work for the stated tube, not necessarily for a thin stem.

## Take 39 — install the eye, cross-pin and independent eject drive

Packaging Graft: place the pin in supported journals, draw and unload the eye, park the pin behind the real wall, then eject. Include the motor, passive hold, load isolation, neighbours, sensors, and both bodies within the 60 mm stowed limit.

[Installation](docs/studies/cand-d-crosspin/eye-pin-take39.md) · [material witnesses](docs/studies/cand-d-crosspin/eye-witness-take39.py). At 36 mm pitch neighbouring head stock clears in the four specified endpoint pairs, but the relieved journal cuts the fixed cheek and the parked ejector rib intersects its own motor. The 59.665 mm sphere encloses the drawn stock, not an achievable stow.

## Take 40 — couple the ring contact to an indexed face

Lead integration in the separate reciprocal-v7 Graft while Takes 38 and 39 check mechanics and package. [Face, ellipse and taper checks](docs/studies/cand-d-crosspin/README.md): two points can bear on the long barrel from 27.275° tilt, not only at the 37.814° diametric pinch. Their restoring moment bounds drag **only with a bounded external eye wrench**. The illustrative six-V registry needs 141.93 N sufficient table-case draw at .050 mm pin offset allowance. A cone steep enough to shed dry friction and a tube-shielded positive-work port do not meet the same sufficient conditions. No official result or candidate revision.

## Take 41 — fixed vertical pin and a relieved seat plate

Mechanics Graft: remove the assumption of a separately bounded pin-x reaction. Test a fixed pin with only a near cheek, including its cap, port and contacts with the table after the six-V registry retreats. A squeeze that assists withdrawal may still damage the parts.

[Near-cheek calculation](docs/studies/cand-d-vertical-pin/README.md): the pin and roof reactions are bounded in the tested pose domain, not over arbitrary poses. A 121 N central load admits a short-journal case with 293 N dry sliding drag before eye friction. The rear roof corners can oppose ejection.

## Take 42 — lift the pin instead of translating its journal

Packaging Graft: fix the upper journal and drive a folded-back rack upward; move the indexed plate axially for take-up, relief and ejection. Check the mounted cantilever variant separately from the two-journal variant, including the powered stroke, direct position flags, level table and neighbouring drive.

[Installation and physical witnesses](docs/studies/cand-d-vertical-pin/fixed-z-take42.md): the plate clears the roof and folded rack, but its thin roots need at least 1.49 GPa nominal bending stress under the 131.55 N draw. At 36 mm pitch the closed-stock sphere is 59.037 mm; it is not an achievable stow because the eye centreline enters the joint motor by 1.950 mm.

## Take 43 — guard a shorter tapered button

Mechanics Graft: test the finite slotted roof and the full parked support, including rear, outer and upper edges. A positive forward normal on an interior strip of roof is not an installed all-pose clearance guarantee.

[Guard and tail](docs/studies/cand-d-parked-button/README.md): the shortened support behind the lowered hood has .473 mm nominal all-attitude clearance from the named terminal. A thinner stem can touch a lateral slot face, and the actual drive pierces the skin.

## Take 44 — fit the larger rounded eye around the joint

Packaging Graft: relocate the hinge motor and reduction, check the eye and its three bosses through articulation, then test the protected button, indexed face and both drives within the complete stowed assembly.

[Installation](docs/studies/cand-d-vertical-pin/button-take44.md): the relocated joint clears the eye, but the Z motor intersects the upper boss by 2.77 mm at +15°. The straight stow requires at least Ø62.369; lowering by 7 mm leaves an electronics-independent Ø64.791 lower bound.

## Take 45 — guide the tapered button and relocate the electronics

Lead integration in the reciprocal-v7 Graft. Check an isostatic five-roller Z guide, the loaded seated contact and its steel supports. Search for positions of the actual cell and controller around the swept joint and release hardware rather than treating an inherited electronics position as fixed. Do not transfer a coupon load rating to a complete installation.

[Guide, register and placement](docs/studies/cand-d-vertical-pin/button-guide.md): electronics positions exist for the unshifted core, and a smaller cell can clear even the lowered drive stock. Neither repairs the drive collision or demonstrates electrical sufficiency.

## Take 46 — exclude contact inside the open slot

Mechanics Graft: test a larger-radius fairing on the actual tail connectors and a raised front opening. Check whether the six working lands remain reachable, then distinguish isolation of the parked button from positive ejection.

[Rolling cartridge](docs/studies/cand-d-rolling-cartridge/README.md): the short central lintel catches the R4.20 stem ball. Raising it to 2.00 mm and routing the thick upper necks forward hides the parked cone by .560 mm and permits six cropped, drafted seats. The remaining rear surfaces have an aligned .499 mm clearance/work certificate, not a pose constraint on the free tail.

## Take 47 — withdraw a tapered horn on a transverse axle

Lead integration in the reciprocal-v7 Graft. Replace the five translating roller tracks with a fixed revolute axis. Derive the opening moment from the exact curved surface and test the swept opening, tail and housing instead of carrying over the straight cone's release credit.

[Local geometry and wrench](docs/studies/cand-d-vertical-pin/horn.md): the curved taper clears the aligned eye during rotation but the loaded pole can apply 1742 N·mm; an opening-assisting contact is not a small holding torque.

## Take 48 — install the horn, its trunnions and a power-off lock

Packaging Graft: compare a through axle with separated stub trunnions, check the moving horn, support and opposing end of the same Kin. A favourable surface normal does not prove that a buried drive fits or can unlock under load.

[Installation and stow witnesses](docs/studies/cand-d-vertical-pin/horn-take48.md): the split trunnions clear the thick tail. The installed cam/carriage configuration needs at least Ø62.588; the hood intersects the hinge and moving seat bridge independently of this diameter.

## Take 49 — force separation through a finite material section

Mechanics Graft: test whether a drafted pusher or interleaved hood and comb can physically exclude the loose rolling tail at full stroke. Check the rear seams, first fork, drive reactions and fixed/moving stock; measured pose alone does not force exit.

[Four-tile separator](docs/studies/cand-d-forced-section/README.md): forced separation holds inside a bounded window, not around the perimeter. The root motor axis penetrates both a cropped side and a blade even at home.

## Take 50 — drive the horn root without an overhung cam

Packaging Graft: check a pinned connecting rod to the buried horn root, driven by an always-engaged screw. Replace the Take 48 external cam and long torque-carrying stub; check the actual link, nut, motor, lock, supports and repeated Kin rather than treating an ideal slider as installed.

[Root drive](docs/studies/cand-d-vertical-pin/horn-take50.md): no crank dead centre, but four non-electronic points need ≥61.041 mm. The guide also hits the fixed horn motor, and the moving carriage hits a held neighbour. A stronger paired socket trades tower bending for an inadequately supported cross-sill.

## Take 51 — put the six seats on a drafted, backed face

Lead integration in the reciprocal-v7 Graft. Relocate the bosses and check a finite U-shaped moving face with continuous tapered backing from each tangent land. Check its underside, side towers, junctions, load targets, local release path and interaction with the actual stationary hinge.

[Backed face and relocated joint](docs/studies/cand-d-vertical-pin/registered-face.md): the four-tile stock clears the revised hinge but not the root motor. The steel eye/tail and face alone weigh about 49–55 g; the 90 g loaded-datum study needs 170.43 N axial force, not a universal 111 N.

## Take 52 — thread and withdraw a flexible positive tie

Mechanics Graft: test a finite strand driven through a passive curved return. Check force transfer at unequal end tensions, mouth interference and the last-link exit under live load; no latch opened merely by command.

[Fixture and derivation](docs/studies/cand-d-beaded-lace/README.md): the rocker absorbs a full pitch, and a single rounded lip cannot statically trap the last bead in the stated gauge. Two rounded strips leave a 2.011 mm throat around a 2.30 mm bead even at zero friction. This refutes the general single-lip argument, not reachability in a complete assembly.

## Take 53 — install the reusable lace and its receivers

Packaging Graft: check a head-side feed, supported pickup, power-off lock, take-up, recovery and actual pusher with the passive return, neighbouring body and electronics. Do not carry over the horn, high post or long X rail.

[Installed section](docs/studies/cand-d-beaded-lace/bore-take53.md): Ø59.599 mm straight stow does not make this assembly installable. The U wall crosses its own hinge and opposing magazines at 38 mm pitch have overlapping metal. At 55.5 N draw the tested drive needs 43.33 N·mm against 23.96 N·mm optimistic continuous output. Reject this arrangement, not every flexible tie.

## Take 54 — bound the two-end draw on an indexed face

Lead integration in the reciprocal-v7 Graft. Check the effect of unequal or single-end tension in a laced U return on all six indexed reactions. Separate the working draw from guide friction, working load, strength at the end fitting and actual exit.

[Finite frame](docs/studies/cand-d-lace/README.md): 55.77 N total axial draw at the 70 g table case on six R8 cropped crowns, conditional on a 1.16 tension ratio, a 6.7° line cone and the stated errors. The frame clears the preliminary rocker at zero draw offset through ±17°; full installed motion and release are not certified.

## Take 55 — discharge a spherical stud sideways

Mechanics Graft. Explore an open-ended C-track and a full-section positive displacement plug. Distinguish a closed end cross-section from a force bound through the last partial engagement; model the finite stock of the neck and the moving neighbour.

[Free-body certificate](docs/studies/cand-d-sideways/README.md): two inner lips and two rounded rear corners can hold the globe and flat shoulder against an arbitrarily scaled plug load in the rigid friction model. Increasing screw torque is not a release guarantee.

## Take 56 — install a transverse discharge slide

Packaging Graft. Budget the short track, axial take-up, one positively driven transverse plug, screw drives, battery, logic and the joint together; check the ejected neighbour as well as straight stow.

[Installed section](docs/studies/cand-d-sideways/side-take56.md): Ø58.988 straight stow, but the draw bracket crosses the transverse motor. A −25° pre-roll can bypass the straight-pose index collision and reach the Take 55 jam for the checked free-space surfaces. That path crosses a level table by 1.942 mm, so it does not demonstrate a tabletop jam.

## Take 57 — finite-time release after the last loaded support

Lead Graft. Test whether a positively retained, stored-energy **opening** stroke could bound the relative pose before the last edge clears, instead of assuming a partly released body remains aligned forever. Account separately for lost preload, guide reactions, moving mass, rebound, power interruption and the work needed to clear a neighbour.

[Opening-only captive return](docs/studies/cand-d-pressure-transfer/retreat.md): a conditional .709 ms aligned stroke spends almost all the slot margin in a free-body load screen. The carrier can recoil, the terminal stop must absorb up to .300 J, and vacuum loss **before** alignment leaves a finite interval where the bar cannot retreat. No release credit.

## Take 58 — open three captive peripheral sectors

Mechanics Graft. Replace the central stud by a broad, short tail flange. Check opening the rear-flank sectors under one-sided load including sector ends, guide reactions, neck and neighbouring stock; no spring-closed clamp or assumed band load sharing.

[Sector study](docs/studies/cand-d-perimeter/README.md): a single loaded sector can reach the rounded crest while the other two clear. Pressure assists opening only within the guide-drag budget. The parked sector leaves a 1.570 mm recess with a backward-facing fixed lip; the local sphere witness is not a whole-flange jam.

## Take 59 — package a perimeter clamp and a solid central ejector

Packaging Graft. Install the flange, radial sector drives and positively driven disk; test the metal axial take-up/disk stop, screw reactions, tail joint, electronics, neighbour and stow together.

[Installation](docs/studies/cand-d-perimeter/flange-take59.md): transverse motor clears the neighbouring head in Ø58.504 stow, but crosses its own frame, and the sectors cross their feet. One loaded seat needs a tensile reaction at a compression-only pad. Reject both studied packages.

## Take 60 — close the full bore with a solid advancing disk

Lead Graft. Bound the annular slit around the advancing disk and the loaded pole directions with real backed-surface radii; separate emptying the retaining cavity from clearing other exposed parts or certifying the sector drive.

[Disk analysis](docs/studies/cand-d-perimeter/disk.md): .072 mm terminal clearance for sphere generators inside the continuous mouth. The earlier window contact and installed eccentric drive are outside the smooth-bore force proof. No Gate result.

## Take 61 — repair the forward sector seam

Mechanics Graft. Test a whole-flange constraint at the parked lip and a positively driven wall bridge if necessary; keep side and end contacts in the release budget.

[Pivot leaf](docs/studies/cand-d-perimeter/pivot/README.md): .48 axial pole fits the whole flange; .55 and .60 intersect it. A tilted flange can oppose rotation at the finite toe. The parked seam's 1.77 µm normal-loss allowance does not establish a robust stop.

## Take 62 — retract the sleeve around a fixed seat plate

Packaging Graft. Test a rigid metal spine, six finite face inserts, three axial take-up shoes and positively sequenced radial opening then axial sleeve retreat.

[Installed sleeve](docs/studies/cand-d-perimeter/sleeve-take62.md): the fixed plate removes the tensile-pad problem. One drive hits its own yaw motor, and the lower spring seat crosses the table. In the shorter layout the translating hoop crosses the fixed spine, and two electronics corners are 62.767 mm apart. These are specific installations, not a universal lower bound.

## Take 63 — bound the axial take-up and fixed face

Lead fixed-spine Graft. Test finite drafted index faces, independent spring bands, unilateral clamping work and actual static reactions in a declared tolerance box. Do not count the spring as the radial lock.

[Fixed face](docs/studies/cand-d-perimeter/fixed_face.md): three independently delivered 33–39 N axial springs on the working jaws can resist a local seated escape in the 70 g screen, but their catalog tolerance and installed drag are not established. Moving the springs behind the tail buttons changes the wrench matrix: it needs a different jaw angle. Neither meets the full release requirement.

## Take 64 — drive three captured plate followers and pivot leaves on one fixed-axis drum

Packaging Graft. Test an axially fixed ring, three bilateral disk supports, worm and positively backed index, rigid opening leaves, and separate passive-tail button cartridges. Keep the actual last-leaf contacts distinct from a nominal force calculation.

[Captured drum](docs/studies/cand-d-perimeter/drum-take64.md): the cam core overlaps the rear spine even after cutting its grooves. The rod crosses the bearing pillar, and the Geneva releases the wheel before pin pickup. The tested cell and motor-base corners alone are 60.155 mm apart. Reject this installation, not Q12.

## Take 65 — match the full flange to three spring-guided tail buttons

Lead button-support Graft. Use the actual .48 pivot-leaf normal. Compare the 60° face with a finite 65° seat, bound the loaded contacts without equal sharing, and check button guide, stack length, exposed nose and face tolerances. No transfer from the .60 leaf that cuts the flange.

[Button support](docs/studies/cand-d-perimeter/button_support.md): 65° brings the nominal table preload down to 35.404 N per button, but the commercial plunger hides its working pole as it compresses. A loaded custom guide can have more friction than the force tolerance. A rocker changes the required force and admits only .071 mm of equivalent travel in the trial band.

## Take 66 — reshape the full flange and control the parked edge

Mechanics Graft. Test a rounded three-lobe core, higher working axial component and a finite positively supported seam with an attainable tolerance. Check local flare against both home and full ejector stroke; do not carry over the old continuous bore calculation.

[Rounded lobes](docs/studies/cand-d-perimeter/lobed/README.md): the .60 working pole and the lower inner-contact work bound survive finite stock. At the same actuator phase two distinct tail poses require axial virtual velocities ≤2.266 and ≥3.141 mm/rad. No single axial certificate for all poses; no simultaneous jam established.

## Take 67 — relocate the joint behind the drum

Packaging Graft. Try an offset yaw assembly, central quill, three-lobe flange, 56° seats, and a positively inserted worm parking bolt. Check electronics at cycled cell dimensions, mounted tabs, separate protection and antenna clearance. No ordinary worm friction as a lock.

[Offset quill](docs/studies/cand-d-perimeter/quill/quill-take67.md): a cycled-cell corner and a foot corner are 61.365 mm apart. The named steel parts and bare cell alone weigh at least 74.323 g; do not transfer the 70 g preload result. The shallow center pocket is only 0.73 mm deep. The slide's transverse cheeks cannot react its 9.465 N mm pitch couple per radial newton. Reject this installed layout.

## Take 68 — move the compliant seats into the ejector plate

Lead saddle-plate Graft. Keep the three-lobe tail solid with integral R2.50 buttons. Model independent translating V-saddles, narrow blind running gaps, finite protrusion and spring/guide stock behind the mobile disk. Check plate-rim continuity, pressurized parts, force windows and one-sided guide reactions separately from the moving-leaf proof.

[Moving V-saddles](docs/studies/cand-d-perimeter/saddle.md): the pocket retains a continuous outer rim. A clean one-sided guide moment exceeds the short block's smooth-running recommendation; its bracket crosses the disk post. The sufficient seated S=28 N certificate covers less than 73.133 g in the trial mass-scaled load box.

## Take 69 — partition the inside and outside release contacts

Mechanics Graft. Test whether a single tail configuration can load both the outer drive stock and the inner jaws. Try a configuration-specific virtual twist or a fixed convex guard. Include one-sided guide and journal losses; distinguish a missing certificate from a self-stress.

[Three pose families](docs/studies/cand-d-perimeter/twists/README.md) admit different work certificates. The near-bore family covers every leaf surface when all R2.50 generators stay inside radius 10.95; it is not an invariant of release. The fixed hoop introduces a reachable backward-facing rim. Neither a positive local margin nor adding the hoop establishes a global jam or a guaranteed release.

## Take 70 — reduce installed mass without erasing the contacts

Packaging Graft. Try a mechanically backed light core or a closed hollow tail with finite ribs, finished metal load pads and fixed pull-off keys; check the cycled cell, feet, motor mounts and enclosing sphere together. Keep the stock and force scales consistent.

[Keyed sleeve](docs/studies/cand-d-perimeter/keyed/shell-take70.md): Ø59.948 nominally including the cycled cell and articulating tail, but the front shoulder blocks insertion of the assembled axle. At the trial load the dog needs .831 N mm for extraction versus .562 N mm optimistic continuous drive. The separate spherical cup intersects the fixed quill. No buildable loaded-release installation.

## Take 71 — put the six seats on one floating plate

Lead floating-seat Graft. Remove three separate sliding carriages. Screen a single spring-loaded plate with two angular degrees of freedom, including the actual pivot offset, swept rim, six finite faces, antiroll reaction, spring travel, finite load path and one-sided contacts.

[Floating plate](docs/studies/cand-d-perimeter/floating.md): moving the pitch/yaw center aft exhausts the trial rank budget. For the XY alternative an exact dry equilibrium with one recessed seat supports the whole draw even with ideal slide guides. Force-only seating is not sufficient. A separate full uncut backing overlaps the three post tips.

## Take 72 — release across a floating face

Mechanics Graft. Test the non-tilting XY plate alternative separately from the seated force screen: finite moving V faces, displaced rim and central boss, draw with the jaws locked, then withdrawal under load without assuming continuing seat contact.

[Rocking release](docs/studies/cand-d-floating-rim/README.md): under 20 N compression one continuous path rocks the complete tail 4° and clears the lip at the minimum stroke, with four seats still in contact. The central boss penetrates a diagonal capsule at a permitted .18 mm transverse displacement. Neither continued compression nor positive stroke certifies a persistent air gap.

## Take 73 — withdraw a plug with an actual cone cap

Lead flush-plugs Graft. Replace the external pivot/link with a blind radial piston. Keep the original tension pole on an aft bevel, use a true cone on the nose, and quantify the missing cap at the bevel and side reliefs at park. Check the front end and the rear fixed cheek during opening, not only the ideal working plane.

[Blind plugs](docs/studies/cand-d-perimeter/plug.md): all bore-side cuts of the trial port have a common positive virtual-work motion on R2.45-backed stock. The proof includes the non-flush aft bevel, not a perfectly filled cone. It does not include guide loss, missing seats or the outer housing.

## Take 74 — one draw contact and six rigid seats

Mechanics Graft. Test a seven-contact load path: one positively withdrawn tapered key carrying a central rounded lug, and six rigid seat normals around its load line. Check eccentric force, Coulomb stiction, tolerance, partial contacts and real guide stock.

[Single key](docs/studies/cand-d-single-key/README.md): a 60 N key normal is compatible with one open face under a 70 g service-box load. The 4.85 mm park clears the returning lug on the centered inclined path, but guide play exceeds the assumed ±0.10° accuracy. Neither an all-seven equilibrium nor a centered release is an installed lock.

## Take 75 — enclose the radial-plug drive

Packaging Graft. Put two opposing X-bearing rows at different radii on each translating plug, drive all three with an enclosed face cam, and drive the terminal disk independently. Keep the finite front wall, check assembly access and guide loads at the actual actuator offset.

[Radial shuttle](docs/studies/cand-d-radial-shuttle/shuttle-take75.md): rejected for advancement. Covered package requires at least Ø60.9003 mm (Ø60.9004 mm upper), the fixed polymer guard intersects the rotating steel ring (R0.1298 mm common ball), the terminal disk collar intersects the ejector motor at 6.56 mm throw, and loaded brake-pin extraction requires 13.75 N·mm (15.04 N·mm worst envelope) against 6.99 N·mm optimistic rated output. All 13 generated outputs reproduced byte-for-byte and all 29 manifest hashes matched. Take 70 and Take 76 remain separate.

## Take 76 — compatibility of elastic seat loads

Lead elastic-seats Graft. Test the rigid disk with finite local compliance against simultaneous equilibrium, true contact poles and installation errors. Compute whether a zero-charge seat remains supportable as a function of measured draw, not just whether an arbitrary rigid contact-force vector exists.

[Compatible states](docs/studies/cand-d-perimeter/elastic.md): at the same 100 N draw and 0.029421 mm disk advance, all seats can carry load or one recessed seat can have a 0.0138 mm gap. Both obey finite unilateral compliance and Coulomb friction. A separate six-pocket spring installation intersects all three disk posts.

## Take 77 — bound locked motion with an unloaded face

Lead key-cage Graft. Test finite form closure of the inclined dry key from a registered initial pose, allowing an air gap on any seat. Check finite land loss, key guide clearance and actual closure travel; keep geometric restraint separate from structure and release.

[Finite-flat cage](docs/studies/cand-d-single-key/cage.md): conditional connected-component bound gives ≤0.1639 mm translation, ≤1.7991° rotation, and positive finite-flat reserve (0.5324 mm key, 0.0200 mm seats) under 0.065/0.025 mm recess and 2.0°/0.60° normal-tilt budgets. The original Take 74 guide bands fail the key recess budget (0.0851 mm normal recession at 0.50° cock), and a trial lower y=4.50 mm band loses full two-shoulder shank engagement before the 4.85 mm park. Geometric bound only; does not prove strength, passive lock, or release.

## Take 78 — release a caged but not necessarily seated tail

Mechanics Graft. Check loaded key withdrawal and a positively driven separator across off-axis poses from the retained neighborhood. Test finite guide edges, slot, stem and wings; do not equate commanded stroke with departure.

[Retained exit](docs/studies/cand-d-retained-exit/README.md): exploratory; no general release guarantee from the retained neighborhood alone. The narrow R4.10 ram is bypassable even from exact register (+6.55 mm X then −7.00 mm Y leaves the lug 1.0521 mm behind the lip), and Take 79’s full zero-yaw exterior sweep does not block that bypass. A one-piece C-slotted R13.95 saddle carrying the six rigid V faces closes the bore-side escape at 11.00 mm actual stroke (worst empty radius 2.420 mm < 2.45 mm minimum backing) and admits a loaded one-face exit (3.6092 mm lug clearance, ideal 70 g table axial load ≤3.433 N in the 5° cone before guide drag), but the retained start does not guarantee that cone, the stroke, or persistent separation. All four calculators reproduced byte-for-byte.

## Take 79 — package the inclined single key separately from Take 75

Packaging Graft. Package the Take 74/77 inclined key with actual guide engagement, force-limited take-up, unpowered hold, and coordinated ejection space from Take 78, without reusing Take 75’s rejected disk collar or parking-pin arrangement.

[Inclined carriage](docs/studies/cand-d-inclined-carriage/inclined-take79.md): exploratory; rejected for advancement. The covered layout and controller require Ø62.108 mm, the latch shaft intersects a spring cap, and the relay shaft enters the cell reservation. The third proximal guide retains 0.740 mm of bearing land through park (fixing the lower guide’s −X loss at 3.116 mm withdrawal), but raises the shoe top to y=23.78 mm, and the installed exterior does not prevent Take 78’s narrow-ram bypass. All 13 generated outputs reproduced byte-for-byte and all 35 manifest hashes matched.

## Take 80 — coaxial axial-sleeve tri-roller coupler (lead screen)

Graft `coaxial-balllock` (`4d896fb`). Because radial guide towers pushed Takes 75 (Ø60.90 mm) and 79 (Ø62.11 mm) past 60 mm, [Take 80](docs/studies/cand-d-coaxial-balllock/README.md) screens an internal coaxial tri-roller locking sleeve (`Ø21.8 mm` barrel OD, zero external radial tower) with 6 fixed V-seats (`r=8.20 mm`), 3 `Ø3.0×3.0 mm` steel rollers on tri-flat 45°/0° lands, and a 360° annular ejector. Under 70 g provisional boxes (no equal sharing), all-seated axial draw needs 9.64 N (service) / 27.29 N (table); at 45 N draw cap, line-contact Hertz stress is 694 MPa, sleeve unlock force is 19.10 N (`1.5×` eccentric drag, 16.29 N·mm on M3×0.5), nonlinear 9-contact form closure bounds motion to 0.116 mm / 0.808°, and `Ø21.8 mm` fits a `48×25.4×24 mm` (`Ø59.373 mm`) box. Exploratory only; assigned to Takes 81 and 82.

## Take 81 — coaxial tri-roller loaded unlock, cage wedging, and annular ejection

Graft `coaxial-unlock-audit` (`3cb5a25`). [Roller unlock audit](docs/studies/cand-d-roller-unlock/README.md): exploratory; reject the Take 82 rail installation. The inward cage stop rail penetrates the strict R4.60 tail shoulder at DRAW (inscribed R.061 ball). Without rails, the cage walls cannot friction-wedge a free roller at `μ=.23`; a real two-guide-band table-load breakaway equilibrium needs 22.06 N sleeve pull (R.25 chamfer blend hits 1.534 GPa full-line Hertz). Even with a .020 mm recessed V-face, nonlinear 9-contact form closure still bounds motion to .139 mm / .947° with positive V-seat and 45° shoulder reserves, though Take 80's corner-only table peak (59.079 N) misses a 60.919 N single-roller equilibrium and 45 N draw can leave the recessed face unloaded. A 2.437° rock during ejection reaches a parked roller (loaded catch at 2.818°, bounded ≤7.54 N table axial ring force — not a jam). All 8 JSON outputs reproduced byte-for-byte.

## Take 82 — coaxial tri-roller full-Kin packaging inside Ø60 mm

Graft `coaxial-module` (`3cb5a25`). [Coaxial module](docs/studies/coaxial-module82/coaxial-take82.md): exploratory; reject this installation. The covered four-motor stock fits a nominal **Ø59.962 mm** sphere through all strokes and ±15° own yaw, but the cage rail penetrates the strict tail shoulder (R.061 material ball), a fixed ejector bush enters the sleeve (R.080), and the moving ejector crosshead intersects the yaw shaft (R.290 at 1.965 mm stroke). Two straight registered shells also overlap (22.642 mm³ each at LOCK). M3 self-lock is conditional (`μ_min = 0.059`), the single-eccentric-screw (`r = 14.5 mm`) unlock model loses its finite force bound at `μ_g = 0.23` (feedback factor `1.067 > 1`), and there is no independent positive two-sign power-off restraint. All 10 outputs reproduced byte-for-byte and all 24 SHA256SUMS matched.

## Take 83 — coaxial tri-roller v2 mechanics (coaxial centered sleeve drive, slotted end-trunnions, R1.0 blend, positive restraint)

Mechanics Graft. Revise Take 80–81 to eliminate every Take 81–82 mechanics failure: (1) centered coaxial ring-nut / twin-opposed sleeve drive (`e = 0`, zero drawer-effect cocking factor `2μe/p = 0`), (2) roller retention via integral end-trunnions strictly outside the tail mushroom OD with slotted sleeve cheeks outside `|t| ≤ 1.50`, (3) R1.00 mm sleeve transition blend to keep line-contact stress well below 1.0 GPa, (4) positive two-sign mechanical lock detent/stop independent of screw friction, and (5) verify loaded unlock, off-axis annular ejection, and missing-face form closure.

## Take 84 — coaxial tri-roller v2 full-Kin packaging inside Ø60 mm

Packaging Graft. Package Take 83's centered coaxial sleeve drive, slotted trunnion cage, forward-of-hinge ejector crosshead (clearing yaw shaft at `x = -30`), scalloped/slotted sleeve clearing fixed ejector guides, independent positive two-sign power-off restraint, and trimmed neighbor-clearing clamshells strictly inside Ø60.0 mm across all phases and ±15° × ±15° registered yaw pairs.

### Take 83 — mechanics audit of centered coaxial sleeve drive, slotted end-trunnions, and positive power-off dog (exploratory)

- **Graft:** `positive-sleeve` (from `e558dab`). Archive: `docs/studies/cand-d-positive-sleeve/` (11/11 JSON outputs reproduced byte-for-byte; `SHA256SUMS` verified).
- **Outcome:** **Exploratory; centered drive fixes eccentric cocking, but loaded release is not yet established.**
  - **Centered keyed M18 sleeve pull (`e = 0`):** With 45 N applied to the cage (not assumed at the tail) and both guide bands plus unequal antirotation-key reactions included (no equal load sharing assumed), aligned flat-land breakaway is strictly bracketed at **33.82 N** service, **43.17 N** table, and **34.66 N** fault.
  - **Slotted end-trunnion cage:** Revised slots clear the centered tail, cheeks, and journals throughout LOCK, DRAW, UNLOCK, and PARK (does not certify a skewed assembly).
  - **Crowned toe stress:** A 54.42 N loaded contact on the R1.50 toe reaches **1.293 GPa** aligned (0.0169 mm half-width), missing a sub-1 GPa target; skew sensitivity (3.07 GPa at 60 N, 0.25° tilt) remains tracked separately.
  - **Positive two-sign power-off restraint:** The engaged dog holds both torque signs at zero friction, but residual thread torque can require **12.99 N** dog pull and **84.92 N·mm** at the selector before linkage losses, with torque handoff off the last loaded edge unproved.
  - **Retention & tilted ejection:** A 0.020 mm recessed V-face still bounds motion to **0.1434 mm / 1.078°**; exact fixed-pole table peaks are 54.208 N frictionless / 65.941 N dry. Raised park eliminates the Take 81 2.44° roller catch, but a **5.344° rock** loads a lower cheek (optional head flats clear that specific path through 8°; neither a permanent jam nor guaranteed separation follows).

### Take 84 — concentric ring-nut, rail-free cage, and registered two-Kin packaging (exploratory)

- **Graft:** `concentric-cartridge` (from `e558dab`). Archive: `docs/studies/concentric-cartridge84/` (11/11 JSON outputs reproduced byte-for-byte in clean directory; 37/37 `SHA256SUMS` verified).
- **Outcome:** **Exploratory; reject this installation.**
  - **What improved over Take 82:** Listed covered Kin fits a nominal **Ø59.866 mm** sphere; forward crosshead clears the yaw shaft by **1.94 mm**; centered M18 sleeve drive, aligned slotted trunnion/guide paths, and cell-lid/driver service access clear nominally; modeled clamshells, cassettes, and lids **clear each other throughout registered two-Kin yaw (±15° × ±15°) and ejection**.
  - **Remaining blockers:** (1) At +15° own yaw, an **R0.610 mm** ball lies inside both the own tail flange and the ejector screw core. (2) Positive index pin blocks both torque signs at an engaged dwell, but its dry-residual selector withdrawal needs **37.70 N·mm** before yoke feedback vs 25 N·mm continuous / 35 N·mm intermittent, without a proven torque-unload transfer. (3) Full service access remains blocked: the PCB lid hits a foot and the captive nut cannot be extracted through its installed bearing.
  - No Gate 1 evaluation, declaration edit, or candidate promotion.

### Next assigned workstreams (Takes 85–86, exploratory)

- **Take 85 (mechanics):** Sequenced torque-unload handoff (M18 ring-nut back-drives against a fixed hard-stop before dog withdrawal so dog flank normal drops to zero, plus bounded residual-load verification), larger sleeve toe transition radius + adopted head flats (verifying <1.0 GPa aligned and cheek clearance through 8°), and skewed-assembly trunnion/sleeve clearance bounds.
- **Take 86 (packaging):** Relocate/clearance-route the ejector screw to eliminate the +15° own-yaw tail-flange collision (R0.610), integrate Take 85's sequenced torque-unload hard-stop and dog withdrawal within ≤25 N·mm continuous motor rating, clear the PCB lid vs foot and make the ring-nut bearing seat serviceable, while preserving Ø≤60.0 mm and registered two-Kin clearance.

### Take 85 — sequenced pilot-stop dog handoff, R3 crowned toe, head flats, and skewed trunnion bounds (exploratory)

- **Graft:** `sequenced-handoff` (from `412c49c`). Archive: `docs/studies/cand-d-sequenced-handoff/` (9/9 JSON outputs reproduced byte-for-byte; 32/32 `SHA256SUMS` verified).
- **Outcome:** **Exploratory; closes aligned toe stress, skewed trunnion clearances, and M18 handoff torque, but direct-drive dry selector torque remains uncertified.**
  - **Sequenced pilot-stop dog handoff:** A seated pilot gives **≥0.03186 mm** primary-dog clearance for either residual-torque sign. Main M18 gearhead demand is **17.75 / 22.18 / 18.15 N·mm** (service / table / fault; 23.04 N·mm at 45 N) — all under 25 N·mm continuous. A 0.420° shortfall can still leave the dog clear, though actual nut registration (not motor angle) must establish that. Seated dog holds both signs at μ=0; no passive hold once both pins leave.
  - **Selector torque:** Direct-drive dry upper bound is **50.54 N·mm** (2 N combined dormant load) to **65.19 N·mm** (12.94 N), not certifying a 25 N·mm direct drive; at verified guide μ≤0.10 those drop to 9.05 / 23.70 N·mm.
  - **Crowned R3 toe & six head flats:** At 54.43 N, aligned toe stress drops to **0.872 GPa** (sub-1 GPa; 2.59 GPa at 0.25° tilt). Six flats + taper + cheek relief give **≥0.00641 mm** local clearance through 8° in every direction under stated tolerances (does not by itself guarantee ejection).
  - **Skewed trunnion clearances:** All **50/50** pair/phase bounds clear within specified tolerances, including 0.080° journal/sleeve skew and ±0.045 mm endplay.

### Take 86 — shortened ejector, sequenced-stop cartridge, and service-access audit (exploratory)

- **Graft:** `unload-cartridge` (from `412c49c`). Archive: `docs/studies/service-cartridge86/` (16/16 JSON outputs reproduced byte-for-byte in clean directory; 70/70 `SHA256SUMS` verified).
- **Outcome:** **Exploratory; reject this installation.**
  - **What improved over Take 84:** Covered Kin fits nominal **Ø59.876 mm**; own tail flange clears relocated ejector screw by **≥0.268 mm** through ±15° yaw; crosshead clears yaw shaft by **≥1.94 mm**; registered two-Kin ±15°×±15° + ejection sweep has no unintended inter-Kin overlap; **PCB lid clears all four feet** across its full 12 mm withdrawal.
  - **Remaining blockers:** (1) Fixed 5:1 selector ring case and moving stop bridge overlap (R0.175 mm common sphere at 16°). (2) Conditional high-dormant primary/pilot selector demand (24.74 / 24.32 N·mm) slightly exceeds optimistic rated 23.96 N·mm gearhead output, and the revised ejector gear ratio needs **57.60 N·mm** in the dry 35 N comparison. (3) Removing the journal keeper frees the captive nut from the isolated bearing seat, **not** from the assembled Kin.
  - No Gate 1 evaluation, declaration edit, or candidate promotion.

### Next assigned workstreams (Takes 87–88, exploratory)

- **Take 87 (mechanics):** Increase selector reduction/mechanical advantage so dry high-dormant primary/pilot torque drops strictly below **18 N·mm** (≥25% margin under 23.96 N·mm rated output), specify the exact ejector gear/leadscrew ratio keeping the dry 35 N comparison strictly below **23.96 N·mm**, and audit remaining G6 retention/release prerequisites (nut registration sensing, transition hold, tilt tolerance).
- **Take 88 (packaging):** Clear the R0.175 mm stop-bridge vs fixed selector reducer case overlap with positive margin across full stroke, package the upgraded ejector gear/fine-pitch leadscrew strictly under 23.96 N·mm continuous in the dry 35 N case, and give the captive M18 ring-nut a verified extraction path out of the assembled Kin while preserving Ø≤60.0 mm, ≥0.268 mm own-flange clearance, ≥1.94 mm crosshead clearance, PCB-lid withdrawal, and registered two-Kin clearance.

### Take 87 — dry selector & ejector torque budgets, adverse pilot separation, and G6 readiness audit (exploratory)

- **Graft:** `dry-release` (from `ab72f56`). Archive: `docs/studies/cand-d-dry-release/` (7/7 JSON outputs reproduced byte-for-byte; 25/25 `SHA256SUMS` verified).
- **Outcome:** **Exploratory; both dry torque comparisons meet target, while adverse loaded separation and G6 prerequisites remain open.**
  - **7.5:1 selector (12.942 N dormant, dry μ=0.23):** **17.71 / 17.49 N·mm** (primary / pilot) with plain spindle journals (<18 N·mm target, <23.96 N·mm continuous); 13.47 / 13.30 N·mm with rolling spindle supports.
  - **M3×0.35 ejector (68:9 reduction, 0.20 mm aft bearing shift):** **18.57 N·mm** at 35 N dry screw thrust (<20 N·mm target, <23.96 N·mm continuous).
  - **Adverse loaded separation:** 20 N at the ring balances centered −20 N compression, but in a level sideways-shifted table-load branch where the relieved head contacts the pilot, 27.245 N ring force requires **≥41.69 N screw thrust** if the nut floats laterally (defeating a universal 35 N claim, though 41.69 N on the 68:9 M3×0.35 train is still ~22.12 N·mm).
  - **G6 readiness gaps:** Beyond clearing the two remaining internal packaging collisions, independent review still requires nut/pin-depth registration sensing, power-loss retention through the handoff transition, justified pre-alignment, loaded skew/strength verification, and physical escape under the same wrench.

### Take 88 — stepped front receiver, reduced drives, and assembled-Kin M18 nut serviceability (exploratory)

- **Graft:** `stepped-cartridge` (from `ab72f56`). Archive: `docs/studies/stepped-cartridge88/` (20/20 JSON outputs reproduced byte-for-byte in clean directory; 63/63 `SHA256SUMS` verified).
- **Outcome:** **Exploratory; reject this installation.**
  - **What improved over Take 86:** Relocated stop bridge clears the selector reducer case by **≥0.203 mm** through full stroke; 7.5:1 selector and 68:9 M3×0.35 ejector meet dry continuous torque targets (**13.47–17.71 N·mm** and **18.57 N·mm**); **one-piece M18 nut extracts with the stepped front receiver** (≥0.020 mm clearance, exits by 13.72 mm on 36 mm forward pull with both shells installed). Preserved **Ø59.876 mm** covered envelope, own flange/screw ≥0.350 mm, crosshead/shaft ≥1.940 mm, registered two-Kin ±15°×±15° + ejection clearance, and both 12 mm lid withdrawals.
  - **Remaining two internal collisions:** (1) At LOCK, selector 0°, own yaw −15°, the **stop cam intersects yaw sector 1** by 4.160 mm³ (R0.529 mm common ball). (2) Moving **draw yoke intersects the clamshell**. (Also ejector train smallest functional gap is ~0.001 mm before tolerances.)
  - No Gate 1 evaluation, declaration edit, or candidate promotion.

### Next assigned workstreams (Takes 89–90, exploratory)

- **Take 89 (mechanics):** Close the remaining G6 mechanics prerequisites from Take 87: (1) eliminate or bound the laterally floating nut's 41.69 N adverse pilot-contact screw thrust with positive torque margin under 23.96 N·mm across all table-load branches; (2) design overlapping primary/pilot engagement + nut/pin registration sensing so power loss at ANY point in the handoff transition retains both torque signs at μ=0; (3) verify gear-tooth, pin, and bearing strength plus loaded skew bounds.
- **Take 90 (packaging):** Relocate the stop cam stack & guides to clear yaw sector 1 at −15° own yaw, clear the draw yoke vs clamshell interference, widen the ~0.001 mm ejector-train gap to ≥0.05 mm, integrate Take 89's overlapping-handoff / sensing provisions, and rerun the full all-stock + own-yaw + registered two-Kin + service-extraction sweeps targeting zero collisions inside Ø60.0 mm.

### Take 89 — loaded separation, handoff retention, sensing, and cage/component strength audit (exploratory)

- **Graft:** `loaded-handoff` (from `888927b`). Archive: `docs/studies/cand-d-loaded-handoff/` (10/10 JSON outputs reproduced byte-for-byte; 44/44 `SHA256SUMS` verified).
- **Outcome:** **Exploratory; revised ejector improves torque margin, but cage arm stress (3.849 GPa) and 175° handoff gap block G6 readiness.**
  - **Cage load path blocker:** Relieved cage arms require at least **3.849 GPa** axial stress to carry Take 85's table-load witness, regardless of load sharing; the cage load path must be rebuilt before advancing.
  - **Ejection & relay bearing:** Original 68:9 drive needs 22.065 / 21.660 N·mm at 41.692 N; Take 90's 14 mm guide gives conditional 41.365 N / 19.598 N·mm if nut side load ≤0.75 N; supplemental 50T wheel keeps the broader 53.482 N branch under 23.96 N·mm (23.10 N·mm), but its relay bearing bound reaches **44.564 N** against a 38 N static rating (L415). Physical escape across the table-load box remains unproved.
  - **Handoff & sensing:** Both pins seat at 59–60°, but both are clear at **175°** (power loss there leaves neither torque sign retained at μ=0). Direct flange optics and pin-depth witnesses allocate 0.011705 mm error against 0.012 mm (not measured accuracy). Selector overhangs 1.790 / 1.820 mm give 17.975 / 16.325 N·mm dry torque.

### Take 90 — selector re-clock, staggered 50T ejector, and complete 66k/132k-pair Kin contact audit (exploratory)

- **Graft:** `quadrant-selector` (from `888927b`). Archive: `docs/studies/sector-clearance90/` (30/30 generated JSONs byte-identical in clean replay; 123/123 `SHA256SUMS` verified).
- **Outcome:** **Exploratory; clears both Take 88 collisions inside Ø59.9896 mm, but fails zero-collision on a 0.00002597 mm³ primary-pin/flange touch and inherits Take 89's structural blockers.**
  - **What closed:** Stop cam vs sector 1 **≥0.500 mm** across full selector & yaw travel; draw yoke vs shell **≥0.1945 mm**; bridge vs case **≥0.4444 mm**; changed nonworking ejector gaps **≥0.060 mm**; nominal covered **Ø59.989588 mm**; own flange/screw ≥0.350 mm; crosshead/shaft ≥1.940 mm; both 12 mm lid pulls and assembled M18 extraction clear; four flange sensor heads, near/far pin pickups, and 14 mm guide span fit nominally; **132,496 registered inter-Kin pairs** checked with no unintended registered collision.
  - **Remaining items:** (1) 0.00002597 mm³ primary-pin/flange overlap at the −0.360 mm shift; (2) Take 89's 3.849 GPa relieved cage arm stress; (3) L415 relay bearing 44.56 N vs 38 N static rating; (4) 175° zero-retention handoff window.
  - No Gate 1 evaluation, declaration edit, or candidate promotion.

### Next assigned workstreams (Takes 91–92, exploratory)

- **Take 91 (mechanics):** Rebuild the cage load path so roller axial/table-load reactions transfer through thick solid sections or a fixed barrel shoulder with peak stress strictly **≤400 MPa** (eliminating the 3.849 GPa relieved-arm failure), redesign the primary/pilot handoff cam so at least one positive two-sign stop is engaged at EVERY angle from LOCK through UNLOCK handoff (eliminating the 175° zero-retention gap), and verify a ≥80 N static relay bearing rating on the 50T ejector train.
- **Take 92 (packaging):** Package Take 91's rebuilt low-stress cage, overlapping-handoff cam, and upgraded ≥80 N static ejector relay bearing, clear the 0.00002597 mm³ primary-pin/flange chamfer at −0.360 mm, and rerun the full 66k-internal / 132k-inter-Kin contact sweep inside Ø≤60.0 mm targeting zero unintended collisions.

### Take 91 — rebuilt steel cage, captured handoff spacer, and dual 98 N relay bearings (exploratory)

- **Graft:** `captured-cartridge` (from `3092dc7`). Archive: `docs/studies/cand-d-captured-cartridge/` (12/12 JSON outputs byte-identical in clean replay; 63/63 `SHA256SUMS` verified).
- **Outcome:** **Exploratory; steel cage and relay bearings meet sizing targets, while front barrel mortise contact pressure (≥608.85 MPa on 7075 Al), unloaded catch rotation on power loss, and post-pilot lateral support remain open.**
  - **Rebuilt steel cage:** Nominal arm section stress drops from 3.849 GPa to **120.83 MPa**; 3D cage model peaks at **195.01 MPa** (**5.13×** H1025 yield margin). All 50/50 rigid skew checks pass. However, transferring the same witness into the 7075 aluminum front barrel socket requires **≥608.85 MPa** contact pressure even at zero friction.
  - **Captured handoff spacer:** With the spacer captured, at least one pin remains **≥0.2785 mm** into its far bush and stops both torque signs at μ=0 (at 175° both pins clear only after deliberate release). The revised catch resists keeper lift, but nothing independently prevents its unloaded rotation on power loss.
  - **Dual NSK 692 relay bearings (98 N static each):** **2.20×** the old 44.564 N bound and **2.39×** the revised 41.033 N bound. Post-pilot same-wrench case still lacks 26.9 N lateral support at the ring; full-box physical escape remains unproved.

### Take 92 — captured-transfer packaging, zero pin collision, and 70k/142k-pair contact audit (exploratory)

- **Graft:** `captured-transfer` (from `3092dc7`). Archive: `docs/studies/captured-transfer92/` (34/34 JSON outputs byte-identical in clean replay; 137/137 `SHA256SUMS` verified).
- **Outcome:** **Exploratory; clears the last geometric pin collision inside Ø59.9896 mm across 70,876 internal and 142,129 registered inter-Kin pairs, while inheriting Take 91's 608.85 MPa mortise contact pressure and unproved power-off catch rotation.**
  - **Geometric & drive closure:** Primary/flange clearance is **0.057408 mm** at −0.360 mm; 50/50 rigid cage clearance checks pass; dual 98 N relay bearings fit with dry ejector torque **15.290 N·mm** (35 N) / **23.205 N·mm** (53.482 N); nominal covered sphere **Ø59.989588 mm**; **70,876 internal pairs** audited and **zero unintended collisions found among 142,129 registered inter-Kin pairs**; all Take 90 clearance minima, both 12 mm lid pulls, assembled M18 extraction, and sensor reserves retained.
  - No Gate 1 evaluation, declaration edit, or candidate promotion.

### Next assigned workstreams (Takes 93–94, exploratory)

- **Take 93 (mechanics):** (1) Replace the 7075 Al front barrel mortise seat with a **17-4PH H1025 / hardened 4140 steel insert** (and/or wider bearing land) so peak mortise contact pressure has ≥2× bearing-yield margin (eliminating the ≥608.85 MPa 7075 blocker); (2) add a **positive mechanical catch detent / non-backdrivable lock** preventing unloaded catch rotation on power loss at μ=0; (3) bound post-pilot ejection separation cleanly so we can judge readiness for a formal revision decision + independent retention & originality reviews.
- **Take 94 (packaging):** Package Take 93's steel front-barrel mortise insert / widened land and positive anti-rotation catch detent inside Ø≤60.0 mm, verify mass delta stays within the provisional budget, and rerun the full 70k-internal + 142k-registered-inter-Kin contact sweep and service extraction checks.

### Take 93 — deepened dovetail front mortise, 17-4PH H1025 barrel insert ring, and zero-slope positive deadbolt (exploratory)

- **Graft:** `take93-mortise-detent` (from `5faafd5`, executed directly after the prior mechanics child VM became unreachable). Archive: `docs/studies/cand-d-mortise-detent/` (3/3 JSON outputs byte-identical in clean replay via `bash reproduce93.sh`; 8/8 `SHA256SUMS` verified).
- **Outcome:** **Exploratory; eliminates the >=608.85 MPa Station 1 mortise contact-pressure blocker and adds a Q85-compliant zero-slope positive deadbolt against unpowered catch rotation, while handing frozen geometry to Take 94 for full 3D packaging and leaving post-pilot 26.9 N lateral support open.**
  - **Deepened dovetail mortise + 17-4PH H1025 insert ring (`mortise93.py`):** Deepening Station 1's dovetail rib from `y_top = 9.96 mm` (0.26 mm engagement) to `y_top = 10.55 mm` (`hw = 2.35 mm`, same `hx = 0.60 mm`, preserving 0.35 mm outer barrel wall) drops `div=3` convex-relaxation minimum necessary normal pressure **5.53x** from **608.85 MPa** to **110.10 MPa** (**9.08x** vs 17-4PH H1025 yield; **4.57x** vs 7075-T6). Widening axially to `hx = 1.10 mm`, `hw = 2.50 mm` drops it **17.12x** to **35.57 MPa** (**28.12x** vs 17-4PH H1025; **14.14x** vs 7075-T6). A `7.60 mm` 17-4PH H1025 front insert ring (`x in [-16.10, -8.50]`, `r in [9.70, 10.90]`) adds **+2.945 g** and transfers `32.53 N` radial / `14.81 N` tangential / `89.75 N*mm` overturning into the outer 7075 structure at **0.488 MPa**.
  - **Zero-slope positive deadbolt interlock (`detent93.py`):** A rigid `0.80 x 1.00 x 1.20 mm` 17-4PH H1025 blocking lug on the parked ejector crosshead (`r = 9.50 mm`, `0.0 deg` flank, `0.05 mm` gap / `0.30 deg` free play) produces **0.0 N** axial backdrive at `mu = 0`, physically preventing an unpowered coasting selector from reaching the `120-175 deg` key-withdrawal ramp and preserving Take 91's captured-spacer two-sign `mu = 0` hold (`>=0.241-0.2785 mm` far-bush engagement). At `75.0 N*mm` proof torque: **6.58 MPa** shear (**87.7x** SF), **8.22 MPa** bearing (**121.6x** SF). Deliberate unlock commands a `0.90 mm` ejector pre-stroke. Uses no spring-closed latch, magnet, or SMA.
  - **Open items:** Take 94 packaging clearance + 70k/142k sweep of Variant A/B mortise, steel ring, and crosshead lug inside `Ø <= 60.0 mm`; post-pilot `26.9 N` lateral-support deficit in the full adverse table-load wrench box; formal promotion sequence not yet started (run 12 remains the latest official result).

### Take 95 — 6D post-pilot dynamic escape & 3D mesh recontact audit across full table-load box (exploratory)

- **Graft:** `take95-postpilot-support` (from `093c123`, run in parallel while Take 94 packages Take 93). Archive: `docs/studies/cand-d-postpilot-escape/` (1/1 JSON byte-identical in clean replay via `bash reproduce95.sh`; 4/4 `SHA256SUMS` verified).
- **Outcome:** **Exploratory; resolves the post-pilot 26.9 N lateral-support question by verifying 128/128 clean 6D escapes (0 recontacts) once the pin tail clears `x = 0` at `x_guest = 6.76 mm`, still `0.74 mm` before ejector end-of-stroke.**
  - **Pilot-support span & taper assist (`postpilot95.py`):** In `head92`, `guest tri-flat pin` extends to `x = -6.76 mm` (`r_max = 4.60 mm` through `-6.71 mm`) while `pilot` spans `[-2.00, 0.00] mm`; thus at `x_guest = 3.60 mm` the pin is still guided by the pilot. A `30-45 deg` rear chamfer turns final lip contact into `+0.301` to `+0.544 N/N` outward `+X` assist at `mu = 0.23`.
  - **Full 64-corner 6D wrench-box sweep (`F_ring = 27.25 N`, `m = 70 g`, `I = 2.52e-5 kg*m^2`, exact 3D Manifold collision vs `pilot`, `rail-free cage`, `V plate`, `barrel`):** **64/64** corners escape cleanly at `mu = 0.00` (`min_gap = 0.1759 mm`, `max_tilt = 7.19 deg`) and **64/64** at `mu = 0.23` (`min_gap = 0.2365 mm`, `max_tilt = 7.19 deg`), with **0 recontacts**.
  - No Gate 1 evaluation, declaration edit, or candidate promotion; awaiting Take 94 packaging before deciding on formal revision decision + independent retention/originality reviews.

### Take 94 — 3D packaging of Take 93 mortise/deadbolt hardware & actual-mass (137.57 g) coupled load audit (exploratory)

- **Graft:** `take94-mortise-packaging` (from `4e46aca`, run directly after the prior packaging child session went idle). Archive: `docs/studies/captured-transfer94/` (1/1 JSON byte-identical in clean replay via `bash replay94.sh`; 4/4 `SHA256SUMS` verified).
- **Outcome:** **Exploratory; all Take 93 hardware packages cleanly inside `Ø59.989588 mm` with zero overlaps, AND the audit catches a pre-promotion actual-mass blocker: at the true `137.57 g` packaged mass (`134.62 g` Take 92 ledger + `2.95 g` Take 93 hardware), cage (383 MPa), mortise (216/70 MPa), and relay bearings (1.89x) still pass, but dry ejector torque hits `29.20 N*mm` vs the `23.96 N*mm` 0615 rating (max mass for current ratio is `78.52 g`).**
  - **3D packaging (`verify94.py`):** Deepened Station 1 dovetail has **0 overlaps** (`min_gap = 0.8025 mm` to selector); corner reaches `r_max = 10.833 mm` (`0.067 mm` ligament), so curving the top arc to `r = 10.55 mm` is needed for a uniform `0.35 mm` steel wall. 17-4PH insert ring adds `+2.943 g` with **0 change** to exterior silhouette (`Ø59.989588 mm`, 142,129 registered inter-Kin pairs preserved). Zero-slope crosshead deadbolt lug (`0.0075 g`) has **0 overlaps** across `PARK`, `PRE-STROKE (-0.90 mm)`, and `EJECT (+8.10 mm)` (`min_gap >= 1.00 mm`).
  - **Next assigned workstream (Take 96):** Close the `137.57 g` actual-mass ejector, selector, and yaw-drive torque budgets (e.g., higher ejector reduction / finer pitch or higher-rated gearhead, plus curved-top `r = 10.55 mm` mortise check) before initiating Q101 + `cand-d v8` promotion.

### Take 96 — full actual-mass (137.57 g) closure: curved-top mortise, 10:1 ejector drive, and 128-corner 6D escape (exploratory)

- **Graft:** `take96-actual-mass-closure` (from `e2a38ee`). Archive: `docs/studies/cand-d-actual-mass-closure/` (1/1 JSON byte-identical in clean replay via `bash reproduce96.sh`; 4/4 `SHA256SUMS` verified).
- **Outcome:** **Exploratory; closes Take 94's actual-mass (`137.57 g`, `W = 1.3491 N`) ejector blocker and curved-top mortise wall ligament while preserving 128/128 clean 6D post-pilot escapes.**
  - **Curved-top Station 1 mortise (`r_max = 10.550 mm`, uniform `0.350 mm` 17-4PH H1025 wall):** At full `137.57 g` load, `div=3` min necessary pressure is **299.22 MPa** (Variant A, `hx = 0.60`, **3.34x** H1025 yield) or **97.48 MPa** (Variant B, `hx = 1.10`, **10.26x** H1025 yield).
  - **Actual-mass dry ejector drive (`F_ring = 36.57 N`, `F_screw = 67.48 N`):** Raising ejector reduction from `7.56:1` to **`10:1`** brings dry torque from `29.20 N*mm` down to **22.06 N*mm** (`M3x0.35`) / **21.85 N*mm** (`M3x0.25`) — inside the **23.96 N*mm** 0615/06-1 continuous rating.
  - **Actual-mass 6D post-pilot escape (`137.57 g`, `F_ring = 36.57 N`):** **64/64** clean escapes at `mu = 0.00` (`min_gap = 0.1827 mm`) and **64/64** at `mu = 0.23` (`min_gap = 0.2224 mm`), **0 recontacts**.
  - Ready to verify actual-mass selector/yaw drives & prepare the formal Q101 revision decision + `cand-d v8` promotion sequence (run 12 remains the latest official result).

### Take 97 — full actual-mass (137.57 g) drive-ratio & G4 simultaneous peak-power closure (exploratory)

- **Graft:** `take97-full-drive-power-closure` (from `291b477`). Archive: `docs/studies/cand-d-full-drive-power/` (1/1 JSON byte-identical in clean replay via `bash reproduce97.sh`; 4/4 `SHA256SUMS` verified).
- **Outcome:** **Exploratory; closes all four actual-mass (`137.57 g`) drive torque budgets (2x sleeve, 15:1 selector, 10:1 ejector, 11.33:1 yaw) and the G4 simultaneous peak-power budget (`14,250 <= 26,640 mW`, 1.87x margin).**
  - **Drive ratios at `137.57 g` (`W = 1.3491 N`, vs `23.96 N*mm` 0615/06-1 rating):** Sleeve (2x ratio): `17.44 / 21.80 / 17.83 N*mm` (service/table/fault); Selector (`15:1`): `13.24 / 17.41 / 19.28 N*mm` (rolling/plain/all-mesh); Ejector (`10:1`): `22.06 / 21.85 N*mm`; Yaw (`102:9`): `217.24 N*mm` output vs `51.27 N*mm` 1-unit cantilever lift (`4.24x` margin).
  - **G4 peak power:** `14,250 mW` all-simultaneous peak vs `26,640 mW` rated continuous discharge (`1S 240 mAh 30C` LiPo, `1.87x` margin).
  - All major exploratory blockers from Takes 81–97 now have verified quantitative closures at the true `137.57 g` mass inside `Ø59.9896 mm`; ready for the formal Q101 revision decision and `cand-d v8` promotion sequence (run 12 remains the latest official result).

### Take 98 — forward-key catch stop and 9.964:1 ejector train packaging (exploratory)

- **Graft:** `archive-takes98-99` (from `80013fa`; source archive from packaging session `25f59925`). Archive: `docs/studies/forward-key98/` (22/22 JSONs byte-identical across two clean replays; 199/199 `SHA256SUMS` verified).
- **Outcome:** **Exploratory; forward key does not provide installed power-off retention; 9.964:1 ejector train packages inside Ø59.989588 mm (137.540 g) with tight cell-cassette clearance.**
  - **Catch stop & forward pre-stroke:** Straight finger hits lock bushing; routed key stops catch after `1.51°` only while crosshead is held (unpowered screw can withdraw key, independent selector still reaches `121°` ramp). Moving host ring aft clears key at `+0.944 mm` before guest boss contact at `+1.150 mm`, cutting guest throw from `7.50` to `6.95 mm` and blocking assembled M18 extraction.
  - **9.964:1 ejector train:** Both signed dry-load bounds drop below `23.96 N*mm` (`23.266` / `23.016 N*mm`), requiring bearing-seat relief and leaving `0.0156 mm` to cell cassette.
  - **Sweeps:** Both lid pulls and `50/50` rigid cage checks pass; `73,153` internal pairs audited (`660` contact/unresolved) and `146,689` registered inter-Kin pairs have zero unintended collisions.

### Take 99 — quasistatic tabletop separation, μ=0 retention, actual-mass drives & Variant B FE (exploratory)

- **Graft:** `archive-takes98-99` (from `80013fa`; source archive from mechanics session `709fe37b`). Archive: `docs/studies/static-release99/` (8/8 JSONs byte-identical in clean replay; 241/241 `SHA256SUMS` verified).
- **Outcome:** **Exploratory; keep G6 failed. The packaged Take 98 coaxial tri-roller route cannot guarantee quasistatic tabletop separation or two-sign power-off retention at `137.7 g` (rejects this revision, not every Ø60 mm design).**
  - **Quasistatic separation:** Centered axial-only path clears through `6.95 mm`, but after pilot exit an allowed `137.7 g` tabletop wrench requires `63.70 N` lateral support while `20 N` compression supplies only `4.60 N` dry (**59.10 N unsupported**; `63.70 N` at `μ = 0`). Actual `8.53°` taper resists dry exit while touching; steeper taper gives nothing after contact ends. No velocity credit.
  - **Power-off retention:** Pilot keeps `0.315 mm` nominal far-bush overlap at `125.74°`, but at `μ = 0` **2.697 free screw turns** clear the forward key before ring contact, permitting catch and pin release without a positive authorization stop.
  - **Actual-mass (`137.7 g`) drives:** Against `23.96 N*mm`, table sleeve bound is `26.95 N*mm`, selector primary/pilot `21.39/19.56 N*mm`, packaged ejector `23.28/23.03 N*mm` (`24.78/24.52 N*mm` with added nut load).
  - **Variant B joint FE:** Best-case bronze/steel pressure `40.32–43.02 MPa` (`7.82 MPa` steel/7075 tenons), but assigned-load FE peaks hit **690 MPa** H1025 steel, **361 MPa** C95400 bronze, and **81 MPa** 7075 aluminum (steel and bronze miss `2×` yield comparison).

### Take 100 — 2-motor desmodromic concentric-dwell 3-dog + 45° open-funnel coupler (exploratory)

- **Graft:** `take100-desmodromic-package` (from `411b640`). Archive: `docs/studies/cand-d-desmodromic-3dog/` (`take100.py`, `take100.json`, `README.md`, `reproduce100.sh`, `SHA256SUMS`; `TAKE100_REPLAY_OK`).
- **Outcome:** **Exploratory architectural pivot passes all first-order 3D packaging, mass, retention, drive, stress-screen, and G4 power checks with wide margins; handing to independent Take 101 adversarial mechanics and 3D packaging audits.**
  - **Package & collisions:** `66.841 g` (`0.6555 N`), max enclosing sphere **`Ø49.053 mm`** across `±15°` yaw (`10.95 mm` below Q12 `60 mm`), **`0.000000 mm³`** across all `816` internal/coupler pairs (`θ = 0..90°`) and registered two-Kin yaw (`-15°, 0°, +15°`).
  - **Retention & release:** Exact `θ ∈ [0°, 15°]` concentric dwell (`dr/dθ = 0`, `0.0 N·mm` guest-wrench cam torque at `μ = 0`, 3-fold balanced CoM), `108:1` single-start `4.764°` self-locking worm (`μ = 0.12` & `0.23`), zero springs/magnets/SMA (Q85). Dry loaded dog retraction margin **`7.23×`** (`607.52 / 84.07 N·mm`), loaded ejection margin **`2.01×`** (`54.40 / 27.11 N`), `45°` open-funnel self-release `+0.5445 N/N`, yaw margin **`9.11×`**, G4 power `6,420 ≤ 26,640 mW` (`4.15×`), stress screens `≥4.4×` yield.

### Take 101a — adversarial desmodromic mechanics audit (exploratory)

- **Graft:** `take101a-desmodromic-mechanics`, based on `883ba8cce7b3dd684fd0cdfbb5955a6d668a7421` with `--clone-ignored .toolchain`. Fresh mount succeeded; weak GLIBC warning was nonfatal. No commits, pushes, PRs or Gate runs.
- **Scope:** Take 100 replay plus seven independent mechanics outputs, exact checksums and clean-directory reproduction. Masses 66.841 and 80 g, all six independently signed tabletop wrench components, quasistatic only. Archive directory: `docs/studies/desmodromic-mechanics101a/`.
- **Retention:** Ideal concentric frictionless contact has zero ring torque, but computed track is absent in actual stock. At fixed ring 0° all three dogs have a continuous 1.350 mm free radial path past the 1.300 mm shoulder; 1° tilt admits positive 0.017455 N/N shoulder-driven outward force. Worm criterion μ > 0.083333 is met at 0.12–0.23, not at zero; actual smooth worm and wheel are separated by 0.100 mm.
- **Loaded unlock:** 64-corner relaxed dry contact solves require up to 70.296/84.135 N·mm (66.841/80 g, assigned minimum-normal allocations). Direct side-load alternatives reach 394.822/472.550 N·mm vs 607.520 N·mm *ideal* capacity; no installed torque transfer or upper bound on compatible loads.
- **Separation:** Flange alone cannot bridge opposing bore walls; cone and slot tips do interfere on tilted paths. Lead-in persists to 3.70 mm; terminal tip clears mouth at 5.20 mm; a 5.50 mm pusher with 0.05 mm initial gap gives 5.45 mm centered travel. With 20 N compression the terminal dry lateral deficit is 26.319/32.406 N. Both a crowned flange and a 1.00 mm direct-dog funnel fail final wrench equilibrium. Independent load handoff or explicitly unloaded release needed.
- **Strength:** Assigned-traction maxima over three meshes: 36.02 MPa H1025 dog, 10.96 MPa guest, 832.28 MPa steel slot lip (nonconverged), 25.88 MPa 7075 chassis. A +0.55 mm shifted slot coupon drops to ≤45.72 MPa but collides with unchanged guest/cam. Conditional 80 g bronze cam and simple-bore worm line-contact VM screens give 418.05/177.26 MPa vs 110.5 MPa; contact geometry is absent, not qualified. No installed 2× joint margin.
- **Disposition:** Do not promote Take 100's retention, loaded separation or strength claims. No formal Gate or family-wide rejection.

### Take 101b — complete desmodromic package, registered collision and service audit (exploratory)

- **Graft:** `take101b-desmodromic-pack` from `883ba8c`; manual audit only, no commit, push, PR, Gate or promotion. Deliverables in `docs/studies/desmodromic-pack101b/`. Graft created an isolated checkout with the pinned toolchain; weak GLIBC version warning did not impede the run.
- **Covered package:** 69 named stocks, 73 connected solids; **56.8175268561 g** nominal model BOM, not weighed or physically assemblable. **Ø59.5924875037 mm** continuous minimum single sphere over all cam and yaw motion; **0.4075124963 mm** diameter reserve. Same electronics allowance as Take 100 would give **59.859250864 g** with no double-counting.
- **Mechanisms:** real blind captured dog tracks and opposed ejector face crowns, 108T rolling-envelope worm wheel/1-start thread, 16:16 bevels, bearing lands and thrust collars, 12:1 Z-axis yaw train, 3×45° V-keys, covers, PCB/cell and sensor stock. Desired pairs have finite two-sign phase stops with the driver held, but 0.625° cam gives a separate **0.00028731 mm³ wheel/bevel interference**. No power-off, tooth strength, shock, torque or loaded contact rating follows.
- **Adversarial sweeps:** 316,710 internal pair-poses yield 29 positive-volume pairs including terminal/harness overlaps; 1,928,205 registered pair-poses yield 8. Own tail plate enters its cover by **22.32258 mm³**; with registered tail, guest/host upper covers intersect by **40.88889 mm³** at −15° guest yaw. Even straight PARK has **5.11294 mm³** guest cover/host funnel interference. Whole-interval conservative envelopes retain all between-station candidate pairs.
- **Assembly:** both covers and front cassette are blocked; cell pull clears only with covers/lead absent. Completed face crowns block axial insertion of the one-piece fork in either direction. No working assembly/service sequence demonstrated. Two empty-output replays agree on eight JSONs and the named GLB.

### Take 102b — seated desmodromic package, continuous registration and service (exploratory)

- **Graft:** `take102b-desmodromic-clean` from `7b08990590056676a7a162d7af5cb0bf99b118f8`. Graft created a fresh isolated checkout; weak GLIBC version warning and copy fallback without reflinks were non-blocking. Study: `docs/studies/desmodromic-clean102b/`. No commit, push, PR, Gate or promotion.
- **Package:** 85 stocks / 89 connected solids; nominal modeled mass **66.58171910659334 g** (+9.76419225046 g). Continuous enclosing sphere **Ø59.640000000000015 mm**. Keyed steel track; bolted C95400 six-millimeter face; 2 mm pins, reentrant stud, shifted dog slots, split ejector pins, seated wiring/electronics and two-bolt chassis tie.
- **Fit:** zero positive-volume classes at the study tolerance in **481,950 internal** and **29,261,250 registered** pair-poses. The wheel/bevel is continuously separated by ≥0.76030 mm; own tail/lids by ≥0.030 mm. Continuous registered check covers all 7,225 pairs, including the intended zero-gap ejector/guest contact plane. Internal interval boxes retain 448 potential pair classes including intended contacts; sampled zero is not a continuous internal proof.
- **Service:** four cover bits/screws clear, both lids clear opposite Z pulls, then the lead, cradle and cell clear. Pinless fork installs from the +X end of the complete rotor; both radial followers install. Reversible full-stock bench tree has no trapped leaf. Tool torque, fastener preload, wiring life and toleranced builds untested.
- **Mechanics:** assigned actual-receiver slot peaks **31.45/30.62/38.16 MPa**; shoulder contact sign remains inward under +1° tilt. Assigned steel pin line VM **308.74 MPa (3.24×)**, not an all-load margin. **Rated full-face worm flank 199.91 MPa > 110.5**, despite Lewis root 66.67 MPa. Nominal geometry fixes the original conflicts, not the rated tooth or installed retention/load path.
- **Replay:** two empty-output runs matched **12 JSONs + PARK GLB** byte for byte. Archive and per-study SHA256SUMS included. No installed strength, self-locking, release or fabrication claim.

### Take 102a — mechanics verification on final 66.582 g Take 102b package (exploratory)

- Archived in `docs/studies/desmodromic-verify102a/`: real closed track stops dog at `0.055 mm`, `-3°` undercut stays inward-facing at `1°` tilt, worm self-locks across all `31/31` phases for `μ = 0.12–0.23` (`μ_req ≤ 0.1065`), dry unlock `58.89/78.85 N·mm` (adverse `409.41` vs `607.52 N·mm` = `1.48×`), FE peaks `38.10` slot / `54.77` dog / `14.19` shoulder / `23.99 MPa` frame, `199.91 MPa` bronze flank screen, centered sweep clear through `5.45 mm` with explicit external-support boundary at `≥ 5.20 mm`.

### Take 103 — Formal `cand-d v9` promotion & clean-tree Official Gate 1 Run 14 (G1–G8 pass)

- **Graft:** `v9-promotion` (from `634ef2a`, `feat/cand-d-coupler-first`).
- **Commits:** `89f8934` (Q103 decision), `041beb5` (frozen `cand-d v9` declaration `61a6928fc22a...`, `dossier-v9.md`, `declaration-v8.json` archive), `c2682a5` (independent `retention-review-v9-r1.md` and `originality-review-gate1-v9-r1.md`, both `outcome: pass`), plus Official Run 14 (`results/gates/gate1-v1/run14-c2682a5-ReleaseSafe.json`, `working_tree_dirty: false`) and Q104 disposition.
- **Outcome:** **Official clean-tree Gate 1 PASS (G1–G8)** for `cand-d v9` (`66.582 g`, `Ø59.6400 mm` covered continuous sphere / `59.527 mm` declaration body diagonal, `0` overlaps across `481,950` internal & `29,261,250` registered poses, `6,420 ≤ 26,640 mW` G4 power, passive unpowered retention without springs/magnets/SMA). All five Gate 2/3 limitations remain explicitly recorded in `declaration.json`, `retention-review-v9-r1.md`, and `Q104`.
