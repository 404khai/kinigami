# Take 102b — covered desmodromic package

**Result: exploratory.** The revised stock fits, has no detected nominal intersection on the two all-pairs grids, and has a reversible geometric assembly sequence. **The wider wheel does not meet the specified rated-torque flank comparison.** The steel follower clears 2.5× only under the stated assigned load and contact-length assumptions. Do not promote the package as mechanically qualified.

## Package and geometry

| Quantity | Result |
|---|---:|
| Nominal modeled mass | 66.58171910659334 g |
| Change from 101b | +9.764192250461456 g |
| Continuous single-sphere diameter, lower / upper | 59.640000000000000 / 59.640000000000015 mm |
| Diameter reserve to 60.0 mm | 0.360 mm |
| Named component stocks / connected solids | 85 / 89 |
| H1025 track plate / C95400 wheel | 4.316621 / 11.442364 g |

This is the mass of the actual **CAD inventory**, not a scale reading or a maximum as-built mass. Per-stock mesh volumes, material densities and two 2.5 g motors plus one 6.5 g cell are in `package.json`. IC packages and wires are geometric allowances; thread forms, solder, adhesive films, insulation terminations and unmodeled commercial internals are not weighed. The lower sphere bound comes from nonnegative support weights; the upper bound covers every modeled rigid vertex over the full rotation arcs and prismatic strokes, using a single center near (0.80, 0, −0.25) mm. The enclosure is a clipped, hollow PA clamshell with real connector/yoke openings, not a sealed sphere.

The 108T C95400 blank spans x = −9.41…−3.41 mm with generated worm clearance and actual tooth stock, not a 6 mm smooth annulus. The new worm center is x = −6.41, z = 15.00 mm; the 16:16 miter pair meets at y = 10.10 mm. The blind opposed-wall cam plate is separate steel, indexed into the bronze rim by three lugs and retained by three flush axial screws between the tracks. The Ø2.00 mm steel dog pins work in those tracks. Each ejector cross-follower is a separately installed radial pin; the two face crowns remain closed in operation. D flats, bushes, split head and pivot caps, chassis tie, keyed lid seats, PCB stands, lead runs, tray rails and the rear-mounted fork guide are modeled. Joint fits and clamp preloads are not rated.

## Collisions and fit

| All-pairs check | Pair-poses | Broad-phase candidates | Positive pair types |
|---|---:|---:|---:|
| Internal, 135 poses | 481,950 | 52,808 | 0 |
| Independently registered guest, 4,050 poses | 29,261,250 | 72,150 | 0 |

Host cam covers PARK, dwell, retraction, take-up and ejection over 0…90°, including intermediate stations. Both bodies have five independent yaw stations over ±15°; the registered grid includes six independent guest actuator phases. Registration holds the guest *tail*, not its chassis, at the socket. Its prescribed axial motion follows the host after 0.05 mm take-up; this is an evaluator pose family, not evidence a free guest follows it. Volumetric detection is >1e−7 mm³ with 1e−8 mm AABB tolerance. No pair exemption for touching hardware, gears, wires or covers.

* **Prior wheel/bevel clip:** 0.76248 mm smallest sampled gap; ≥0.76030 mm by independent full-rotation containing solids.
* **Own tail/cover:** ≥0.030 mm over continuous ±15° yaw against either half, using vertex-speed and midpoint distance bounds. This is a certified lower bound, not the closest measured distance.
* **Registered covers:** every guest cover clears the entire host by ≥0.19999999 mm along X for the continuous pose family. For all 7,225 host/guest pair identities, continuous axial supports separate 7,201; the remaining 24 are checked by projected finite-translation tests, a swept idler cylinder, radial bounds on rotating stock, or the exact fork/guest contact plane. No intended axial penetration required. See `axial.json` and `registered_continuous.json` for the residuals, self-tests and numerical floors.
* **Internal intervals:** conservative swept boxes retain 448 pair identities in 51,212 pair-cells, including permanent seats and real working pairs. These are not observed collisions. Outside the separately bounded cases the sample grid is **not** proof of zero intersection at every intermediate angle.
* **Working clearances:** smallest sampled gaps in mm: worm/wheel 0.00688049; miter 0.02433473; yaw gear stages 0.02239668 / 0.02189438; dog/steel slot 0.05274116; either ejector pin/face crown 0.05671213; worm journal/bush 0.02496989. Sub-7 μm worm clearance is a nominal fit risk, not a tolerance budget. Held-input perturbations produce finite two-sign overlaps on all four gear meshes. Forced working-stop probes are not friction or load measurements.

## Assembly and service

1. Withdraw the four cover bits and screws along +Z. Remove upper lid along +Z and lower lid along −Z; the other stock remains installed.
2. Disconnect the cell lead along +Y, then withdraw the cradle and cell along −Z. The PCB and its electronics remain in place during cell service.
3. On the bench, install the pinless fork into the **completed** rotating cassette from the +X end (withdrawal +X, insertion −X). Install the two opposed service pins radially at PARK. The −X withdrawal alternative through the steel plate is still blocked; it is not required.
4. For all other stock use the explicit partition tree in `pulls.json → physical_sequence → bench_tree`. At each node move the listed subassembly relative to the listed remainder, then separate each on the bench. Reverse to assemble. Nine prefix removals plus a tree terminating in 63 single parts or declared procurements, no trapped leaf. Procurements keep the motor shafts with their motors, the crowns/straps/rear journal together, mounted sensors with their carriers and PCB packages with the board.

This tests the entire straight translation, not a few snapshots: clip projected front/back mesh triangles on a BVH and compare affine depths over their common interior. Full pull to infinity covers the finite extraction distance. Screw axes are constrained relative to seated stock; cover bits have actual shank/socket models. No claim for thread rotation, snap/press forces, adhesive cure, connector pin durability, hand access at every subassembly operation, harness bend life or toleranced assembly. The nominal seats do not establish motor clamp or frame anchorage strength.

## Mechanics — what changed, what the numbers mean

| Requested change | Evidence on revised stock | Limit |
|---|---|---|
| −3° guest shoulder | Reentrant shoulder and matching dog toe. 15 working-band shoulder triangles have projected signed slopes −3.000…−2.828°; even an adverse +1° leaves ≤−1.828°. | Local frictionless contact sign only, not installed retention, angular dwell or guaranteed release. |
| 0.55 mm lip change | Slots shifted axially inward to x = −13.90…−12.05 mm, with matching neck/recess, relieved pin passages and retained front lip. Assigned-traction H1025 whole-female-head tetrahedral peaks **31.45 / 30.62 / 38.16 MPa**, all below 50 MPa. | Same assigned 80 g / 3.4 mm origin witness as 101a. Rear face ideal clamp; not a contact solve or converged installed peak. |
| Steel track / Ø2 mm pin | Conditional steel-on-steel line contact: 17.980 N, 2.02 mm length, R′=1.00 mm, centerline VM **308.74 MPa**, H1025 yield ratio **3.24×**. | Not an unconditional >2.5× margin: the parallel 102a mechanics study reports 622.51 MPa under a different direct-side one-pin assignment on the 66.299 g predecessor. |
| 6 mm C95400 wheel | Rated 607.52 N·mm: optimistic full-face Lewis **root** screen 66.67 MPa, full-length Hertz **flank** VM **199.91 MPa**, against **110.5 MPa**. | 6 mm × 1.5 mm = 9 mm²; the line screen needs **29.46 mm²**. Even the physical X span inside the Ø3.5 worm OD is at most 2.4495 mm; if effective L equals that projected span, the screen is 312.88 MPa. Projection is not an observed contact trace. |

The full-face assumed contact would meet 110.5 MPa only at ≤185.62 N·mm with its other assumptions held constant. This is **not** an allowable torque or a proposed silent derating. A different tooth/contact architecture or independently established working patch and load is needed. The 102a direct-side/dwell findings refer to the same active profiles, not a replay here of its separate solver. This package provides no installed 2× strength, fatigue life, power-off lock, passive release, shock rating, manufacturing or Gate evidence.

## Independent replay

Use Linux/x86-64, CPython 3.10.12, GCC 11.4, GNU sha256sum/taskset, and the pinned packages in `requirements.txt`. With those packages on the Python path, run:

```sh
./replay102b.sh /path/to/empty-output
sha256sum -c SHA256SUMS
```

The replay regenerates 12 JSON files and the named PARK GLB and checks `RESULTS.sha256`. Two distinct empty output directories matched byte for byte. `pull.cpp` is built in a temporary directory, not shipped as a binary. All coordinates use millimetres, the GLB uses metres, stress uses MPa. No commit, push, PR, Gate, promotion, or preregistration change.
