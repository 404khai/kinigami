# Take 101b — desmodromic coupler: solid packaging and assembly audit
**Label: exploratory. Base: 883ba8cce7b3dd684fd0cdfbb5955a6d668a7421.** This fitted alternative stays inside the 60.0 mm geometric envelope, but is **not assemblable or free of collisions as drawn**. No Gate, declaration, acceptance, hardware measurement or promotion.

## What is actually packaged
Engineering axes and all source dimensions in mm. Host socket opens toward −X. Tail Z-axis yaw pivot at (15.30,0,0); no rotation about a misoriented X bearing. GLB is the named PARK assembly in metres; hide covers in a mesh viewer. JSON and source are the metrology, not the rendering.

- **Dog track:** three radial steel dogs slide in straight sleeve slots at 0/120/240°. Each Ø1.20 axial follower enters a blind slot in a bronze plate, not a radial pin aimed at an empty rim. Slot center radius is dog-tip radius +3.05, hence 8.55…10.45. Dwell 0…15°, retract 1.90 over 15…45°, hold through 90°. Paths extend −3…93° with rounded closed ends; the three 96° windows do not exchange followers. The slot tool radius is 0.645, minimum nominal inner web 0.255 (before tessellation), backing floor 0.35, axial pin insertion 0.93, end clearance 0.11. No springs.
- **Ejector:** two separate opposed, periodic, machined axial end-face crowns with two exterior connecting straps and an inner transverse fork. Opposing pins Ø0.94 and a two-cheek axial slide drive either sign; the inactive part of each 180° period returns the axial profile. PARK x = −2.48 at the follower. Commanded 0…5.50 mm over 45…90°, not a stroke inferred from a plane. At seven phases all 42 forced ±0.12 mm dog motions and 14 forced ±0.20 mm fork motions intersect their respective stop walls with the cam held. This shows both walls are present; no strength, dynamical follower contact or permission to release follows. Piecewise-linear cam corners have no acceleration blend or speed rating.
- **Coupler drive:** single-start axial rack-flank worm, pitch π×0.25, Ø3 pitch circle, 4.76364° lead, 108-tooth throated wheel of Ø27 pitch. Wheel generated from the rolling envelope of an oversized worm cutter, not two cylinders or a straight spur wheel. Finite indexed straight-bevel 16:16 miter about the common apex (−10.56,8.40,15); two worm journal bushes, two axial collars, coupler journal/bush, aligned horizontal motor, front and rear wheel journals and axial lands. Axial spans: wheel x≈[−11.15,−9.96], worm y=[−3.8,3.8], shaft y=[−7.60,7.02]. Wheel/plate/crowns/straps are one rotor in operation. Neither the strap joint nor the separable thrust collars have a rated attachment. Lead angle alone does not establish non-backdrive at μ=0, or reliable self-locking at actual lubrication and vibration.
- **Yaw:** vertical motor, two external 20° finite involute-form meshes, 12:36 and 12:48, module 0.24, net 12:1. Mesh bands z=[11.69,12.59] and [13.15,14.15]. D-flats on spindle, compound and motor interfaces; two Z journal levels on both pivot and idler, thrust collar stock, connected metal fork frame and two frame screws. Finite faceted roots are not checked against cutter undercut on the 12T pinions; not a rated transmission. Integrated motor internal bearings/gearing remain a component allowance, not a detailed teardown.
- **Interface:** own tail is the actual next guest, including three radial male V ridges at 60/180/300° cut against matching female pockets. Each nominal flank is 45° in the axial/tangential plane. Ribs span R8.65…11.35, with axial apex x=23.31. At PARK, forced ±3° roll gives 2.447007 mm³ total interference with the socket either way; at θ=50° the same ±3° tests clear. These are contact witnesses, not torsional capacity, preload, guaranteed registration, or omnidirectional release.
- **Covers and bays:** two split PA shells with variable rear blister, tail aperture, four counterbored hex-socket screws and driver bores. The complete 19×16×5.5 cell and 18×16×1.6 PCB moved 7.05 mm downward rather than clipping the packs. Electronic components, standoffs, cradle, optical/switch bodies and six wire routes are present. Electrical construction, charging contacts, wire terminations/strain relief, encoder target detail, thread profiles, thrust attachment retention and sensor transfer functions are not qualified; this model is not a production BOM.

## Size and mass
The closed-solid BOM sum is **56.817526856131884 g** for 69 named groups (73 connected solids). This is the nominal mass of all separate modeled stock, not a weighed article or the mass of a feasible assembled object. Intersecting parts are both charged. H1025, C954 and 7075 use the Take 100 density assumptions; all nonmetal densities are provisional; motor/cell masses are inherited 2.50 g each / 6.50 g. The synthetic board/chip/wire ledger is lighter than Take 100's 4.20 g bundle. Substituting that bundle, without counting it twice, gives **59.859251 g**. The prior Ø24×5 yaw bearing and 3.50 g miscellaneous allowance were replaced, not retained as hidden ballast. Per-part grams, volumes and material tags: package.json. No actual as-built mass can be stated for clashing stock.

Minimum single sphere over **continuous** actuator and own yaw ranges: diameter bracket **[59.59248750371844, 59.59248750371845] mm**, center [0.7961200179701517, -1.2267356123763515, -0.35000000149011684]; 0.4075125 mm diameter reserve before tolerance. Three static extreme vertices have nonnegative barycentric weights giving the independent lower bound; maximization over each rotating vertex arc and each translating endpoint gives the upper bound. Includes covers, motors, fasteners, tail, wires and sensors. This is not just the diameter of an AABB or a six-pose fit.

## Collision audit
| Set | Named pairs per pose | Poses | Pair-pose evaluations | Distinct pairs with positive volume |
|---|---:|---:|---:|---:|
| Internal | 2,346 | 135 | 316,710 | 29 |
| Registered full Kin × full Kin | 4,761 | 405 | 1,928,205 | 8 |

27 actuator stations include exact dwells, slope corners and 0.05 mm guest take-up. Internal own yaw −15/−7.5/0/+7.5/+15°; registered host −15/0/+15° independently crossed with all five guest yaws. The host is fixed in world space; guest chassis compensates its own yaw to keep its actual tail registered at pitch 38.50 mm. Guest motion on contact is −max(0, stroke−0.05), not −stroke from PARK. Other guest actuator parked for narrow phase. That centered branch is not a physical constraint, balance calculation or claim of co-motion. Keeping the guest still produces 104.033040 mm³ disk/tail interference at full stroke. Actual axial guest displacement on the centered branch is 5.45 mm.

All named pairs included; no working meshes, fasteners, electrical joins or contacts were masked. Finite meshes: world AABB rejection then solid Boolean, volume reporting threshold 1e−7 mm³. Within the only two multi-island rigid groups, all component pairs were separately distance-checked. A sampled zero is not a tolerance or continuous-clearance certificate. Per-pose positive pairs and maxima with exact states are machine-readable.

| Continuous interval broad phase | Pair × cell tests | Conservatively unresolved pair × cells | Ever candidates |
|---|---:|---:|---:|
| internal | 290,904 | 38,788 | 326 |
| registered | 2,361,456 | 11,996 | 43 |
Whole-interval angular extrema bound every pair, including independent guest actuator 0…90° for the registered enclosure. Remaining bits are explicitly unresolved/contact between stations. No exhaustive continuous narrow-phase proof; the observed collisions already disprove a clean package.

### Every observed internal overlap
| Pair | Peak mm³ | First state attaining peak (θ, yaw) ° |
|---|---:|---|
| cam optical head / head harness | 0.17339775 | 0, -15 |
| cell cradle / cell leads | 0.06728408 | 0, -15 |
| cell / cell leads | 0.04165468 | 0, -15 |
| coupler motor saddle / upper cover | 7.95221514 | 0, -15 |
| coupler motor / motor harness | 0.03549853 | 0, -15 |
| fork end switch / switch harness | 0.05567652 | 0, -15 |
| front metal frame / MCU and driver packages | 1.29138462 | 0, -15 |
| front metal frame / cam optical head | 0.05469350 | 0, -15 |
| front metal frame / head harness | 0.51394850 | 0, -15 |
| front metal frame / upper cover | 0.09833850 | 0, -15 |
| idler top bush / upper cover | 0.01672691 | 0, -15 |
| lower cover / frame screw 1 | 0.96892608 | 0, -15 |
| lower cover / machined chassis tie | 3.72941427 | 0, -15 |
| lower cover / yaw thrust collar | 0.94640813 | 0, 0 |
| motor harness / cell leads | 0.03473057 | 0, -15 |
| pivot fork and idler bridge / sensor harness | 0.70980000 | 0, -15 |
| pivot fork and idler bridge / upper cover | 0.27063199 | 0, -15 |
| pivot fork and idler bridge / yaw readhead | 0.03063232 | 0, -15 |
| sensor harness / lower cover | 0.23248476 | 0, -15 |
| tail with three V keys / lower cover | 16.81791106 | 0, -15 |
| tail with three V keys / upper cover | 22.32257985 | 0, -15 |
| wheel 108 / worm bevel | 0.00028731 | 0.625, -15 |
| yaw compound wheel / sensor harness | 0.01243854 | 0, -15 |
| yaw harness / sensor harness | 0.10318546 | 0, -15 |
| yaw motor / yaw harness | 0.04825089 | 0, -15 |
| yaw readhead / sensor harness | 0.07861439 | 0, -15 |
| yaw spindle / lower cover | 0.87896808 | 0, -15 |
| yoke / lower cover | 5.12091988 | 0, -15 |
| yoke / upper cover | 0.94765300 | 0, -15 |
Wire endpoints overlap target component envelopes by construction; these do not by themselves establish a bad solder joint. Crossing rigid stock, covers, gears or a second cable needs explicit relief/termination. The V-key tail base hits its own upper cover even at zero yaw (14.553634 mm³). The wheel / worm **bevel** interference is not the desired worm/thread contact.

### Every observed registered overlap
| Host / guest | Peak mm³ | θ, host yaw, guest yaw ° |
|---|---:|---|
| front metal frame / lower cover | 9.91296579 | 0, -15, -15 |
| front metal frame / upper cover | 11.17224846 | 0, -15, -15 |
| funnel and three dog guides / lower cover | 5.07008071 | 0, -15, -15 |
| funnel and three dog guides / upper cover | 9.89955325 | 0, -15, -15 |
| lower cover / lower cover | 11.01840109 | 0, -15, -15 |
| lower cover / pivot fork and idler bridge | 0.02306981 | 0, -15, -15 |
| upper cover / pivot fork and idler bridge | 0.02187391 | 0, -15, -15 |
| upper cover / upper cover | 40.88888989 | 0, -15, -15 |
Even in the straight PARK pose the guest upper shell enters the host funnel by 5.112942 mm³; rail/yaw loading does not have to be invoked. These failures belong to this specific blister and shell, not to every Ø60 design.

## Actual mesh / shaft / housing gaps
| Pair | Minimum sampled surface gap mm | Maximum sampled overlap mm³ |
|---|---:|---:|
| PCB / cell | 1.000000000 | 0.000000000 |
| blind track plate / cam front sleeve | 0.021038979 | 0.000000000 |
| coupler journal / coupler bush | 0.024969886 | 0.000000000 |
| coupler motor / upper cover | 1.450000003 | 0.000000000 |
| dog and axial pin 0 / blind track plate | 0.041894146 | 0.000000000 |
| drum rear journal / cam rear sleeve | 0.030155081 | 0.000000000 |
| ejector fork and pins / eject driving face crown | 0.019223539 | 0.000000000 |
| ejector fork and pins / eject return face crown | 0.019223539 | 0.000000000 |
| idler journal / idler top bush | 0.029963864 | 0.000000000 |
| wheel 108 / front metal frame | 0.050000000 | 0.000000000 |
| worm bevel / motor bevel | 0.024334731 | 0.000000000 |
| worm shaft / worm bush 0 | 0.024969886 | 0.000000000 |
| worm shaft / worm bush 1 | 0.024969886 | 0.000000000 |
| worm thread / wheel 108 | 0.013968142 | 0.000000000 |
| yaw compound pinion / yaw output wheel | 0.021894380 | 0.000000000 |
| yaw motor / lower cover | 0.984885780 | 0.000000000 |
| yaw pinion / yaw compound wheel | 0.022396679 | 0.000000000 |
| yaw spindle / pivot top bush | 0.039951818 | 0.000000000 |
Tooth lanes index one full worm cycle (33 states), the miter over a revolution, and the 12:1 yaw train over ±15° (65 states). Surface distances are to actual triangles, search capped at 2 mm. Dog/fork surfaces sampled at 1°; other journals/walls at specified stations. Intended pairs clear nominally, yet holding the input and forcing its output gives contact on both signs:

| Held input / driven output | Geometric stop angle −/+ (deg) at PARK, upper end of numerical bracket |
|---|---:|
| worm bevel / motor bevel | 0.991516 / 0.991516 |
| worm thread / wheel 108 | 0.065104 / 0.065104 |
| yaw compound pinion / yaw output wheel | 0.238495 / 0.238495 |
| yaw pinion / yaw compound wheel | 0.321655 / 0.321655 |
Backlash witnesses use finite positive overlap with a held driver, not measured loaded lash or proof of a power-off hold. Nominal clamshell thickness on main flat sections is 0.85 mm, 0.05 mm split-line gap; bore/prismatic penetrations and service openings are not continuous shell material.

## Assembly and service
| Proposed straight motion (reverse is insertion) | Length mm | Witnessed collision pairs | Hull-only unresolved pairs |
|---|---:|---:|---:|
| PCB below after cell | 23 | 1 | 0 |
| bit withdrawal 0 | 21 | 1 | 1 |
| bit withdrawal 1 | 21 | 0 | 1 |
| bit withdrawal 2 | 21 | 0 | 1 |
| bit withdrawal 3 | 21 | 0 | 1 |
| cell and cradle below | 23 | 0 | 0 |
| coupler motor aft | 26 | 3 | 2 |
| dog installation inverse without plate | 14 | 0 | 0 |
| front cassette negative X | 24 | 11 | 25 |
| last cam onto ejector; reverse incidence +X | 16 | 2 | 1 |
| last cam onto ejector; reverse incidence -X | 16 | 3 | 0 |
| lower clamshell | 24 | 7 | 28 |
| screw removal 0 | 24 | 1 | 2 |
| screw removal 1 | 24 | 0 | 2 |
| screw removal 2 | 24 | 0 | 2 |
| screw removal 3 | 24 | 0 | 2 |
| upper clamshell | 24 | 6 | 42 |
| worm lateral | 22 | 12 | 1 |
| yaw motor down | 30 | 3 | 1 |
| yaw spindle up | 27 | 2 | 0 |
The cell/cradle clears downward only **after** both covers and the cell lead are removed. Both cover pulls are obstructed, so this does not establish installed cell access. Dog insertion with the track absent clears. A welded/integral fork cannot be inserted axially into the completed opposed crowns: at only ±0.12 mm from PARK either face already overlaps by 0.03307849 mm³. This rules out these last-part paths, not building around the fork in a different order. Bit 0 also enters the coupler saddle; straight shaft/motor and front-cartridge pulls have independent witnesses. No zero-collision assembly sequence demonstrated. Path stocks/removals and all per-pair translation witnesses are in service.json. Convex sweeps are supersets: a hull-only hit is unresolved, never counted as an observed collision.

## Next discriminating changes
1. Cut back/re-route the guest rear blister within the registered swept socket and tail envelope, not just its own Ø60 sphere. Refit the yaw thrust support, sensor cable and metal frame before rechecking both yaw signs.
2. Move the bevel plane or narrow its large-end face with explicit support; use retained, installable fork pins or separately fastened conjugate crowns. Price the resulting joints, tolerances, side-wall thickness and driver access.
3. Re-audit the actual changed solids and covers before transferring a load case, self-locking claim, service result or mass margin. No strength, stiffness, self-locking at μ=0, shock, backlash under load, six-DOF grasp, manufacturability, wiring life or fabrication readiness follows from these results.

## Replay
In the archived study directory run `./replay101b.sh /path/to/empty-output` on Linux (Python 3.10.12, NumPy 2.2.6, SciPy 1.15.3, manifold3d 3.2.1). Requires CPU affinity and sha256sum. Fixed operator order and one CPU per child; multiple independent lanes may run concurrently. RESULTS.sha256 checks numerical outputs plus the PARK scene; archive SHA256SUMS covers files, source and reports. No Zig build or Gate was run.
